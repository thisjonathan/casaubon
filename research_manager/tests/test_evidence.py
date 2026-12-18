import os
import sys
import tempfile
from pathlib import Path
from unittest import TestCase

from fixture import Repo

from research_manager import casebook, evidence, protocol, verify
from research_manager.fake import negative
from research_manager.store import PACKAGE, Conflict, encode, parse

# This executable is private to a temporary PATH. No provider or user configuration.
STUB = r"""
import json,os,sys,subprocess
from pathlib import Path
if sys.argv[1]=='--version':
    print('codex-cli 0.172.0')
elif '--help' in sys.argv:
    print(os.environ['FLAGS'])
elif sys.argv[1]=='login':
    print('local fixture')
else:
    assert sys.argv[1]=='exec' and sys.argv[-1]=='-'
    assert 'approval_policy="never"' in sys.argv and 'mcp_servers={}' in sys.argv
    assert 'sandbox_workspace_write.network_access=false' in sys.argv
    assert 'shell_environment_policy.set.PYTHONDONTWRITEBYTECODE="1"' in sys.argv
    assert 'web_search="disabled"' in sys.argv
    purpose=Path(sys.argv[sys.argv.index('--output-schema')+1]).stem
    info=json.loads(Path(os.environ["FAKE"]).read_text())
    prompt=sys.stdin.read()
    context=json.loads(prompt.splitlines()[-1])
    if purpose=='critic':
        assert 'No second line in the fixture' not in prompt
        assert sys.argv[sys.argv.index('--sandbox')+1]=='read-only'
        result=dict(verdict='pass',observed=['Read repository']*len(context['criteria']),objection='Limited data',
                    reproduction='Repeated',reproduction_status='reproduced',
                    criteria_basis='computation',qualifications=[],unresolved=[],followups=[])
        result.update(info.get("critic",{}))
    else:
        edits=info.get('by_question',{}).get(context["question"],info.get('write',{}))
        if "by_path" in info:
            edits={p:info["by_path"][p] for p in context["allowed_edits"]}
        for name,text in edits.items():
            p=Path(name)
            p.parent.mkdir(parents=True,exist_ok=True)
            if text is None: p.unlink()
            elif text=='link': p.symlink_to(os.environ['FAKE'])
            elif text=='hard': os.link(os.environ['FAKE'],p)
            else: p.write_text(text)
        if info.get("commit"):
            subprocess.run(['git','commit','--allow-empty','-qm','unexpected'],check=True)
        result=info.get("result_by_question",{}).get(context["question"],info["result"])
    Path(sys.argv[sys.argv.index('--output-last-message')+1]).write_text(json.dumps(result))
    print('{"type":"unknown"}')
    print(info.get('event','{"type":"turn.completed","usage":{"total_tokens":5}}'))
"""


class StubRepo(Repo):
    def setUp(self):
        super().setUp()
        from research_manager.adapter import FLAGS

        stub = self.tmp / "codex"
        stub.write_text("#!" + sys.executable + "\n" + STUB)
        stub.chmod(0o700)
        self.env.update(
            PATH=str(self.tmp) + ":" + self.env["PATH"],
            FLAGS=" ".join(FLAGS),
            FAKE=str(self.tmp / "response"),
        )
        self.patch = dict(
            self.demo,
            autonomy="patch",
            paths=["new.py", "old.py", "tests", "agda", "sources"],
            seeds=[dict(self.demo["seeds"][0], role="implement")],
        )

    def launch(self, campaign=None, **step):
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), **step}))
        d = campaign or self.patch
        self.add(d)
        self.cli("run", d["id"], "--worker", "codex")


