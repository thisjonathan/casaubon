import os
import sys
import time
from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch

from fixture import Repo

from research_manager import monitor, process, terminal
from research_manager.fake import negative
from research_manager.store import encode, parse


class Monitor(Repo):
    def test_worker_detail_is_opt_in_and_scoped(self):
        self.add()
        item = {"type": "command_execution", "command": "echo example"}
        events = [
            {"type": "item.started", "item": item},
            {
                "type": "item.completed",
                "item": dict(item, exit_code=0, aggregated_output="private output"),
            },
            {"type": "item.completed", "item": {"type": "agent_message", "text": "Replaying probes."}},
            {"type": "turn.completed"},
        ]
        self.cli("run", "demo", *self.script({"work": {"events": "\n".join(map(encode, events))}}))
        self.assertNotIn("echo example", self.cli("log", "--all"))
        summary = self.cli("log", "--all", "--workers")
        self.assertEqual(summary.count("echo example"), 1)
        self.assertIn("[demo] T001 #1  COMMAND", summary)
        self.assertIn("EXIT  0", summary)
        self.assertIn("Replaying probes.", summary)
        self.assertNotIn("private output", summary)
        full = self.cli("log", "T001", "--full")
        self.assertIn("private output", full)
        self.assertIn('"purpose":"work"', full)
        self.cli("log", "--all", "--workers", "--json", code=2)

    def test_live_lines_are_redacted_and_read_once(self):
        with patch.dict(os.environ, {"MULTILINE_SECRET": "first part\nsecond part"}):
            self.assertIsNone(process.redact(b"first part\n", preview=True))
            self.assertEqual(process.redact(b"first part\nsecond part\n", preview=True), b"[REDACTED]\n")
        folder = self.state / "fixture"
        folder.mkdir()
        prompt = folder / "prompt"
        prompt.write_text("")
        store = SimpleNamespace(folder=lambda aid: folder)
        offsets = {"label": "T001"}
        # The child waits until we have read the first snapshot before
        # completing a split line. No assumptions about subprocess speed.
        code = """import sys,time,pathlib
sys.stdout.write("first line\\nsecret-")
sys.stdout.flush()
while not pathlib.Path("seen").exists():
    time.sleep(0.01)
print("value")
print("\\x1b[31mstderr", file=sys.stderr)
"""
        live = []
        deadline = time.monotonic() + 5

        def stop():
            live.extend(terminal.worker_lines(store, 1, offsets, True, False))
            if live:
                (folder / "seen").touch()
            if time.monotonic() > deadline:
                return "deadline"

        with patch.dict(os.environ, {"TEST_SECRET": "secret-value"}):
            result = process.capture(
                [sys.executable, "-c", code],
                folder,
                folder,
                prompt,
                stop,
                activity=self.state / "activity/1",
            )
        self.assertEqual(result["exit"], 0)
        self.assertIn("first line", live[0])
        live.extend(terminal.worker_lines(store, 1, offsets, True, False))
        self.assertEqual(len(live), 3)
        self.assertNotIn("secret-", str(live))
        self.assertIn("[REDACTED]", str(live))
        self.assertNotIn("\033", "".join(live))
        self.assertFalse(list(terminal.worker_lines(store, 1, offsets, True, False)))

    def test_snapshot_and_event_stream(self):
        self.add()
        proposal = {
            "role": "experiment",
            "question": "Count words?",
            "accept": ["Report count"],
            "why": "New unit",
        }
        step = {"result": dict(negative(), followups=[proposal])}
        self.cli("run", "demo", *self.script({"a/work": step}))
        self.add(dict(self.demo, id="other"))
        before = self.db("SELECT * FROM events")
        screen = self.cli("monitor", "demo")
        self.assertNotIn("\033", screen)
        self.assertIn("Calls 3/12", screen)
        self.assertIn("./rmgr review T002", screen)
        self.assertIn("→ T002", screen)
        self.assertIn("ACCEPTED", screen)
        self.assertNotIn("T003", screen)
        self.assertIn("RECENT ACTIVITY", self.cli("dashboard", "demo", "--once"))
        snapshot = parse(self.cli("monitor", "demo", "--json"))
        self.assertEqual(snapshot["counts"], {"accepted": 1, "inbox": 1})
        self.assertEqual(snapshot["events"][0]["kind"], "stopped")
        self.assertNotIn("payload", snapshot["events"][0])
        human = self.cli("log", "T001")
        self.assertIn("critic ·", human)
        self.assertNotIn('"purpose"', human)
        self.assertNotIn("\033", human)
        self.assertEqual(self.db("SELECT * FROM events"), before)
        raw = self.cli("log", "demo", "--json")
        self.assertEqual(
            [parse(line) for line in raw.splitlines()],
            [dict(r, payload=parse(r["payload"])) for r in before if r["campaign"] == "demo"],
        )
        full = self.cli("log", "--all")
        self.assertIn("[demo]", full)
        self.assertIn("[other]", full)
        self.assertEqual(
            [parse(line)["seq"] for line in self.cli("log", "--all", "--json").splitlines()],
            [row["seq"] for row in before],
        )
        self.cli("log", "--all", "demo", code=2)

    def test_jobs_and_critic_budget(self):
        a = self.demo["seeds"][0]
        self.add(dict(self.demo, seeds=[a, dict(a, key="b", question="Something else?")]))
        self.cli("run", "demo", "--max-calls", "2", *self.script({"work": {"kind": "negative"}}))
        # Recreate a point with the first slot busy and one call left for review.
        self.db("UPDATE campaigns SET stop_reason=NULL,calls_reserved=1")
        self.db("UPDATE tasks SET state='running' WHERE id='T001'")
        self.db("UPDATE attempts SET state='running',heartbeat=? WHERE purpose='work'", time.time() - 25)
        screen = self.cli("monitor", "demo", "--once")
        self.assertIn("Jobs 1/2", screen)
        self.assertIn("RESEARCH", screen)
        self.assertIn("delayed", screen)
        self.assertIn("held for critiques", screen)
        self.db("UPDATE attempts SET state='done' WHERE purpose='work'")
        self.db("UPDATE attempts SET state='running',heartbeat=NULL WHERE purpose='critic'")
        self.db("UPDATE tasks SET state='critiquing' WHERE id='T001'")
        self.db("UPDATE campaigns SET calls_reserved=2")
        screen = self.cli("monitor", "demo", "--once")
        self.assertIn("CRITIC / RESEARCH", screen)
        self.assertIn("heartbeat pending", screen)
        self.assertIn("Call limit reached", screen)

    def test_output_counter_is_separate_from_heartbeat(self):
        path = self.state / "activity/1"
        prompt = self.tmp / "prompt"
        prompt.write_text("")
        argv = [sys.executable, "-c", 'print("private worker text"); print("second line")']
        result = process.capture(argv, self.tmp, self.tmp, prompt, lambda: None, activity=path)
        self.assertEqual(result["exit"], 0)
        self.assertNotIn("private", path.read_text())
        now = parse(path.read_text())["timestamp"] + 17
        self.assertEqual(monitor.worker_activity(self.state, 1, now), {"records": 2, "age": 17})
        self.assertIsNone(monitor.worker_activity(self.state, 2, now))
        path.write_text("invalid")
        self.assertIsNone(monitor.worker_activity(self.state, 1, now))

    def test_terminal_modes_and_cleanup(self):
        self.add()
        self.cli("run", "demo")
        data = parse(self.cli("monitor", "demo", "--json"))
        plain = monitor.render(data, width=45, height=12)
        self.assertLessEqual(len(plain.splitlines()), 12)
        self.assertTrue(all(len(line) <= 45 for line in plain.splitlines()))
        self.assertNotIn("\033", monitor.fit("\033[31m\nPrivate\x9b", 50))
        with (
            patch.object(monitor, "interactive", return_value=True),
            patch.dict(os.environ, {}, clear=True),
        ):
            self.assertTrue(monitor.use_color())
            self.assertFalse(monitor.use_color(True))
            os.environ["NO_COLOR"] = "1"
            self.assertFalse(monitor.use_color())
            self.assertIn("\033[33m", monitor.render(data, color=True))
            with (
                patch.object(monitor, "snapshot", return_value=data),
                patch.object(monitor.time, "sleep", side_effect=KeyboardInterrupt),
                redirect_stdout(StringIO()) as output,
                self.assertRaises(KeyboardInterrupt),
            ):
                monitor.watch(None, "demo")
            self.assertIn("\033[?1049h", output.getvalue())
            self.assertTrue(output.getvalue().endswith("\033[?25h\033[?1049l"))
