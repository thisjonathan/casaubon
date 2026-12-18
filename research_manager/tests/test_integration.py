"""End-to-end rehearsals in a disposable repository. The CLI fixture never contacts a provider."""

import subprocess
import sys
from pathlib import Path

from test_evidence import StubRepo

from research_manager.fake import negative
from research_manager.store import encode, parse

TEST = """import unittest
from pathlib import Path

class Coverage(unittest.TestCase):
    def test_observation(self):
        self.assertEqual(Path("README.md").read_text().splitlines(), ["fixture"])
"""


class Integration(StubRepo):
    def setUp(self):
        super().setUp()
        for package in ("tests", "casaubon"):
            (self.repo / package).mkdir()
            (self.repo / package / "__init__.py").touch()
        (self.repo / "casaubon/__main__.py").write_text('print("OPEN")\n')
        (self.repo / "tests/test_existing.py").write_text(TEST)
        (self.repo / "Makefile").write_text("test:\n\t$(PYTHON) -m unittest discover -s tests\n")
        self.git("add", ".")
        self.git("commit", "-qm", "verification fixture")
        self.head = self.git("rev-parse", "HEAD")

    def preview(self, *args):
        return parse(self.cli("integrate", *args, "--json"))

    def terminal(self, answers, *args, code=0, setup=""):
        program = (
            """import sys
from research_manager.__main__ import main
sys.stdin.isatty = sys.stdout.isatty = lambda: True
"""
            + setup
            + "\nsys.exit(main())"
        )
        proc = subprocess.run(
            [sys.executable, "-c", program, "integrate", *args],
            cwd=self.repo,
            env=self.env,
            text=True,
            input=answers,
            capture_output=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, code, proc.stderr)
        return proc.stdout

    def check_batch(self, *args, code=0):
        batch = self.preview(*args)
        output = self.cli("integrate", *args, "--trusted", batch["preview"], "--json", code=code)
        if not code:
            return parse(output)

    def promote_pair(self, second=TEST):
        seed = self.demo["seeds"][0]
        self.add(
            dict(
                self.demo,
                limits={"calls": 4, "max_tasks": 2},
                seeds=[seed, dict(seed, key="b", question="Check another case?")],
            )
        )
        self.cli("run", "demo", *self.script({"work": {"kind": "negative"}}))
        self.git("commit", "--allow-empty", "-qm", "newer checkout")
        self.head = self.git("rev-parse", "HEAD")
        command = (
            "promote",
            "--campaign",
            "demo",
            "--as",
            "regression-test",
            "--id",
            "night",
            "--wall-minutes",
            "1440",
            "--json",
        )
        plan = parse(self.cli(*command, "--dry-run"))
        self.assertTrue(all(item["base_changed"] for item in plan["sources"]))
        self.assertEqual(len(self.db("SELECT * FROM campaigns")), 1)
        created = parse(self.cli(*command))
        self.assertEqual(parse(self.cli(*command)), created)
        self.assertEqual(created["limits"]["wall_minutes"], 1440)
        self.assertEqual(created["limits"], plan["limits"])
        self.assertEqual(created["limits"]["calls"], 96)
        self.assertEqual(created["limits"]["max_tasks"], 48)
        self.assertEqual(self.show()["budget"]["remaining"], 0)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 4)
        return {"tests/test_rmgr_t001.py": TEST, "tests/test_rmgr_t002.py": second}

    def pair(self, second=TEST):
        files = self.promote_pair(second)
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), "by_path": files}))
        self.cli("run", "night", "--worker", "codex")
        for index, tid in enumerate(("T003", "T004")):
            t = self.show(tid)
            self.assertEqual(t["state"], "inbox", t["reason"])
            self.assertEqual(t["base_oid"], self.head)
            self.assertEqual(parse(t["scope"]), [list(files)[index]])
            folder = self.state / "evidence" / str(t["attempts"][0]["id"])
            prior = parse((folder / "prompt").read_text().splitlines()[-1])["prior"][0]
            self.assertEqual(prior["task"], t["seed"])
            self.assertEqual(prior["evidence"]["accepted_claims"], negative()["claims"])
        return ("--campaign", "night")

    def test_overnight_promotion_runs_followups_past_four_calls(self):
        files = self.promote_pair()
        proposal = {
            "role": "experiment",
            "question": "Count the words on the pinned tree?",
            "accept": ["Report the count"],
            "why": "Check a different property",
        }
        # As in unfettered, both critics and the second author proposed experiments.
        second = self.show("T004")["question"]
        author = dict(negative(), followups=[dict(proposal, question="Count characters?")])
        reply = {
            "result": negative(),
            "result_by_question": {second: author},
            "critic": {"followups": [proposal]},
            "by_path": files,
        }
        Path(self.env["FAKE"]).write_text(encode(reply))
        run = parse(
            self.cli("run", "night", "--worker", "codex", "--fast-n-loose", "--until", "+24h", "--json")
        )
        self.assertEqual(set(run["integrated"]), {"T003", "T004"})
        self.assertEqual(run["stop_reason"], "drained")
        self.assertEqual(run["calls"], 10)
        self.assertEqual(run["call_limit"], 96)
        children = self.db(
            "SELECT parent, state, scope FROM tasks WHERE role='experiment' ORDER BY parent"
        )
        self.assertEqual([t["parent"] for t in children], ["T003", "T004", "T004"])
        for child in children:
            self.assertEqual(child["state"], "accepted")
            self.assertEqual(parse(child["scope"]), [])

    def test_explicit_promotion_limits(self):
        self.add()
        self.cli("run", "demo", *self.script({"work": {"kind": "negative"}}))
        command = ("promote", "T001", "--as", "regression-test", "--calls", "9", "--max-tasks", "1")
        self.cli(*command)
        self.cli("run", "promote-T001", "--until", "+30m")
        limits = parse(self.cli(*command, "--json"))["limits"]
        self.assertEqual(limits["calls"], 9)
        self.assertEqual(limits["max_tasks"], 1)

    def test_campaign_to_one_verified_commit(self):
        args = self.pair()
        self.assertIn("./rmgr integrate --campaign night", self.cli("summary", "night"))
        subset = self.preview(*args, "--exclude", "T004")
        self.assertEqual([t["id"] for t in subset["tasks"]], ["T003"])
        self.assertIn("--exclude T004", subset["next"])
        self.cli("integrate", *args, "--exclude", "T002", code=2)
        self.cli("integrate", *args, "--trusted", subset["preview"], code=3)
        before = self.db("SELECT * FROM events")
        text = self.cli("integrate", *args)
        self.assertIn("tests/test_rmgr_t001.py", text)
        self.assertIn("tests/test_rmgr_t002.py", text)
        self.assertEqual(before, self.db("SELECT * FROM events"))
        self.cli("integrate", *args, "--trusted", "stale", code=3)
        self.assertEqual(self.show("T003")["revision"], 1)
        ready = self.check_batch(*args)
        self.assertIn("combined", ready["checks"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.show("T003")["revision"], 2)
        token = ready["confirmation"]
        self.cli("integrate", "--confirm", token[:-1] + ("1" if token[-1] == "0" else "0"), code=3)
        self.assertIn(
            "Integrated T003, T004", self.cli("integrate", "--confirm", token, "--note", "Reviewed")
        )
        self.assertEqual(self.git("rev-parse", "HEAD^"), self.head)
        self.assertEqual(self.git("rev-parse", "HEAD"), ready["commit"])
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(len(list((self.repo / "tests").glob("test_rmgr_*.py"))), 2)
        for tid in ("T003", "T004"):
            task = self.show(tid)
            self.assertEqual(task["state"], "accepted")
            self.assertEqual(task["integration"]["commit"], ready["commit"])
            self.assertEqual(task["decisions"][0]["packet_digest"], task["digest"])
            self.assertEqual(task["decisions"][0]["note"], "Reviewed")
        self.assertIn("Already integrated", self.cli("integrate", "--confirm", token))
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='integrated'")), 2)
        self.assertFalse(self.preview(*args)["tasks"])

    def test_terminal_one_command_for_batch(self):
        args = self.pair()
        text = self.terminal("yes\ny\n", *args)
        self.assertEqual(text.count("Trust the code"), 1)
        self.assertEqual(text.count("Approve 2 patches"), 1)
        self.assertIn("All checks passed", text)
        self.assertIn("Integrated T003, T004", text)
        self.assertNotIn("--trusted", text)
        self.assertNotIn("--confirm", text)
        self.assertEqual(self.git("rev-parse", "HEAD^"), self.head)
        self.assertEqual(len(self.db("SELECT * FROM decisions")), 2)

    def test_terminal_defaults_to_no_and_respects_read_only_options(self):
        self.launch(write={"tests/test_extra.py": TEST})
        for option in ("--dry-run", "--json"):
            self.assertNotIn("Trust the code", self.terminal("y\ny\n", "T001", option))
        for answer in ("", "\n", "not sure\n"):
            self.assertIn("No checks run", self.terminal(answer, "T001"))
        self.assertEqual(self.show()["revision"], 1)
        self.assertIn("No changes merged", self.terminal("y\nn\n", "T001"))
        self.assertEqual(self.show()["revision"], 2)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_terminal_rechecks_while_waiting_for_trust(self):
        self.launch(write={"tests/test_extra.py": TEST})
        setup = """import builtins, subprocess
def change(prompt):
    subprocess.run([sys.executable,'-m','research_manager','cancel','T001'],check=True)
    return 'yes'
builtins.input = change"""
        self.terminal("", "--campaign", "demo", setup=setup, code=3)
        self.assertEqual(self.show()["revision"], 1)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_manager_edits_survive_verification_and_fast_forward(self):
        (self.repo / "research_manager").mkdir()
        launcher = self.repo / "rmgr"
        manager = self.repo / "research_manager/existing.py"
        new = self.repo / "research_manager/untracked.py"
        for path in (launcher, manager):
            path.write_text("# tracked\n")
        self.git("add", "rmgr", "research_manager")
        self.git("commit", "-qm", "manager baseline")
        self.launch(write={"tests/test_new.py": TEST})
        for path in (launcher, manager, new):
            path.write_text("# local work\n")
        before = self.git("status", "--porcelain", "--untracked-files=all")
        ready = self.check_batch("T001")
        confirm = ("integrate", "--confirm", ready["confirmation"])
        self.git("add", "rmgr")
        self.cli(*confirm, code=3)
        self.git("restore", "--staged", "rmgr")
        unrelated = self.repo / "unrelated.txt"
        unrelated.write_text("keep")
        self.cli(*confirm, code=3)
        unrelated.unlink()
        self.cli(*confirm)
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all"), before)
        self.assertEqual(self.git("diff", "--name-only", "HEAD^", "HEAD"), "tests/test_new.py")
        for path in (launcher, manager, new):
            self.assertEqual(path.read_text(), "# local work\n")

    def test_combined_failure_lands_nothing(self):
        args = self.pair(TEST + '        self.assertFalse(Path("tests/test_rmgr_t001.py").exists())\n')
        trees = self.git("worktree", "list", "--porcelain")
        self.check_batch(*args, code=3)
        self.assertEqual(self.git("worktree", "list", "--porcelain"), trees)
        for tid in ("T003", "T004"):
            self.assertEqual(self.show(tid)["reason"], "verification complete")
        self.assertFalse(self.db("SELECT * FROM events WHERE kind='integration_ready'"))
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_conflict_is_private(self):
        self.launch(write={"tests/test_clash.py": TEST})
        self.launch(dict(self.patch, id="next"), write={"tests/test_clash.py": TEST + "# different\n"})
        self.check_batch("T001", "T002", code=3)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.show()["revision"], 1)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_cancel_promoted_premise_blocks_confirmation(self):
        args = self.pair()
        token = self.check_batch(*args)["confirmation"]
        self.cli("cancel", "T001")
        self.assertTrue(self.show("T003")["stale"])
        self.cli("integrate", "--confirm", token, code=3)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_existing_approval_and_target_guards(self):
        self.launch(write={"tests/test_extra.py": TEST})
        self.cli("decide", "T001", "accept", "--revision", "1", "--note", "Earlier approval")
        self.git("commit", "--allow-empty", "-qm", "advance")
        self.cli("integrate", "T001", code=3)
        ready = self.check_batch("T001", "--onto-head")
        command = ("integrate", "--confirm", ready["confirmation"])
        (self.repo / "README.md").write_text("unrelated edit")
        self.cli(*command, code=3)
        self.assertEqual((self.repo / "README.md").read_text(), "unrelated edit")
        (self.repo / "README.md").write_text("fixture\n")
        self.git("checkout", "-qb", "wrong-target")
        self.cli(*command, code=3)
        self.git("checkout", "-q", "-")
        self.git("commit", "--allow-empty", "-qm", "advance again")
        self.cli(*command, code=3)
        self.assertFalse((self.repo / "tests/test_extra.py").exists())
        ready = self.check_batch("T001", "--onto-head")
        # Repeating a confirmation after Git succeeded but the audit transaction did not.
        self.git("merge", "--ff-only", ready["commit"])
        self.cli("integrate", "--confirm", ready["confirmation"])
        self.assertEqual(self.show()["decisions"][0]["note"], "Earlier approval")
        self.assertEqual(self.show()["revision"], 1)
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='integrated'")), 1)

    def test_implementation_still_needs_a_failing_assertion(self):
        self.launch(write={"tests/test_behavior.py": TEST, "new.py": "# change\n"})
        self.check_batch("T001", code=3)
        checks = self.show()["packet"]["evidence"]["verification"]
        self.assertEqual(checks["base-regression"]["status"], "fail")
        self.assertEqual(checks["candidate-regression"]["status"], "pass")
        batch = parse(self.cli("approve-all", "demo", "--merge", "--reckless", "--json"))
        self.assertEqual(batch["skipped"], {"T001": "failed verification"})
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertFalse(self.db("SELECT * FROM decisions"))

    def test_fix_with_a_focused_regression(self):
        (self.repo / "old.py").write_text("value = 0\n")
        self.git("add", "old.py")
        self.git("commit", "-qm", "original behavior")
        test = TEST + "        from old import value\n        self.assertEqual(value, 1)\n"
        self.launch(write={"tests/test_behavior.py": test, "old.py": "value = 1\n"})
        result = self.check_batch("T001")
        self.assertEqual(result["checks"]["T001"]["base-regression"]["exit"], 1)
        self.assertEqual(result["checks"]["T001"]["candidate-regression"]["exit"], 0)
        self.cli("integrate", "--confirm", result["confirmation"])
        self.assertEqual((self.repo / "old.py").read_text(), "value = 1\n")

    def test_critic_and_diff_guards(self):
        self.launch(write={"tests/test_a.py": TEST}, critic={"unresolved": ["Wrong expectation"]})
        self.assertEqual(self.preview("--campaign", "demo")["tasks"], [])
        self.cli("integrate", "T001", code=3)
        self.launch(
            dict(self.patch, id="next"),
            write={"tests/test_b.py": TEST},
            critic={"qualifications": ["Fixture only"]},
        )
        preview = self.preview("T002")
        self.assertEqual(preview["tasks"][0]["qualifications"], ["Fixture only"])
        aid = self.show("T002")["attempts"][0]["id"]
        (self.state / "evidence" / str(aid) / "candidate.diff").write_text("altered")
        self.cli("integrate", "T002", "--trusted", preview["preview"], code=3)
        self.assertFalse(self.db("SELECT * FROM decisions"))

    def test_artifacts_and_explicit_authority(self):
        seed = dict(self.demo["seeds"][0], role="experiment")
        self.launch(
            dict(self.demo, seeds=[seed]),
            result=dict(negative(), artifacts=["input.txt"]),
            write={".rmgr-scratch/input.txt": "reproduction notes"},
        )
        self.cli("promote", "T001", "--as", "implementation", code=2)
        self.cli("promote", "T001", "--as", "regression-test", "--path", "new.py", code=2)
        self.cli(
            "promote",
            "T001",
            "--as",
            "implementation",
            "--behavior",
            "Save the result",
            "--path",
            "research_manager",
            code=2,
        )
        self.cli("promote", "T001", "--as", "regression-test")
        self.cli("run", "promote-T001")
        self.assertIn("reproduction notes", (self.state / "evidence/3/prompt").read_text())
        self.assertFalse((self.state / "trees/3/.rmgr-scratch").exists())
        self.cli("promote", "T002", "--as", "regression-test", code=3)
        self.cli(
            "promote",
            "T001",
            "--id",
            "fix",
            "--as",
            "implementation",
            "--behavior",
            "Save the result",
            "--path",
            "new.py",
            "--path",
            "tests/test_fix.py",
        )
        self.assertEqual(parse(self.show("T003")["scope"]), ["new.py", "tests/test_fix.py"])
        (self.state / "evidence/1/artifacts/input.txt").write_text("different content")
        self.cli("run", "fix")
        self.assertEqual(self.show("T003")["reason"], "quarantine")
