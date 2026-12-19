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
