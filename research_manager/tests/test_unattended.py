"""Cache and unattended integration regressions. All checkouts and workers are fixtures."""

import os
import subprocess
import sys
from pathlib import Path

from test_evidence import StubRepo

from research_manager import evidence
from research_manager.fake import negative
from research_manager.store import PACKAGE, Conflict, encode, parse

CACHE = "casaubon/__pycache__/dialogue.cpython-312.pyc"
PATCH = {"tests/test_case.py": "raise AssertionError('local execution was not authorized')\n"}


class Bytecode(StubRepo):
    def test_untracked_cache_is_not_an_edit(self):
        self.launch(
            write={**PATCH, CACHE: "header\0cache", "__pycache__/lib.cpython-312.opt-1.pyc": "x\0y"}
        )
        t = self.show()
        self.assertEqual(t["reason"], "verification required")
        self.assertEqual(t["packet"]["evidence"]["author"]["changed"], list(PATCH))
        self.assertNotIn("__pycache__", self.git("ls-tree", "-r", "--name-only", t["candidate_oid"]))
        self.assertTrue((self.state / "trees/1" / CACHE).is_file())
        self.launch(dict(self.demo, id="read"), write={CACHE: "x\0y"})
        self.assertEqual(self.show("T002")["state"], "accepted")

    def test_cache_exception_preserves_file_checks(self):
        cache = self.repo / CACHE
        cache.parent.mkdir(parents=True)
        cache.write_text("tracked")
        self.git("add", "-f", CACHE)
        self.git("commit", "-qm", "tracked cache-shaped path")
        head = self.git("rev-parse", "HEAD")
        tree = self.tmp / "checkout"
        self.git("worktree", "add", "--detach", str(tree), head)
        cache = tree / CACHE
        cache.write_text("changed")
        self.assertIn(CACHE, evidence.changes(tree, head))
        cache.unlink()
        self.assertIsNone(evidence.changes(tree, head)[CACHE])
        bad = cache.with_name("other.cpython-312.pyc")
        bad.symlink_to(tree / "README.md")
        self.assertRaises(Conflict, evidence.changes, tree, head)
        bad.unlink()
        os.link(tree / "README.md", bad)
        self.assertRaises(Conflict, evidence.changes, tree, head)
        bad.unlink()
        for path in ("__pycache__/x.py", "other.cpython-312.pyc", "__pycache__/x.bin"):
            target = tree / path
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(b"bad\0")
            self.assertRaises(Conflict, evidence.changes, tree, head)
            target.unlink()

    def legacy(self):
        # Recreate the old behavior without forging the receipt, attempt or packet.
        legacy = self.tmp / "legacy"
        legacy.mkdir()
        (legacy / "sitecustomize.py").write_text(
            "from research_manager import evidence\nevidence.bytecode = lambda path: False\n"
        )
        original = self.env["PYTHONPATH"]
        self.env["PYTHONPATH"] = str(legacy) + os.pathsep + original
        self.launch(write={**PATCH, CACHE: "compiled\0"})
        self.env["PYTHONPATH"] = original
        self.assertEqual(self.show()["reason"], "quarantine")

    def test_recover_retains_original_and_dispatches_only_the_critic(self):
        self.legacy()
        old = self.db("SELECT * FROM attempts")
        original = self.db("SELECT * FROM packets")[0]
        recovered = parse(self.cli("recover", "--bytecode", "T001", "--json"))
        self.assertEqual(recovered["changed"], list(PATCH))
        self.assertEqual(recovered["state"], "awaiting_critic")
        self.assertEqual(old, self.db("SELECT * FROM attempts"))
        self.cli("recover", "--bytecode", "T001", code=3)
        self.cli("run", "demo")
        task = self.show()
        self.assertEqual(task["state"], "inbox")
        self.assertEqual(task["revision"], 2)
        self.assertEqual(task["budget"]["spent"], 2)
        self.assertEqual(task["candidate_oid"], recovered["candidate"])
        self.assertEqual(task["packet"]["evidence"]["critic"]["result"]["verdict"], "pass")
        self.assertEqual(self.db("SELECT * FROM packets WHERE revision=1")[0], original)
        self.assertIn("tests/test_case.py", self.cli("diff", "T001"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_recovery_rejects_other_edits_and_damaged_evidence(self):
        self.legacy()
        tree = self.state / "trees/1"
        extra = tree / "unexpected"
        extra.write_text("unapproved")
        self.cli("recover", "--bytecode", "T001", code=3)
        extra.unlink()
        (self.state / "evidence/1/final").write_text("changed")
        self.cli("recover", "--bytecode", "T001", code=2)
        self.assertFalse(self.git("for-each-ref", "refs/rmgr"))
        self.assertEqual(self.show()["reason"], "quarantine")

    def test_wrapper_uses_compatible_python_and_honors_override(self):
        python = self.tmp / "python3"
        python.write_text("#!/bin/sh\nexit 1\n")
        python.chmod(0o700)
        (self.tmp / "python3.12").symlink_to(sys.executable)

        def run(**env):
            return subprocess.run(
                [str(PACKAGE.parent / "rmgr"), "status", "--json"],
                cwd=self.repo,
                env={**self.env, **env},
                check=False,
                capture_output=True,
                text=True,
            )

        self.assertEqual(run().returncode, 0)
        self.assertEqual(run(RMGR_PYTHON=str(python)).returncode, 2)
        self.assertEqual(run(RMGR_PYTHON=sys.executable).returncode, 0)


class Unattended(StubRepo):
    def test_staged_manager_work_is_preserved_and_never_landed(self):
        self.add(self.patch)
        manager = self.repo / "research_manager"
        manager.mkdir()
        path = manager / "approvals.py"
        path.write_text("staged\n")
        self.git("add", "research_manager")
        path.write_text("also edited\n")
        staged = self.git("diff", "--cached", "--binary")
        (self.repo / "outside").write_text("mine")
        self.git("add", "outside")
        self.cli("run", "demo", "--fast-n-loose", code=3)
        self.git("restore", "--staged", "outside")
        (self.repo / "outside").unlink()
        result = self.run_fast(write=PATCH)
        self.assertIn("T001", result["integrated"])
        self.assertEqual(self.git("diff", "--cached", "--binary"), staged)
        self.assertEqual(path.read_text(), "also edited\n")
        self.assertEqual(self.git("diff", "--name-only", "HEAD^", "HEAD"), "tests/test_case.py")

    def run_fast(self, **info):
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), **info}))
        return parse(self.cli("run", "demo", "--worker", "codex", "--fast-n-loose", "--json"))

    def test_land_each_patch_and_record_rollback(self):
        seed = self.patch["seeds"][0]
        self.patch["seeds"].append(dict(seed, key="b", question="A second patch?"))
        self.patch["limits"] = {"calls": 4}
        self.add(self.patch)
        patches = {"a": PATCH, "b": {"tests/test_second.py": "# second\n"}}
        run = self.run_fast(
            by_question={item["question"]: patches[item["key"]] for item in self.patch["seeds"]}
        )
        self.assertEqual(run["fast_n_loose"]["rollback"], self.head)
        self.assertEqual(set(run["integrated"]), {"T001", "T002"})
        self.assertEqual(self.git("rev-parse", "HEAD~2"), self.head)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(
            set(self.git("diff", "--name-only", self.head).splitlines()),
            {"tests/test_case.py", "tests/test_second.py"},
        )
        self.assertEqual(run["calls"], 4)
        self.assertEqual(run["stop_reason"], "call limit")
        self.assertIn("local checks bypassed", self.cli("summary", "demo"))
        self.assertTrue(
            all(d["author"] == "rmgr --fast-n-loose" for d in self.db("SELECT * FROM decisions"))
        )
        self.assertFalse(self.db("SELECT * FROM events WHERE kind='integration_ready'"))
        self.assertFalse(self.db("SELECT * FROM checks WHERE status='pass'"))
        old = self.git("rev-parse", "HEAD")
        self.cli("run", "demo")
        self.assertEqual(self.git("rev-parse", "HEAD"), old)
        self.assertIsNone(parse(self.cli("summary", "demo", "--json"))["fast_n_loose"])

    def test_conflict_is_left_for_review(self):
        seed = self.patch["seeds"][0]
        self.patch["seeds"].append(dict(seed, key="b", question="Clashing patch?"))
        self.add(self.patch)
        run = self.run_fast(write=PATCH)
        self.assertEqual(len(run["integrated"]), 1)
        self.assertEqual(len(run["integration_blocked"]), 1)
        self.assertIn("Patch conflict", self.cli("monitor", "demo", "--once"))
        blocked = next(iter(run["integration_blocked"]))
        self.assertIn("./rmgr review " + blocked, self.cli("inbox"))
        self.assertEqual(self.git("rev-parse", "HEAD^"), self.head)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.show(next(iter(run["integration_blocked"])))["state"], "inbox")

    def test_critic_and_dirty_target_guards(self):
        self.add(self.patch)
        (self.repo / "mine").write_text("keep")
        self.cli("run", "demo", "--fast-n-loose", code=3)
        self.assertFalse(self.db("SELECT * FROM attempts"))
        (self.repo / "mine").unlink()
        run = self.run_fast(write=PATCH, critic={"unresolved": ["counterexample"]})
        self.assertFalse(run["integrated"])
        self.assertIn("T001", run["integration_blocked"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_existing_patches_require_explicit_flag(self):
        self.launch(write=PATCH)
        self.cli("integrate", "--campaign", "demo")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.show()["state"], "inbox")
        self.cli("integrate", "T001", "--fast-n-loose", "--trusted", "garbage", code=2)
        result = parse(self.cli("integrate", "--campaign", "demo", "--fast-n-loose", "--json"))
        self.assertEqual(result["commits"]["T001"], self.git("rev-parse", "HEAD"))
        self.assertEqual(self.show()["integration"]["mode"], "fast-n-loose")

    def test_next_task_can_use_integrated_parent(self):
        seed = self.patch["seeds"][0]
        child = dict(seed, key="child", question="Extend it?", depends_on=["a"])
        self.patch["seeds"].append(child)
        self.add(self.patch)
        run = self.run_fast(
            by_question={seed["question"]: PATCH, child["question"]: {"tests/test_more.py": "# more\n"}}
        )
        self.assertEqual(list(run["integrated"]), ["T001", "T002"])
        self.assertEqual(self.show("T002")["base_oid"], self.show("T001")["candidate_oid"])
        self.assertEqual(self.git("rev-parse", "HEAD~2"), self.head)

    def test_audit_recovery_does_not_merge_again(self):
        self.add(self.patch)
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), "write": PATCH}))
        proc = self.start(
            "--worker",
            "codex",
            "--fast-n-loose",
            inject="""import os, signal, sys
from research_manager import policy
policy.record_decision=lambda *args, **kwargs: os.kill(os.getpid(),signal.SIGKILL)""",
        )
        self.assertLess(proc.wait(12), 0)
        landed = self.git("rev-parse", "HEAD")
        self.assertNotEqual(landed, self.head)
        self.assertEqual(self.show()["state"], "inbox")
        self.cli("recover")
        self.cli("recover")
        self.assertEqual(self.git("rev-parse", "HEAD"), landed)
        self.assertEqual(self.show()["integration"]["commit"], landed)
        self.assertEqual(len(self.db("SELECT * FROM decisions")), 1)

    def test_known_failure_cannot_be_bypassed(self):
        (self.repo / "casaubon").mkdir()
        (self.repo / "casaubon/__init__.py").touch()
        (self.repo / "casaubon/__main__.py").write_text("raise SystemExit(1)\n")
        self.git("add", "casaubon")
        self.git("commit", "-qm", "failing baseline")
        head = self.git("rev-parse", "HEAD")
        self.launch(write=PATCH)
        self.cli("verify", "T001", "--revision", "1", "--trusted")
        report = self.cli("show", "T001")
        self.assertIn("base-replay", report)
        self.assertIn("/stderr", report)
        self.assertIn("./rmgr verify T001 --revision 2 --trusted", report)
        result = parse(self.cli("integrate", "T001", "--fast-n-loose", "--json"))
        self.assertIn("incomplete", result["blocked"]["T001"])
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.show()["state"], "inbox")
