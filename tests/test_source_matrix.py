import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import compare
from casaubon.registry import DOCS, ROOT, Document


class SourceMatrixTests(unittest.TestCase):
    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.compare", *args],
                              cwd=ROOT, capture_output=True, encoding="utf-8")

    def test_signed_rows_and_repeated_selectors(self):
        self.assertTrue(hasattr(compare, "matrix"))
        docs = ["Arius", "325", "381", "Arius"]
        p = "priorabsence(word)"
        claims = ["!" + p, p, "!priorabsence( word )"]
        result = compare.matrix(docs, claims)
        negative = {"claim": "!" + p, "statuses": ["opposed", "supported", "open", "opposed"],
                    "pooled": "both"}
        positive = {"claim": p, "statuses": ["supported", "opposed", "open", "supported"],
                    "pooled": "both"}
        self.assertEqual(result, {"documents": docs, "rows": [negative, positive, negative]})
        args = ["--matrix", *docs, "--claim", claims[0], "--claim", p, "--claim", claims[2]]
        report = self.cli(*args)
        self.assertEqual(report.returncode, 0, report.stderr)
        self.assertEqual([line.split() for line in report.stdout.splitlines()], [
            ["Claim", *docs, "POOLED"],
            ["!" + p, "OPPOSED", "SUPPORTED", "OPEN", "OPPOSED", "BOTH"],
            [p, "SUPPORTED", "OPPOSED", "OPEN", "SUPPORTED", "BOTH"],
            ["!" + p, "OPPOSED", "SUPPORTED", "OPEN", "OPPOSED", "BOTH"],
        ])
        payload = self.cli("--json", *args)
        self.assertEqual(payload.returncode, 0, payload.stderr)
        self.assertEqual(json.loads(payload.stdout), result)

    def test_shared_support_and_distributed_premises(self):
        self.assertTrue(hasattr(compare, "matrix"))
        shared = compare.matrix(["Quicumque", "Augustine5"], ["proceeds(spirit,word)"])
        self.assertEqual(shared["rows"][0]["statuses"], ["supported", "supported"])
        # Hypothetical grants from the case 10 supposition, split across three columns.
        grants = ["born(child,mary,human)", "god(word)", "sameperson(child,word)"]
        trials = {key: Document("Trial", "", {p: "supposition"}, "10-premises")
                  for key, p in zip(("A", "B", "C"), grants)}
        with patch.dict(DOCS, trials):
            result = compare.matrix(["A", "B", "C"], ["theotokos(mary)"])
            self.assertEqual(result["rows"], [{"claim": "theotokos(mary)",
                                                "statuses": ["open"] * 3, "pooled": "supported"}])
            self.assertEqual(compare.matrix(["A", "B"], ["theotokos(mary)"])["rows"][0]["pooled"],
                             "open")

    def test_invalid_selection_has_no_partial_output(self):
        self.assertTrue(hasattr(compare, "matrix"))
        for docs, claims in [([], ["union"]), (["325"], []), (["missing"], ["union"]),
                             (["325"], ["union", "god(icon)"]), (["325"], ["one will"])]:
            with self.subTest(docs=docs, claims=claims), self.assertRaises(ValueError):
                compare.matrix(docs, claims)
        for args in [("--matrix", "325"), ("325", "Arius", "--claim", "union"),
                     ("--matrix", "325", "--claim", "union", "--claim", "god(icon)")]:
            report = self.cli(*args)
            self.assertEqual(report.returncode, 2)
            self.assertEqual(report.stdout, "")
            self.assertNotIn("Traceback", report.stderr)
