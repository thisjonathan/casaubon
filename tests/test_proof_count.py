import unittest
from unittest.mock import patch

from casaubon import provenance
from casaubon.corpus import Rule
from casaubon.rulecheck import validate_rules


class CappedProofTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(provenance, "capped_proof_counts"))
        self.count = provenance.capped_proof_counts

    def check_counts(self, query, docs, local=None):
        report = provenance.explore(query, docs, local)
        totals = {}
        for sign, side in report["signs"].items():
            self.assertFalse(side["truncated"])
            totals[sign] = len(side["proofs"])
        self.assertEqual(provenance.proof_counts(report), totals)
        with patch.object(provenance, "_trees", side_effect=AssertionError("expanded")):
            for cap in range(1, max(totals.values()) + 2):
                expected = {p: dict(count=min(n, cap), truncated=n > cap)
                            for p, n in totals.items()}
                self.assertEqual(self.count(query, docs, local, cap=cap), expected)
        return totals

    def test_exhaustive_small_examples(self):
        title = "theotokos(mary)"
        self.assertEqual(self.check_counts(title, ("431", "1994")),
                         {title: 5, "!" + title: 0})
        prior = "priorabsence(word)"
        self.assertEqual(self.check_counts("!" + prior, ("325", "Arius", "325"),
                                           {prior: "hypothetical"}),
                         {"!" + prior: 1, prior: 2})
        self.assertEqual(self.check_counts("fusion", ()), {"fusion": 0, "!fusion": 0})

    def test_shared_grant_choices_are_independent(self):
        trial = Rule(("!count(naturalwills,one)", "!count(naturalwills,three)"),
                     "fusion", "Hypothetical diamond")
        with patch.dict(provenance.RULES, trial=trial):
            validate_rules(provenance.RULES)
            # Both branches use the same two witnesses for two natural wills.
            self.assertEqual(self.check_counts("fusion", ("681", "2014")),
                             {"fusion": 4, "!fusion": 1})

    def test_cap_requires_positive_integer(self):
        for cap in (0, -1, True, 1.5, None):
            with self.subTest(cap=cap), self.assertRaises(ValueError):
                self.count("fusion", cap=cap)
