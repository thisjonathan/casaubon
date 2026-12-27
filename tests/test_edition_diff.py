"""Review catalog snapshots without changing either file."""

import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata
import unittest

from casaubon.registry import ROOT, SOURCES


class EditionDiffTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.edition_diff"),
                             "missing catalog snapshot comparison")
        from casaubon import edition_diff
        self.assertTrue(callable(getattr(edition_diff, "compare", None)))
        self.compare = edition_diff.compare
        rows = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))
        self.rows = {row["id"]: row for row in rows}
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.left, self.right = (Path(folder.name) / name for name in ("left", "right"))

    def write(self, left, right):
        for path, rows in ((self.left, left), (self.right, right)):
            path.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")

    def cli(self, *flags):
        return subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.edition_diff", self.left, self.right, *flags],
            cwd=ROOT, capture_output=True, env=dict(os.environ, PYTHONIOENCODING="ascii"),
            encoding="utf-8",
        )

    def test_exact_spans_and_reversal_on_one_id(self):
        old = self.rows["nicaea-before"]
        other = self.rows["arius-before"]
        new = dict(old, excerpt=old["excerpt"].replace("ὶ", "ι") + ".",
                   document=other["document"], grants=other["grants"])
        self.write([old, other], [self.rows["nicaea-son"], new])
        originals = self.left.read_bytes(), self.right.read_bytes()
        result = self.compare(self.left, self.right)
        self.assertEqual(result["removed"], {other["id"]: other})
        self.assertEqual(result["added"], {"nicaea-son": self.rows["nicaea-son"]})
        change = result["changed"]["nicaea-before"]
        self.assertEqual(set(change), {"transcription", "mapping"})
        self.assertEqual(change["transcription"]["excerpt"]["spans"], [
            {"before": [2, 3, "ὶ"], "after": [2, 3, "ι"]},
            {"before": [22, 22, ""], "after": [22, 23, "."]},
        ])
        mapping = change["mapping"]
        self.assertEqual(mapping["document"]["before"], "325")
        self.assertEqual(mapping["document"]["after"], "Arius")
        self.assertEqual(mapping["grants"]["reversals"], [
            {"before": "!priorabsence(word)", "after": "priorabsence(word)"}
        ])
        reverse = self.compare(self.right, self.left)["changed"][old["id"]]
        self.assertEqual(reverse["mapping"]["grants"]["reversals"][0]["after"],
                         "!priorabsence(word)")
        self.assertEqual(reverse["transcription"]["excerpt"]["spans"][-1]["after"],
                         [22, 22, ""])
        for flags in ([], ["--json"]):
            run = self.cli(*flags)
            self.assertEqual(run.returncode, 0, run.stderr)
            if flags:
                self.assertEqual(json.loads(run.stdout), result)
            else:
                for fragment in ("[2:3]", "ὶ", "Sign reversal", "!priorabsence(word)",
                                 "Added nicaea-son", "Removed arius-before"):
                    self.assertIn(fragment, run.stdout)
        self.assertEqual((self.left.read_bytes(), self.right.read_bytes()), originals)

    def test_field_only_edits_and_order_independence(self):
        a, b, c, d = (self.rows[key] for key in
                      ("nicaea-son", "nicaea-latin", "arius-before", "arius-ages"))
        self.write([a, b, c, d], [dict(d, document=None, grants=[]),
                                  dict(c, reading=c["reading"] + "?"),
                                  dict(b, locator=b["locator"] + "?"),
                                  dict(a, gloss=a["gloss"] + "?")])
        changes = self.compare(self.left, self.right)["changed"]
        self.assertEqual(list(changes), sorted(changes))
        for row, group, field in ((a, "gloss", "gloss"), (b, "provenance", "locator"),
                                  (c, "mapping", "reading")):
            change = changes[row["id"]]
            self.assertEqual(list(change), [group])
            self.assertEqual(list(change[group]), [field])
            self.assertEqual(change[group][field]["after"], row[field] + "?")
        mapping = changes[d["id"]]["mapping"]
        self.assertIsNone(mapping["document"]["after"])
        self.assertEqual(mapping["grants"]["removed"], d["grants"])
        self.assertEqual(mapping["grants"]["reversals"], [])
        self.write([a, b], [b, dict(a, grants=a["grants"][::-1])])
        self.assertEqual(self.compare(self.left, self.right),
                         {"added": {}, "removed": {}, "changed": {}})

    def test_code_point_offsets_and_alignment_limit(self):
        row = self.rows["nicaea-son"]
        prefix = "𐀀" + "α" * 1000
        self.write([dict(row, gloss=prefix + "e\u0301")], [dict(row, gloss=prefix + "é")])
        change = self.compare(self.left, self.right)["changed"][row["id"]]
        self.assertEqual(change["gloss"]["gloss"]["spans"], [
            {"before": [1001, 1003, "e\u0301"], "after": [1001, 1002, "é"]}
        ])
        self.write([dict(row, excerpt="α" * 1000)], [dict(row, excerpt="β" * 1001)])
        with self.assertRaisesRegex(ValueError, "nicaea-son.excerpt exceeds 1000000"):
            self.compare(self.left, self.right)

    def test_invalid_snapshots_fail_before_reporting(self):
        row = self.rows["nicaea-before"]
        self.write([row], [row])
        for data in ("[]", '[{"id":"a","id":"b"}]', json.dumps([row, row]),
                     json.dumps([dict(row, excerpt=unicodedata.normalize("NFD", row["excerpt"]))]),
                     json.dumps([dict(row, grants=["priorabsence(word)"])])):
            self.right.write_text(data, encoding="utf-8")
            for paths in ((self.left, self.right), (self.right, self.left)):
                with self.assertRaises(ValueError):
                    self.compare(*paths)
            self.assertEqual(self.right.read_text(encoding="utf-8"), data)
        run = self.cli("--json")
        self.assertEqual(run.returncode, 2)
        self.assertEqual(run.stdout, "")
        self.assertIn("not a direct grant", run.stderr)
        self.assertNotIn("Traceback", run.stderr)

    def test_surplus_argument_cannot_add_a_report_heading(self):
        self.write([self.rows["nicaea-before"]], [self.rows["arius-before"]])
        originals = self.left.read_bytes(), self.right.read_bytes()
        for flags in ([], ["--json"]):
            with self.subTest(flags=flags):
                run = self.cli(*flags, "extra.json\nChanged nicaea-before")
                self.assertEqual(run.returncode, 2)
                self.assertEqual(run.stdout, "")
                self.assertNotIn("Changed nicaea-before", run.stderr.splitlines())
                self.assertIn(r"extra.json\nChanged nicaea-before", run.stderr)
                self.assertEqual((self.left.read_bytes(), self.right.read_bytes()), originals)

    def test_single_control_and_ordinary_surplus_arguments(self):
        self.right = self.left
        self.left.write_text(json.dumps([self.rows["nicaea-before"]]), encoding="utf-8")
        for flags in ([], ["--json"]):
            for argument, expected in (("\n", r"\n"), ("\t", r"\t"), ("\x1b", r"\x1b"),
                                       ("extra.json", "extra.json"), ("λόγος.json", "λόγος.json")):
                with self.subTest(flags=flags, argument=argument):
                    run = self.cli(*flags, argument)
                    self.assertEqual(run.returncode, 2)
                    self.assertEqual(run.stdout, "")
                    diagnostic = run.stderr.partition("unrecognized arguments: ")[2]
                    self.assertEqual(diagnostic, expected + "\n")
            with self.subTest(flags=flags, recovery=True):
                run = self.cli(*flags)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual(run.stderr, "")
                if flags:
                    self.assertEqual(json.loads(run.stdout),
                                     {"added": {}, "removed": {}, "changed": {}})
                else:
                    self.assertEqual(run.stdout, "No catalog changes.\n")

    def test_filename_escaping_and_repair_in_validation_order(self):
        row = self.rows["nicaea-before"]
        self.right = self.right.with_name("λόγος\tright\n\x1b.json")
        for flags in ([], ["--json"]):
            with self.subTest(flags=flags):
                self.write([row, row], [dict(row, grants=["priorabsence(word)"])])
                for path, name, reason in (
                    (self.left, "left", "duplicate passage nicaea-before"),
                    (self.right, r"right\n\x1b.json", "not a direct grant of 325"),
                ):
                    originals = self.left.read_bytes(), self.right.read_bytes()
                    run = self.cli(*flags)
                    self.assertEqual(run.returncode, 2)
                    self.assertEqual(run.stdout, "")
                    self.assertIn(name, run.stderr)
                    if path == self.right:
                        self.assertIn(r"λόγος\tright\n\x1b.json", run.stderr)
                    self.assertIn(reason, run.stderr)
                    if path == self.left:
                        self.assertNotIn("not a direct grant", run.stderr)
                    self.assertNotIn("right\n", run.stderr)
                    self.assertNotIn("\x1b", run.stderr)
                    self.assertEqual((self.left.read_bytes(), self.right.read_bytes()), originals)
                    path.write_text(json.dumps([row]), encoding="utf-8")
                originals = self.left.read_bytes(), self.right.read_bytes()
                run = self.cli(*flags)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertEqual(run.stderr, "")
                if flags:
                    self.assertEqual(json.loads(run.stdout),
                                     {"added": {}, "removed": {}, "changed": {}})
                else:
                    self.assertEqual(run.stdout, "No catalog changes.\n")
                self.assertEqual((self.left.read_bytes(), self.right.read_bytes()), originals)