class Evidence(StubRepo):
    def test_new_delete_export_and_manual(self):
        (self.repo / "old.py").write_text("old")
        self.git("add", "old.py")
        self.git("commit", "-qm", "add old")
        head = self.git("rev-parse", "HEAD")
        (self.repo / "old.py").write_text("dirty")
        (self.repo / "keep").write_bytes(b"\0\1")
        self.patch["seeds"][0]["question"] = "$(touch marker); ' && false"
        self.launch(write={"old.py": None, "new.py": "print(1)\n"})
        t = self.show()
        self.assertEqual(t["state"], "inbox")
        self.assertEqual(self.git("rev-parse", t["candidate_oid"] + "^"), head)
        self.assertIn("deleted file", self.cli("diff", "T001"))
        self.assertIn("new file", self.cli("diff", "T001"))
        self.assertEqual(self.git("rev-parse", "refs/rmgr/demo/1"), t["candidate_oid"])
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual((self.repo / "old.py").read_text(), "dirty")
        self.assertEqual((self.repo / "keep").read_bytes(), b"\0\1")
        self.assertFalse((self.repo / "marker").exists())
        dest = self.tmp / "export"
        self.cli("export", "demo", str(dest))
        self.assertGreater(casebook.validate(dest), 3)
        self.assertFalse(list(dest.rglob("stdout")))
        self.assertEqual((dest / "inputs" / t["candidate_oid"] / "README.md").read_text(), "fixture\n")
        (dest / "tasks.json").write_text("corrupt")
        self.assertRaises(Conflict, casebook.validate, dest)
        result = self.cli("decide", "T001", "accept", "--revision", "1", "--note", "keep")
        self.assertIn("git cherry-pick", result)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_quarantine(self):
        for i, step in enumerate(
            [
                {"write": {"new.py": "link"}},
                {"write": {"research_manager/x": "x"}},
                {"commit": True},
                {"write": {"new.py": "hard"}},
                {"write": {"new.py": "binary\0"}},
            ]
        ):
            self.launch(dict(self.patch, id=f"q{i}"), **step)
            self.assertEqual(self.show(f"T{i + 1:03}")["reason"], "quarantine")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_artifact(self):
        result = dict(negative(), artifacts=["input.txt"])
        self.launch(
            dict(self.demo, seeds=[dict(self.demo["seeds"][0], role="experiment")]),
            result=result,
            write={".rmgr-scratch/input.txt": "example"},
        )
        self.assertEqual(self.show()["state"], "accepted")
        self.assertEqual((self.state / "trees/2/.rmgr-scratch/input.txt").read_text(), "example")

    def test_closed_protocol(self):
        self.env["FLAGS"] = "--sandbox"
        self.add()
        self.cli("run", "demo", "--worker", "codex", code=3)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 0)

    def test_failed_terminal(self):
        self.launch(self.demo, event='{"type":"turn.failed"}')
        self.assertEqual(self.show()["state"], "failed")

    def test_trusted_profiles(self):
        (self.repo / "casaubon").mkdir()
        # A namespace package would defer to the real checkout on PYTHONPATH.
        (self.repo / "casaubon/__init__.py").touch()
        (self.repo / "casaubon/__main__.py").write_text(
            'import pathlib,sys\nprint("OPEN" if not pathlib.Path("new.py").exists() else "BOTH")\n'
            'if "generate" in sys.argv: pathlib.Path("agda/Sessions.agda").write_text("drift")\n'
        )
        (self.repo / "Makefile").write_text("test:\n\ttest ! -e new.py\n")
        (self.repo / "agda").mkdir()
        for name in ("Sessions", "Councils"):
            (self.repo / "agda" / (name + ".agda")).write_text("original")
        self.git("add", "Makefile", "casaubon", "agda")
        self.git("commit", "-qm", "profile")
        self.launch(write={"new.py": "value = 1", "sources/example": "example"})
        self.assertEqual(self.show()["state"], "inbox")
        checks = parse(self.cli("verify", "T001", "--revision", "1", "--trusted", "--json"))
        self.assertEqual(checks["candidate-tests"]["baseline"], "pass")
        self.assertEqual(checks["base-regenerate"]["status"], "fail")
        self.assertEqual(checks["candidate-regenerate"]["status"], "fail")
        self.assertEqual(checks["candidate-verdicts"]["delta"][0]["after"], "BOTH")
        self.assertEqual(self.show()["state"], "inbox")
        self.assertEqual(self.show()["revision"], 2)
        self.cli("decide", "T001", "accept", "--revision", "1", "--note", "stale", code=3)

    def test_withdrawal(self):
        a = self.demo["seeds"][0]
        self.add(dict(self.demo, seeds=[a, dict(a, key="b", question="Next?", depends_on=["a"])]))
        self.cli("run", "demo")
        self.cli("decide", "T001", "accept", "--revision", "1", "--note", "OK")
        self.cli("run", "demo")
        self.cli("cancel", "T001")
        self.assertTrue(self.show("T002")["stale"])
        self.cli("decide", "T002", "accept", "--revision", "1", "--note", "old", code=3)


class Contracts(TestCase):
    def test_schemas(self):
        for name, schema in protocol.SCHEMAS.items():
            self.assertEqual(schema, parse((PACKAGE / "schemas" / (name + ".json")).read_text()))
        for bad in [
            dict(negative(), limitations=[]),
            dict(negative(), extra="oops"),
            dict(negative(), outcome="blocked"),
            dict(negative(), artifacts=["../x"]),
        ]:
            self.assertRaises(ValueError, protocol.validate, "work", bad)

    def test_missing_agda(self):
        from unittest.mock import patch

        with patch("shutil.which", return_value=None):
            checks = verify.pending({"inputs": '["agda/All.agda"]'}, {}, {"purpose": "work"})
        self.assertEqual(checks["proof"]["status"], "unavailable")

    def test_paths(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "x").symlink_to(root)
            (root / "test").write_text("secret")
            self.assertRaises(OSError, evidence.safe_read, root, "x/test")
            os.link(root / "test", root / "hard")
            self.assertRaises(Conflict, evidence.safe_read, root, "hard")
