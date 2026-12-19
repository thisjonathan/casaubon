"""CLI, scheduler and browser boundaries, without installing a browser in CI."""

import os
import sys
from pathlib import Path
from unittest import skipUnless
from unittest.mock import patch

from test_evidence import StubRepo

from research_manager import browser
from research_manager.fake import negative
from research_manager.store import Conflict, encode, parse, sha

PLAN = {"width": 320, "height": 800, "steps": [{"keys": ["Tab"], "focus": "probe", "screenshot": True}]}

DRIVER = """
from pathlib import Path
import hashlib, json, os, sys
assert sys.argv[1:3]==['-I','-B'] and sys.argv[3].endswith('browser_driver.py')
assert 'FAKE' not in os.environ and 'PYTHONPATH' not in os.environ
data = Path("page.html").read_bytes()
Path('1.png').write_bytes(b'png')
result = dict(browser="fixture", status="pass", html_sha256=hashlib.sha256(data).hexdigest(),
              failures=[], snapshots=[dict(screenshot="1.png")])
Path("result.json").write_text(json.dumps(result))
"""


class BrowserTests(StubRepo):
    def setUp(self):
        super().setUp()
        self.driver = self.tmp / "driver"
        self.driver.write_text("#!" + sys.executable + "\n" + DRIVER)
        self.driver.chmod(0o700)
        self.env["RMGR_BROWSER_PYTHON"] = str(self.driver)

    def test_separate_worker_and_critic_evidence_and_reset_on_restart(self):
        self.add(dict(self.demo, seeds=[dict(self.demo["seeds"][0], role="experiment")]))
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), "browser": True}))
        summary = parse(self.cli("run", "demo", "--worker", "codex", "--browser", "--json"))
        self.assertEqual(summary["browser"]["status"], "pass")
        self.assertEqual(self.show()["state"], "accepted")
        for aid, purpose in ((1, "work"), (2, "critic")):
            folder = self.state / f"evidence/{aid}"
            self.assertEqual(
                parse((folder / "receipt").read_text())["browser"],
                [{"report": "browser/1/report.json", "status": "pass"}],
            )
            report = parse((folder / "browser/1/report.json").read_text())
            self.assertEqual(report["html_sha256"], sha(f"<h1>{purpose}</h1>".encode()))
            self.assertEqual((folder / "browser/1/1.png").read_bytes(), b"png")
        self.assertFalse(list((self.state / "scratch").iterdir()))
        dest = self.tmp / "evidence-export"
        self.cli("export", "demo", str(dest))
        self.assertTrue((dest / "T001/2/browser/1/1.png").is_file())
        self.assertIsNone(parse(self.cli("run", "demo", "--json"))["browser"])

    def test_browser_failure_before_spend_and_disabled_by_default(self):
        self.add()
        self.env["RMGR_BROWSER_PYTHON"] = str(self.tmp / "missing")
        self.cli("run", "demo", "--browser", code=3)
        self.assertEqual(self.db("SELECT calls_reserved FROM campaigns")[0]["calls_reserved"], 0)
        self.assertFalse(self.db("SELECT * FROM attempts"))
        self.cli("run", "demo")
        self.assertFalse((self.state / "evidence/1/browser").exists())
        self.assertNotIn("browser_results", (self.state / "evidence/1/prompt").read_text())

    def test_standalone_and_no_overwrite(self):
        page = self.tmp / "offline.html"
        page.write_text("<b>test</b>")
        plan = self.tmp / "plan.json"
        plan.write_text(encode(PLAN))
        dest = self.tmp / "results"
        args = ("browser", str(page), "--plan", str(plan), "--output", str(dest))
        self.assertEqual(parse(self.cli(*args))["status"], "pass")
        self.assertTrue((dest / "report.json").exists())
        self.cli(*args, code=1)
        self.assertFalse(self.db("SELECT * FROM attempts"))
        self.cli("browser", "--check", str(page), code=2)

    def test_plans_cannot_run_commands_or_navigate(self):
        for plan in (
            dict(PLAN, url="file:///"),
            dict(PLAN, width=True),
            dict(PLAN, height=9999),
            dict(PLAN, steps=[{"keys": ["Meta+v"]}]),
            dict(PLAN, steps=[{"keys": [], "eval": "x"}]),
            dict(PLAN, steps=[{"keys": ["Tab"] * 129}]),
            dict(PLAN, steps=[{"keys": [], "screenshot": "x"}]),
        ):
            with self.assertRaises(ValueError):
                browser.validate(plan)
        session = browser.Session(self.repo, self.tmp / "output")
        (self.repo / "browser-1.json").write_text(encode(PLAN))
        (self.repo / "browser-1.html").symlink_to(self.repo / "README.md")
        (self.repo / "browser-2.json").write_text("{invalid")
        session.poll()
        session.poll()
        self.assertEqual([r["status"] for r in session.results], ["error", "error"])
        self.assertIsNone(session.job)

    def test_deadline_kills_browser_and_cleans_temporary_files(self):
        self.driver.write_text("#!" + sys.executable + "\nimport time\ntime.sleep(60)\n")
        with patch.dict(os.environ, {"RMGR_BROWSER_PYTHON": str(self.driver)}):
            job = browser.Job(b"<h1>demo</h1>", PLAN)
            try:
                job.end = 0
                with self.assertRaisesRegex(Conflict, "timed out"):
                    job.poll(self.tmp, 1024)
            finally:
                job.close()
        self.assertFalse(job.root.exists())
        self.assertIsNotNone(job.child.returncode)

    @skipUnless(os.getenv("RMGR_TEST_BROWSER") == "1", "opt in to installed Chrome")
    def test_real_browser_in_experiment_and_critic(self):
        self.env["RMGR_BROWSER_PYTHON"] = browser.command()[0]
        self.env["RMGR_BROWSER_CHANNEL"] = browser.command()[-1]
        self.add(dict(self.demo, seeds=[dict(self.demo["seeds"][0], role="experiment")]))
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), "browser": True}))
        self.cli("run", "demo", "--worker", "codex", "--browser")
        task = self.show()
        self.assertEqual(task["state"], "accepted", task["reason"])
        for a in task["attempts"]:
            report = parse(Path(a["browser_reports"][0]).read_text())
            self.assertEqual(report["status"], "pass", report)
            self.assertEqual(report["snapshots"][0]["text"], a["purpose"] + "\n")

    @skipUnless(os.getenv("RMGR_TEST_BROWSER") == "1", "opt in to installed Chrome")
    def test_real_offline_keyboard_and_negative_controls(self):
        self.assertEqual(browser.check()["status"], "pass")
        page = b"""<button id="probe">test</button><img src="https://example.invalid/test">
        <div style="width:2000px">wide content</div><script>throw new Error('example')</script>"""
        report = browser.run(page, PLAN, self.tmp)
        self.assertEqual(report["status"], "fail")
        self.assertTrue(report["blocked"])
        self.assertTrue(report["errors"])
        obs = report["snapshots"][0]
        self.assertGreater(obs["overflow"], 0, obs)
        self.assertEqual(obs["focus"]["id"], "probe")
        self.assertTrue(obs["focus"]["visible"])
        self.assertTrue((self.tmp / "1.png").is_file())
