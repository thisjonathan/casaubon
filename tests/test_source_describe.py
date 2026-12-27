"""Exercise discovery through the public process boundary."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InventoryTests(unittest.TestCase):
    def invoke(self, *args, encoding="utf-8"):
        return subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", *args], cwd=ROOT,
            capture_output=True, env={**os.environ, "PYTHONIOENCODING": encoding},
        )

    def inventory(self):
        result = self.invoke("describe", "--json", encoding="ascii")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        self.assertEqual(result.stdout.count(b"\n"), 1)
        data = json.loads(result.stdout.decode("utf-8"))
        self.assertEqual((data["version"], data["command"]), (1, "describe"))
        entries = {row["name"]: row for row in data["commands"]}
        self.assertEqual(len(entries), len(data["commands"]))
        return entries

    def test_entry_points_and_capabilities(self):
        entries = self.inventory()
        self.assertEqual(list(entries.items()), list(self.inventory().items()))
        listing = self.invoke("describe")
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertEqual(listing.stdout.decode().splitlines(),
                         [f"{name:<26} {row['summary']}" for name, row in entries.items()])
        modules = {f"casaubon.{p.stem}": p.read_text(encoding="utf-8")
                   for p in (ROOT / "casaubon").glob("*.py") if p.stem != "__main__"}
        expected = {name for name, code in modules.items() if 'if __name__ == "__main__"' in code}
        expected.update(("list", "catalog", "run", "source", "explore", "generate", "check", "visualize",
                         "describe", "dialogue.py", "scripts/import_john.py", "scripts/package.py"))
        self.assertEqual(set(entries), expected)
        for name, row in entries.items():
            with self.subTest(name=name):
                self.assertTrue((ROOT / row["guide"]).is_file())
                self.assertTrue(row["summary"])
                argv = row["argv"]
                self.assertEqual(argv[:2], ["python3", "-B"])
                if name in modules:
                    self.assertEqual(argv[2:4], ["-m", name])
                    self.assertEqual("--json" in argv, '"--json"' in modules[name])
                elif name.endswith(".py"):
                    self.assertEqual(argv[2], name)
                else:
                    self.assertEqual(argv[2:5], ["-m", "casaubon", name])
                self.assertEqual("json" in row["formats"],
                                 "--json" in argv or name == "casaubon.staging")
        self.assertEqual(entries["casaubon.staging"]["exit"], 1)
        self.assertEqual(entries["casaubon.atlas"]["writes"], "replace")
        self.assertEqual(entries["casaubon.reader"]["writes"], "create")
        self.assertEqual(entries["generate"]["writes"], "replace")
        self.assertEqual(entries["check"]["writes"], "none")

    def test_from_catalog_to_source(self):
        entries = self.inventory()
        self.assertEqual(entries["catalog"]["argv"][5:], ["crucifixus", "--json"])
        self.assertEqual(entries["source"]["argv"][5:], ["Leo28", "suffered(word,human)", "--json"])
        passage, = json.loads(self.invoke("catalog", "crucifixus", "--json").stdout)
        self.assertEqual((passage["id"], passage["grants"]), ("leo-cross", ["crucified(word,human)"]))
        result = self.invoke("source", passage["document"], "suffered(word,human)", "--json")
        report = json.loads(result.stdout)
        self.assertEqual(report["verdict"], "supported")
        self.assertEqual(report["proofs"][0]["premises"][0]["claim"], passage["grants"][0])

    def test_catalog_json_modes_and_mapped_question(self):
        guide = (ROOT / "docs/cli/README.md").read_text(encoding="utf-8")
        prose = " ".join(guide.split())
        self.assertIn("`catalog crucifixus --json` returns an excerpt array", prose)
        self.assertIn("`catalog --phrase crucifixus --json` returns an object with "
                      "`hits` and `truncated`", prose)
        self.assertIn("(../catalog/README.md#ask-a-signed-question-about-each-hit)", guide)
        claim = "suffered(word,human)"
        self.assertIn("python3 -B -m casaubon catalog --phrase crucifixus "
                      f"--with-mapping --question '{claim}' --json", guide.splitlines())

        def catalog(*args):
            result = self.invoke("catalog", *args, "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

        excerpts = catalog("crucifixus")
        self.assertIsInstance(excerpts, list)
        passage, = excerpts
        self.assertEqual(passage["id"], "leo-cross")
        phrase = catalog("--phrase", "crucifixus")
        self.assertIsInstance(phrase, dict)
        self.assertEqual(set(phrase), {"hits", "truncated"})
        self.assertIs(phrase["truncated"], False)
        hit, = phrase["hits"]
        self.assertEqual((hit["id"], hit["start"], hit["end"]), (passage["id"], 21, 31))
        self.assertEqual(passage["excerpt"][hit["start"]:hit["end"]], "crucifixus")

        mapped = catalog("--phrase", "crucifixus", "--with-mapping", "--question", claim)
        annotated, = mapped["hits"]
        self.assertEqual(annotated["id"], hit["id"])
        self.assertEqual(annotated["mapping"]["document"], "Leo28")
        answer = annotated["question"]
        self.assertEqual((answer["claim"], answer["key"]), (claim, "Leo28"))
        self.assertEqual((answer["direct"], answer["document"]), ("OPEN", "SUPPORTED"))
        ground = answer["grounds"][claim]
        self.assertTrue(ground["origin"].startswith("cross · "))
        self.assertEqual(ground["premises"], ["crucified(word,human)"])

    def test_no_dispatch(self):
        self.inventory()
        result = self.invoke("describe", "--json", "generate")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"unrecognized arguments", result.stderr)

    def test_describe_recovery_after_argument_errors(self):
        def describe_json():
            result = self.invoke("describe", "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, b"")
            return json.loads(result.stdout)

        baseline = describe_json()
        result = self.invoke("describe", "--json", "--bogus", "extra")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"--bogus", result.stderr)
        self.assertIn(b"extra", result.stderr)

        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "inventory.json"
            sentinel = b"existing inventory\n"
            destination.write_bytes(sentinel)
            result = self.invoke("describe", "--json=1", "--output", str(destination))
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, b"")
            self.assertIn(b"argument --json", result.stderr)
            self.assertEqual(destination.read_bytes(), sentinel)
            self.assertEqual(describe_json(), baseline)
