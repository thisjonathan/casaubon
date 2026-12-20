import os
import signal
import subprocess
import time
from types import SimpleNamespace

from fixture import Repo

from research_manager import policy
from research_manager.fake import negative
from research_manager.store import PACKAGE, lock, parse


def follow(question):
    return {"role": "experiment", "accept": ["count"], "why": "different input", "question": question}


class Scheduling(Repo):
    def test_morning(self):
        a = self.demo["seeds"][0]
        b = dict(a, key="b", question="One line?", priority=90)
        self.add(dict(self.demo, seeds=[a, b]))
        result = dict(negative(), followups=[follow("Count words?"), follow("  COUNT   words? ")])
        p = self.start(
            *self.script(
                {
                    "a/work": {"delay": 0.5},
                    "b/work": {"delay": 0.5, "result": result},
                    "T003/work": {"delay": 1.5, "kind": "negative"},
                }
            )
        )
        self.until(lambda: len(self.db("SELECT 1 FROM attempts WHERE state='running'")) == 2)
        self.cli("run", "demo", code=3)
        self.until(lambda: self.db("SELECT 1 FROM attempts WHERE task='T003' AND state='running'"))
        p.kill()
        p.wait()
        self.db("UPDATE attempts SET heartbeat=0,pid=1 WHERE task='T003'")
        for _ in range(2):
            self.cli("run", "demo")
        self.assertEqual(
            [t["state"] for t in self.db("SELECT * FROM tasks ORDER BY seq")],
            ["inbox", "accepted", "accepted"],
        )
        b = self.show("T002")["packet"]["evidence"]
        self.assertEqual(b["author"]["result"]["outcome"], "bounded_negative")
        self.assertEqual(b["critic"]["result"]["verdict"], "pass")
        self.assertEqual(self.db("SELECT task FROM attempts ORDER BY id")[0]["task"], "T002")
        self.assertEqual(len(self.db("SELECT * FROM attempts WHERE task='T003' AND purpose='work'")), 1)
        self.assertEqual(self.db("SELECT calls_reserved FROM campaigns")[0]["calls_reserved"], 5)
        self.assertIn("duplicate question", str(self.db("SELECT * FROM suggestions")))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_shipped_demo(self):
        self.cli("campaign", "add", str(PACKAGE / "examples/morning.json"))
        self.cli("run", "morning", "--script", str(PACKAGE / "examples/morning.script.json"))
        self.assertEqual(
            [t["state"] for t in self.db("SELECT state FROM tasks ORDER BY seq")],
            ["inbox", "accepted", "accepted"],
        )
        self.assertIn("Bounded searches", self.cli("report", "morning"))

    def test_launch_gap(self):
        self.add()
        p = self.start(
            inject="""import os, sys, signal
from research_manager import runner
original=runner.claim
def crash(*args, **kwargs):
    if original(*args, **kwargs):
        os.kill(os.getpid(),signal.SIGKILL)
runner.claim=crash"""
        )
        self.assertEqual(p.wait(8), -signal.SIGKILL)
        for _ in range(2):
            self.cli("run", "demo")
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 2)
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='launched'")), 1)
        self.assertEqual(self.show()["state"], "inbox")

    def test_receipt_gap(self):
        self.add()
        p = self.start(
            inject="""import os, sys, signal
from research_manager import runner
runner.imported=lambda *args: os.kill(os.getpid(),signal.SIGKILL)"""
        )
        self.assertEqual(p.wait(8), -signal.SIGKILL)
        for _ in range(2):
            self.cli("run", "demo")
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='receipt'")), 1)
        self.assertEqual(self.show()["state"], "inbox")

    def test_planning_and_prerequisites(self):
        self.add({"id": "plan", "objective": "What next?", "limits": {"max_tasks": 1}})
        self.cli("run", "plan")
        self.assertEqual(self.show("T002")["state"], "inbox")
        a = self.demo["seeds"][0]
        self.add(dict(self.demo, seeds=[a, dict(a, key="b", question="Second?", depends_on=["a"])]))
        self.cli("run", "demo")
        self.cli("decide", "T003", "reject", "--revision", "1", "--note", "No")
        self.cli("run", "demo")
        self.assertIn("rejected", self.show("T004")["reason"])

    def test_caps(self):
        result = dict(negative(), followups=[follow("first"), follow("second")])
        self.add(dict(self.demo, limits={"max_children": 1, "max_depth": 1, "max_tasks": 2}))
        self.cli("run", "demo", *self.script({"work": {"result": result}}))
        reasons = str(self.db("SELECT reason FROM suggestions"))
        self.assertIn("depth limit", reasons)
        self.assertIn("fan-out limit", reasons)

    def test_time_based_call_defaults(self):
        for minutes, depth in [(120, 2), (480, 2), (1440, 6), (2880, 8)]:
            limits = {"wall_minutes": minutes}
            self.assertEqual(policy.validate(dict(self.demo, limits=limits))["max_depth"], depth)
            limits["max_depth"] = 1
            self.assertEqual(policy.validate(dict(self.demo, limits=limits))["max_depth"], 1)
        for minutes, calls in [(1, 2), (30, 2), (31, 4), (120, 8), (480, 32), (1440, 96), (2880, 96)]:
            with self.subTest(minutes=minutes):
                d = dict(self.demo, limits={"wall_minutes": minutes})
                self.assertEqual(policy.validate(d)["calls"], calls)
                self.assertEqual(policy.validate(dict(d, seeds=[]))["calls"], calls + 1)
        a = self.demo["seeds"][0]
        short = dict(
            self.demo, seeds=[a, dict(a, key="b", question="Second?")], limits={"wall_minutes": 1}
        )
        self.assertEqual(policy.validate(short)["calls"], 4)
        self.assertEqual(policy.validate(dict(short, limits={"calls": 1}))["calls"], 1)
        self.assertRaises(ValueError, policy.validate, dict(short, limits={"max_tasks": 1}))
        self.assertRaises(ValueError, policy.validate, dict(short, limits={"wall_minutes": True}))
        self.assertRaises(ValueError, policy.validate, dict(short, seeds=None))

    def test_first_run_sizes_once_and_reimport_keeps_spend(self):
        self.assertEqual(parse(self.add())["limits"]["calls"], 32)
        run = parse(self.cli("run", "demo", "--until", "+2h", "--json"))
        self.assertEqual(run["call_limit"], 8)
        self.assertEqual(run["campaign_calls"], 1)
        self.assertEqual(parse(self.add())["limits"]["calls"], 8)
        for until in ("+24h", "+30m"):
            resumed = parse(self.cli("run", "demo", "--until", until, "--json"))
            self.assertEqual(resumed["call_limit"], 8)
            self.assertEqual(resumed["campaign_calls"], 1)

    def test_explicit_limits_and_shorter_imported_wall(self):
        self.add(dict(self.demo, limits={"wall_minutes": 30}))
        run = parse(self.cli("run", "demo", "--until", "+24h", "--json"))
        self.assertEqual(run["call_limit"], 2)
        self.add(dict(self.demo, id="fixed", limits={"calls": 111, "max_tasks": 3}))
        run = parse(self.cli("run", "fixed", "--until", "+1800s", "--json"))
        self.assertEqual(run["call_limit"], 111)
        run = parse(self.cli("run", "fixed", "--max-calls", "4", "--json"))
        self.assertEqual(run["call_limit"], 4)

    def test_first_run_call_override_cannot_raise_the_imported_cap(self):
        for cap, expected in [(12, 12), (100, 32)]:
            cid = f"test{cap}"
            self.add(dict(self.demo, id=cid))
            run = parse(self.cli("run", cid, "--until", "+2h", "--max-calls", str(cap), "--json"))
            self.assertEqual(run["call_limit"], expected)

    def test_pause_and_budget(self):
        self.add()
        self.cli("pause", "demo")
        self.cli("run", "demo", "--until", "+2h", "--max-calls", "1")
        campaign = self.db("SELECT * FROM campaigns")[0]
        self.assertEqual(campaign["calls_reserved"], 0)
        self.cli("resume", "demo")
        self.cli("run", "demo", "--max-calls", "4")
        self.cli("run", "demo")
        after = self.db("SELECT * FROM campaigns")[0]
        self.assertEqual(after["deadline"], campaign["deadline"])
        self.assertEqual(parse(after["limits"])["calls"], 1)
        self.assertEqual(after["calls_reserved"], 1)

    def test_pause_wait_records_pause_before_waiting_for_scheduler(self):
        self.add()
        with lock(self.state / "scheduler.lock"):
            busy = subprocess.run(
                self.command("run", "demo"),
                cwd=self.repo,
                env=self.env,
                text=True,
                capture_output=True,
                timeout=5,
                check=False,
            )
            self.assertEqual(busy.returncode, 3)
            self.assertIn("pause CAMPAIGN --wait", busy.stderr)
            proc = subprocess.Popen(
                self.command("pause", "demo", "--wait"),
                cwd=self.repo,
                env=self.env,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            self.addCleanup(proc.wait, 5)
            self.until(lambda: self.db("SELECT 1 FROM campaigns WHERE status='paused'"))
            self.assertIsNone(proc.poll())
        out, err = proc.communicate(timeout=5)
        self.assertEqual(proc.returncode, 0, err)
        self.assertIn("Scheduler lock released", out)
        self.assertFalse(self.db("SELECT 1 FROM attempts"))

    def test_deadline(self):
        self.add()
        text = self.cli("run", "demo", "--until", "+1s", *self.script({"work": {"delay": 30}}))
        self.assertIn("Campaign deadline reached", text)
        self.assertIn("campaign 1/2", text)
        self.assertEqual(self.show()["reason"], "deadline")
        self.assertIn("deadline", self.cli("run", "demo"))

    def test_cancel_group(self):
        self.add()
        p = self.start(*self.script({"work": {"grandchild": True, "delay": 30}}))
        self.until(lambda: (self.state / "evidence/1/step").is_file())
        time.sleep(0.35)
        self.cli("cancel", "T001")
        self.assertEqual(p.wait(8), 0)
        self.assertEqual(self.show()["state"], "cancelled")
        child = parse((self.state / "evidence/1/stdout").read_text())["pid"]
        with self.assertRaises(ProcessLookupError):
            os.kill(child, 0)

    def test_disk_pressure(self):
        self.add()
        p = self.start(inject="import sys\nfrom research_manager import process\nprocess.DISK=1")
        self.assertEqual(p.wait(8), 0)
        self.assertFalse(self.db("SELECT * FROM attempts"))
        self.assertEqual(self.db("SELECT stop_reason FROM campaigns")[0]["stop_reason"], "disk limit")

    def test_critic_reconnect_keeps_completed_review_and_budget(self):
        self.add()
        events = "\n".join([
            '{"type":"error","message":"Reconnecting... 2/5 (idle timeout)"}',
            '{"type":"item.completed","item":{"type":"agent_message","text":"The author cites a quotation."}}',
            '{"type":"turn.completed"}',
        ])
        steps = {"work": {"kind": "negative"}, "critic": {"events": events}}
        self.cli("run", "demo", *self.script(steps))
        self.assertEqual(self.show()["state"], "accepted")
        self.assertEqual(self.db("SELECT calls_reserved FROM campaigns")[0]["calls_reserved"], 2)
        self.assertFalse(self.db("SELECT 1 FROM events WHERE kind='paused'"))

    def test_transport(self):
        for n, step in enumerate(
            [
                {"error": "auth missing"},
                {"error": "quota exhausted"},
                {"events": "{"},
                {"raw": "[]"},
                {"missing": True},
                {"bytes": 11 << 20},
            ]
        ):
            with self.subTest(step=step):
                cid = f"test{n}"
                self.add(dict(self.demo, id=cid))
                self.cli("run", cid, *self.script({"work": step}))
                self.assertEqual(self.show(f"T{n + 1:03}")["state"], "failed")
                if n < 2:
                    self.assertEqual(
                        self.db("SELECT status FROM campaigns WHERE id=?", cid)[0]["status"], "paused"
                    )

    def test_clock(self):
        from research_manager import runner
        from research_manager.store import Store

        self.add()
        prior = os.getcwd()
        try:
            os.chdir(self.repo)
            s = Store(self.state.parent)
            args = SimpleNamespace(jobs=1, max_calls=3, until="+1h", script=None)
            self.assertEqual(runner.configure(s, "demo", args, 100), 3700)
            self.assertEqual(runner.configure(s, "demo", args, 300), 3700)
            self.assertIsNone(runner.claim(s, "demo", 3700))
            s.db.close()
        finally:
            os.chdir(prior)

    def test_worker_text_cannot_approve(self):
        from research_manager.fake import partial

        self.add()
        data = dict(partial(), outcome="blocked", question_for_owner="local to stated scope")
        self.cli("run", "demo", *self.script({"work": {"result": data}}))
        self.assertEqual(self.show()["state"], "inbox")

    def test_mandatory_review_precedence(self):
        a = self.demo["seeds"][0]
        self.add(dict(self.demo, seeds=[a, dict(a, key="b", question="more?")]))
        self.cli(
            "run",
            "demo",
            "--jobs",
            "1",
            "--max-calls",
            "2",
            *self.script({"work": {"kind": "negative"}}),
        )
        attempts = self.db("SELECT task,purpose FROM attempts ORDER BY id")
        self.assertEqual([a["purpose"] for a in attempts], ["work", "critic"])
        self.assertEqual(self.show("T002")["state"], "ready")

    def test_orphan_no_signal(self):
        self.add()
        p = self.start(
            inject="""import os,sys,signal
from research_manager import runner
original=runner.claim
def orphan(s,*args,**kwargs):
    aid,nonce=original(s,*args,**kwargs)
    s.sql("UPDATE attempts SET state='running',pid=?,heartbeat=0 WHERE id=?", os.getppid(),aid)
    os.kill(os.getpid(),signal.SIGKILL)
runner.claim=orphan"""
        )
        self.assertEqual(p.wait(8), -signal.SIGKILL)
        scratch = self.state / "scratch/1"
        scratch.mkdir(parents=True)
        (scratch / "generated.agdai").write_bytes(b"partial")
        self.cli("recover")
        self.assertFalse(scratch.exists())
        self.assertEqual(self.show()["reason"], "orphan")
        self.cli("decide", "T001", "accept", "--revision", "1", "--note", "no", code=3)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 1)
