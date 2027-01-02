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
    print('--permission-profile' if sys.argv[1]=='sandbox' else os.environ['FLAGS'])
elif sys.argv[1]=='login':
    print('local fixture')
else:
    assert sys.argv[1]=='exec' and sys.argv[-1]=='-'
    assert 'approval_policy="never"' in sys.argv and 'mcp_servers={}' in sys.argv
    assert 'permissions.rmgr.network.enabled=false' in sys.argv
    assert 'default_permissions="rmgr"' in sys.argv and '--sandbox' not in sys.argv
    assert 'shell_environment_policy.set.PYTHONDONTWRITEBYTECODE="1"' in sys.argv
    assert 'web_search="disabled"' in sys.argv
    purpose=Path(sys.argv[sys.argv.index('--output-schema')+1]).stem
    info=json.loads(Path(os.environ["FAKE"]).read_text())
    prompt=sys.stdin.read()
    context=json.loads(prompt.splitlines()[-1])
    scratch=Path(context['scratch_dir'])
    assert scratch.parent.parent==Path.cwd().parent.parent
    if 'review_file' in context:
        assert purpose=='critic' and context['allowed_edits']==[]
        review=scratch/context['review_file']
        assert list(scratch.iterdir())==[review]
        assert (Path.cwd()/context['inputs'][0]).is_file()
        context=json.loads(review.read_text().splitlines()[-1])
        assert context['role']=='critic' and context['allowed_edits']==[]
    else:
        assert not list(scratch.iterdir())
    assert 'shell_environment_policy.set.TMPDIR='+json.dumps(str(scratch),ensure_ascii=False) in sys.argv
    (scratch/'Session.agda').write_text('module Session where')
    (scratch/'Session.agdai').write_bytes(b'cache')
    if info.get("browser"):
        import time
        output=Path(context['browser_results'])
        grant=next(v for v in sys.argv if v.startswith('permissions.rmgr.filesystem='))
        assert json.dumps(str(output), ensure_ascii=False)+'="read"' in grant
        (scratch/'browser-1.html').write_text('<h1>'+purpose+'</h1>')
        (scratch/'plan').write_text(json.dumps({"width":320,"height":800,"steps":[{"keys":[],"screenshot":True}]}))
        (scratch/'plan').rename(scratch/'browser-1.json')
        for _ in range(300):
            if (output/'1/report.json').exists():break
            time.sleep(0.04)
        data=json.loads((output/'1/report.json').read_text())
        assert data['status']=='pass' and (output/'1/1.png').read_bytes()
    else:
        assert 'browser_results' not in context
    if purpose=='critic':
        assert 'No second line in the fixture' not in prompt
        if info.get("critic_edit"):
            Path(info["critic_edit"]).write_text("changed")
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
        critic = parse((self.state / "evidence/2/prompt").read_text().splitlines()[-1])
        self.assertEqual(critic["base"], head)
        self.assertEqual(critic["candidate_diff"], (self.state / "evidence/1/candidate.diff").read_text())
        self.assertIn("-old", critic["candidate_diff"])
        self.assertNotIn("dirty", critic["candidate_diff"])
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
        self.assertEqual((self.state / "evidence/1/artifacts/input.txt").read_text(), "example")
        self.assertFalse(list((self.state / "scratch").iterdir()))
        for aid in (1, 2):
            folder = self.state / "evidence" / str(aid)
            ctx = parse((folder / "prompt").read_text().splitlines()[-1])
            scratch = self.state / "scratch" / str(aid)
            self.assertEqual(ctx["scratch_dir"], str(scratch))
            args = parse((folder / "receipt").read_text())["argv"]
            profile = next(arg for arg in args if arg.startswith("permissions.rmgr.filesystem="))
            self.assertIn(f'{encode(str(scratch))}="write"', profile)
            tree = self.state / "trees" / str(aid)
            self.assertIn(f'{encode(str(tree))}="read"', profile)
            self.assertIn(f'{encode(str(self.state))}="deny"', profile)
            self.assertEqual('rmgr-scratch"="write"' in profile, aid == 1)
            self.assertEqual(profile.count('="write"'), 2 if aid == 1 else 1)
            self.assertFalse(list(tree.rglob("*.agdai")))

    def test_critic_cannot_replace_evidence_or_edit_sources(self):
        for i, path in enumerate((".rmgr-scratch/input.txt", "README.md")):
            self.launch(
                dict(self.demo, id=f"tamper{i}", seeds=[dict(self.demo["seeds"][0], role="experiment")]),
                result=dict(negative(), artifacts=["input.txt"]),
                write={".rmgr-scratch/input.txt": "original"},
                critic_edit=path,
            )
            self.assertEqual(self.show(f"T00{i + 1}")["reason"], "quarantine")
            self.assertEqual(
                (self.state / f"evidence/{2 * i + 1}/artifacts/input.txt").read_text(), "original"
            )
            self.assertFalse(list((self.state / "scratch").iterdir()))

    def test_scratch_does_not_follow_links_or_leak_across_failures(self):
        from types import SimpleNamespace

        from research_manager.supervisor import private_scratch

        state = SimpleNamespace(state=self.state)
        with private_scratch(state, 3) as other:
            marker = other / "private"
            marker.write_text("keep")
            with (
                self.assertRaisesRegex(RuntimeError, "interrupted"),
                private_scratch(state, 4) as scratch,
            ):
                (scratch / "linked").symlink_to(other, target_is_directory=True)
                raise RuntimeError("interrupted")
            self.assertFalse(scratch.exists())
            self.assertEqual(marker.read_text(), "keep")
        self.assertFalse(other.exists())

    def test_closed_protocol(self):
        self.env["FLAGS"] = "--sandbox"
        self.add()
        self.cli("run", "demo", "--worker", "codex", code=3)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 0)

    def test_failed_terminal(self):
        self.launch(self.demo, event='{"type":"turn.failed"}')
        self.assertEqual(self.show()["state"], "failed")
        self.assertFalse(list((self.state / "scratch").iterdir()))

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
