"""Replay withdrawals independently of the search's relevance filter."""
from importlib.util import find_spec
import json
import unittest

from casaubon.dialogue import close, status
from casaubon.registry import DOCS, ROOT
from tests.test_sources import invoke


HUMAN = "suffered(word,human)"
CROSS = "crucified(word,human)"
PRIOR = "!priorabsence(word)"


class RetractionTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.retractions"), "missing withdrawal search")
        from casaubon import retractions
        self.assertTrue(callable(getattr(retractions, "analyze", None)))
        self.analyze = retractions.analyze

    def test_direct_and_independent_routes(self):
        docs = ["Leo28", "431", "Cyril12", "Leo28"]
        result = self.analyze(HUMAN, docs=iter(docs), max_checks=31)
        self.assertEqual(result["baseline"], "supported")
        self.assertEqual(result["documents"], ["431", "Cyril12", "Leo28"])
        self.assertEqual(result["checked"], 31)
        self.assertFalse(result["truncated"])
        common = {("Cyril12", HUMAN), ("Cyril12", CROSS), ("Leo28", CROSS)}
        expected = [common | {("431", p)}
                    for p in ("sameperson(child,word)", "suffered(child,human)")]
        self.assertEqual(len(result["solutions"]), 2)
        for row, removed in zip(result["solutions"], expected):
            self.assertEqual(row["status"], "open")
            self.assertEqual(row["remove"], [
                dict(document=d, claim=p, locator=DOCS[d].claims[p], url=DOCS[d].url)
                for d, p in sorted(removed)])
            # Replay every proper subset, including the loss of either copy alone.
            for mask in range(1 << len(removed)):
                drop = {pair for i, pair in enumerate(sorted(removed)) if mask & (1 << i)}
                survivors = {p: d for d in docs for p in DOCS[d].claims if (d, p) not in drop}
                self.assertEqual(status(close(local=survivors), HUMAN),
                                 "open" if drop == removed else "supported")

    def test_different_minimal_sizes_through_birth_and_title(self):
        report = self.analyze("theotokos(mary)", docs=["431", "Nestorius"], max_checks=15)
        self.assertEqual([[(g["document"], g["claim"]) for g in row["remove"]]
                          for row in report["solutions"]], [
            [("431", "born(child,mary,human)")],
            [("431", "sameperson(child,word)")],
            [("431", "god(word)"), ("Nestorius", "god(word)")],
        ])

    def test_duplicate_and_exact_cutoff(self):
        docs = ["Leo28", "Cyril12"]
        prefix = self.analyze(CROSS, docs=docs, max_checks=2)
        self.assertTrue(prefix["truncated"])
        self.assertEqual(prefix["solutions"], [])
        full = self.analyze(CROSS, docs=docs, max_checks=3)
        self.assertFalse(full["truncated"])
        only, = full["solutions"]
        self.assertEqual([g["document"] for g in only["remove"]], ["Cyril12", "Leo28"])
        self.assertEqual(only["status"], "open")

    def test_both_signed_orientation_and_cli(self):
        args = ("-B", "-m", "casaubon.retractions", PRIOR, "--doc", "Arius", "--doc", "325",
                "--max-checks")
        for limit in range(4):
            report = self.analyze(PRIOR, docs=["325", "Arius"], max_checks=limit)
            self.assertEqual(report["baseline"], "both")
            self.assertEqual(report["checked"], limit)
            self.assertEqual(report["truncated"], limit < 3)
            self.assertEqual([(s["remove"][0]["document"], s["status"])
                              for s in report["solutions"]],
                             [("325", "opposed"), ("Arius", "supported")][:limit])
        self.assertEqual(json.loads(invoke(*args, "3", "--json")), report)
        text = invoke(*args, "1")
        for fragment in ("BOTH", "325", "Closing anathemas §2", PRIOR, "OPPOSED", "TRUNCATED"):
            self.assertIn(fragment, text)
        self.assertIn("error:", invoke(*args, "-1", ok=False))

    def test_open_opposed_and_validation(self):
        empty = self.analyze("fusion", docs=["325"], max_checks=0)
        self.assertEqual((empty["baseline"], empty["checked"], empty["truncated"],
                          empty["solutions"]), ("open", 0, False, []))
        opposed = self.analyze(PRIOR, docs=["Arius"], max_checks=1)
        self.assertEqual(opposed["baseline"], "opposed")
        self.assertEqual(opposed["solutions"][0]["status"], "open")
        for limit in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                self.analyze(PRIOR, docs=[], max_checks=limit)
        for query, docs in [(PRIOR, "325"), (PRIOR, ["325", "seven"]), ("one will", ["681"])]:
            with self.assertRaises(ValueError):
                self.analyze(query, docs=docs, max_checks=0)
        guide = ROOT / "docs/retractions/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn("casaubon.retractions", guide.read_text(encoding="utf-8"))
