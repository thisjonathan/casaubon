import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from fixture import Repo

from research_manager import terminal
from research_manager.store import PACKAGE, parse


class Daily(Repo):
    def test_follow_displays_live_progress_without_changing_events(self):
        self.add()
        self.cli("run", "demo")
        self.db(
            """UPDATE attempts SET state='running', heartbeat=98,
               created='1970-01-01T00:01:00.000+00:00'"""
        )
        before = self.db("SELECT * FROM events")
        store = SimpleNamespace(rows=self.db, state=self.state)

        def follow(as_json):
            with patch.object(terminal, "time") as timer, redirect_stdout(StringIO()) as output:
                timer.time.return_value = 100
                timer.monotonic.side_effect = lambda: timer.sleep.call_count * 15
                timer.sleep.side_effect = [None, None, KeyboardInterrupt]
                with self.assertRaises(KeyboardInterrupt):
                    terminal.log(store, "demo", True, as_json)
            return output.getvalue().splitlines()

        line = "T001 work · 40s elapsed · supervisor heartbeat 2s ago"
        self.assertEqual(follow(False).count(line), 2)
        self.assertEqual([parse(row)["seq"] for row in follow(True)], [r["seq"] for r in before])
        self.assertEqual(self.db("SELECT * FROM events"), before)
        self.assertNotIn("heartbeat", self.cli("log", "T001"))

    def test_desk_optional(self):
        self.add()
        self.env["PATH"] = str(Path(shutil.which("git")).parent)
        self.cli("run", "demo")
        self.assertIn("T001", self.cli("inbox"))
        self.assertEqual(parse(self.cli("status", "--json"))["campaigns"][0]["spent"], 1)

    def test_inbox_can_show_one_campaign_without_hiding_other_reviews_globally(self):
        for name in ("demo", "second"):
            self.add(dict(self.demo, id=name))
            self.cli("run", name)
        summary = self.cli("inbox", "second")
        self.assertNotIn("demo", summary)
        self.assertNotIn("T001", summary)
        self.assertIn("T002", summary)
        filtered = parse(self.cli("inbox", "second", "--json"))
        self.assertEqual(len(filtered["campaigns"]), 1)
        self.assertEqual([t["id"] for t in filtered["tasks"]], ["T002"])
        self.assertEqual(len(parse(self.cli("inbox", "--json"))["tasks"]), 2)
        self.cli("inbox", "missing", code=3)

    @unittest.skipUnless(shutil.which("tmux"), "tmux unavailable")
    def test_desk(self):
        self.add()
        socket = str(self.tmp / "mux")
        self.env["RMGR_TMUX_SOCKET"] = socket

        def tmux(*args):
            return subprocess.run(
                ["tmux", "-S", socket, *args],
                env=self.env,
                capture_output=True,
                text=True,
                timeout=5,
                check=False,
            )

        self.addCleanup(tmux, "kill-server")
        first = self.cli("desk", "demo", "--detach")
        self.assertEqual(first, self.cli("desk", "demo", "--detach"))
        self.until(lambda: len(tmux("list-windows", "-t", first).stdout.splitlines()) == 4)
        self.assertFalse(self.db("SELECT * FROM attempts"))

    def test_projection_and_cleanup(self):
        self.add()
        before = self.db("SELECT * FROM events")
        self.assertIn("priority", self.cli("plan", "demo", "--dry-run"))
        self.assertEqual(before, self.db("SELECT * FROM events"))
        self.cli("run", "demo")
        report = self.cli("report", "demo")
        self.assertIn("./rmgr review T001", report)
        self.assertTrue((self.state / "reports/demo/T001.md").exists())
        self.assertIn("inbox", self.cli("log", "T001", "--json"))
        self.assertEqual(parse(self.cli("clean", "--dry-run")), [1])
        self.cli("clean", "1", code=2)
        self.cli("clean", "1", "--confirm")
        self.assertTrue((self.state / "evidence/1/final").exists())
        self.assertEqual(parse(self.cli("clean", "--dry-run")), [])

    def test_pilots(self):
        for name in ("wills", "certificates", "witness", "feature", "who-is-we", "same-warrant"):
            path = PACKAGE / "examples" / (name + ".json")
            added = parse(self.cli("campaign", "add", str(path)))
            self.assertIn("missing_inputs", self.cli("plan", added["campaign"], "--dry-run"))

    def editor(self, program, code=0, confirm="yes"):
        script = self.tmp / "editor with spaces"
        script.write_text("from pathlib import Path\nimport sys\np=Path(sys.argv[1])\n" + program)
        import json

        cmd = self.command("review", "T001", "--editor", json.dumps([sys.executable, str(script)]))
        result = subprocess.run(
            cmd,
            env=self.env,
            cwd=self.repo,
            capture_output=True,
            text=True,
            input=confirm + "\n",
            timeout=10,
            check=False,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout

    def test_editor(self):
        self.add()
        self.cli("run", "demo")
        self.editor("pass")
        self.editor("p.write_text('')")
        self.editor("sys.exit(1)", 3)
        self.editor("p.write_text(p.read_text().replace('Digest ','Digest X'))", 3)
        action = """p.write_text(p.read_text().replace('Action ', 'Action defer') + 'wait')"""
        self.editor(action, confirm="no")
        self.editor(action)
        self.assertEqual(self.show()["state"], "inbox")
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='decision'")), 1)
        self.editor(action.replace("defer", "revise"))
        self.cli("run", "demo")
        self.assertEqual(self.show()["revision"], 2)
        self.assertIn("wait", (self.state / "evidence/2/prompt").read_text())

    def test_two_editors(self):
        self.add()
        self.cli("run", "demo")
        self.editor(
            """import subprocess
subprocess.run([sys.executable,'-m','research_manager','decide','T001','revise','--revision','1',
                '--note','new premise'],check=True,cwd=sys.argv[1].split('/state/')[0]+'/a repo ; with spaces')
p.write_text(p.read_text().replace('Action ', 'Action accept')+'old')""",
            3,
        )
        self.assertEqual(self.show()["revision"], 2)
        self.assertEqual(len(self.db("SELECT * FROM decisions")), 1)

    def test_authorize_and_stale(self):
        self.add()
        self.cli("run", "demo")
        self.cli(
            "decide",
            "T001",
            "accept",
            "--revision",
            "1",
            "--note",
            "reason",
            "--path",
            "new.py",
            "--behavior",
            "Add the test feature",
        )
        self.assertEqual(parse(self.show("T002")["scope"]), ["new.py"])
        self.cli("cancel", "T001")
        self.cli("run", "demo")
        self.assertTrue(self.show("T002")["stale"])
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 1)


class Distribution(unittest.TestCase):
    def test_archive(self):
        with tempfile.TemporaryDirectory() as root:
            dest = Path(root)
            for name in (
                "scripts/package.py",
                "README.md",
                "rmgr",
                "research_manager/prompt",
                "research_manager/secret.log",
                ".local/state/evidence",
                "state.db",
            ):
                target = dest / name
                target.parent.mkdir(exist_ok=True, parents=True)
                if name.startswith("scripts"):
                    shutil.copy(PACKAGE.parent / name, target)
                else:
                    target.write_text("fixture")
            subprocess.run(
                [sys.executable, str(dest / "scripts/package.py")], check=True, capture_output=True
            )
            with zipfile.ZipFile(dest / "dist/Casaubon.zip") as archive:
                self.assertEqual(
                    set(archive.namelist()), {"Casaubon/scripts/package.py", "Casaubon/README.md"}
                )
