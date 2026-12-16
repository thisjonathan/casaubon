"""Exercise the documented entry points and the mapping from sources to judgments."""
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from casaubon.dialogue import Session, close, status
from casaubon.registry import CASES, DOCS, ROOT, SOURCES, discover, get_case


def invoke(*args, cwd=ROOT, ok=True, stdin=""):
    result = subprocess.run(
        [sys.executable, *args], cwd=cwd, text=True, input=stdin,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8",
    )
    if (result.returncode == 0) != ok:
        raise AssertionError(f"{args}: {result.stdout}\n{result.stderr}")
    return result.stdout if ok else result.stderr


class SourceTests(unittest.TestCase):
    def test_replay_from_each_case_directory(self):
        listed = invoke("-m", "casaubon", "list")
        for code, case in CASES.items():
            with self.subTest(folder=case.name):
                self.assertIn(case.name, listed)
                self.assertEqual(get_case(case.name[3:]), case)
                local = invoke("../../dialogue.py", "dialogue.txt", cwd=case.folder)
                root = invoke("-m", "casaubon", "run", code)
                self.assertEqual(local.splitlines()[1:], ["dialogue.txt"] + root.splitlines()[2:-1])
                self.assertRegex(root, r"\d+ judgments in 1 case\.\n$")

    def test_proof_trace_and_missing_premise(self):
        c = invoke("-m", "casaubon", "source", "431", "theotokos(mary)")
        for part in ("SUPPORTED", "←  title", "←  birth", "Cyril II, union and birth",
                     "sources/04-ephesus/case.json", DOCS["431"].url):
            self.assertIn(part, c)
        n = invoke("-m", "casaubon", "source", "Nestorius", "theotokos(mary)")
        self.assertIn("OPEN", n)
        self.assertIn("needs born(word,mary,human)", n)
        shared = invoke("dialogue.py", "--common", "431", "Nestorius").splitlines()
        self.assertEqual(set(shared), {"god(word)", "!suffered(word,divine)",
                                       "!born(word,mary,divine)"})

    def test_passages_and_inferences_are_distinct(self):
        output = invoke("-m", "casaubon", "source", "431")
        grants, inferred = output.split("Additional consequences of the rules")
        self.assertNotIn("theotokos(mary)", grants)
        self.assertIn("theotokos(mary)", inferred)
        for claim, passage in DOCS["431"].claims.items():
            self.assertIn(claim, grants)
            self.assertIn(passage, grants)

    def test_gregory(self):
        session = Session()
        session.turn("Reader + requires(intellect)")
        session.turn("Reader + healed(intellect)")
        self.assertIn("OPEN", session.turn("Reader ? mind(word)")[0])
        session.turn("push")
        session.turn("Reader - mind(word)")
        self.assertIn("BOTH", session.turn("Reader ? healed(intellect)")[0])
        self.assertIn("OPEN", session.turn("Reader ? created(word)")[0])
        session.turn("pop")
        self.assertIn("SUPPORTED", session.turn("Reader ? healed(intellect)")[0])
        author = close(("Gregory101",))
        self.assertEqual(status(author, "mind(word)"), "supported")
        self.assertEqual(status(author, "healed(intellect)"), "open")

    def test_stdin_and_scope_errors(self):
        text = "use 681\nA read will natural\nA ? one will\n"
        self.assertIn("OPPOSED", invoke("dialogue.py", stdin=text))
        self.assertIn("unclosed suppositions", invoke("dialogue.py", stdin="push\n", ok=False))
        for args in [("run", "absent"), ("source", "missing"), ("source", "431", "mind(icon)")]:
            err = invoke("-m", "casaubon", *args, ok=False)
            self.assertTrue(err.strip())
            self.assertNotIn("Traceback", err)

    def test_emit_will_not_overwrite(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "Trial.agda"
            command = ("-m", "casaubon", "run", "07", "--quiet", "--emit", str(path))
            invoke(*command)
            content = path.read_text(encoding="utf-8")
            self.assertIn("module Trial where", content)
            self.assertIn("07-wills/dialogue.txt", content)
            invoke(*command, ok=False)
            self.assertEqual(path.read_text(encoding="utf-8"), content)

    def test_invalid_case_data(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "01-trial"
            folder.mkdir()
            path = folder / "case.json"
            (folder / "dialogue.txt").touch()
            path.write_text('{"question":"First?", "question":"Second?", "documents":{}}')
            self.assertRaisesRegex(ValueError, "duplicate JSON key", discover, root)
            data = json.loads((CASES["02"].folder / "case.json").read_text(encoding="utf-8"))
            path.write_text(json.dumps(data))
            second = root / "02-other"
            second.mkdir()
            (second / "dialogue.txt").touch()
            (second / "case.json").write_text(json.dumps(data))
            self.assertRaisesRegex(ValueError, "duplicate document", discover, root)
            data["documents"]["362"]["url"] = "relative-link"
            path.write_text(json.dumps(data))
            self.assertRaisesRegex(ValueError, "HTTPS", discover, root)

    def test_documentation(self):
        index = (SOURCES / "README.md").read_text(encoding="utf-8")
        for case in CASES.values():
            self.assertIn(f"({case.name}/README.md)", index)
            readme = (case.folder / "README.md").read_text(encoding="utf-8")
            self.assertIn("python3 ../../dialogue.py dialogue.txt", readme)
        for name in ["README.md", "docs/**/README.md", "agda/README.md", "sources/**/README.md"]:
            for page in ROOT.glob(name):
                for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                    if link.startswith(("https://", "http://", "#")):
                        continue
                    path = (page.parent / link.split("#")[0]).resolve()
                    with self.subTest(page=page.name, link=link):
                        self.assertIn(ROOT, path.parents)
                        self.assertTrue(path.is_file(), f"{path} linked from {page}")


if __name__ == "__main__":
    unittest.main()
