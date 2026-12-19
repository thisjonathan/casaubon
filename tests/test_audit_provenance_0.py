from copy import deepcopy
import unittest
from unittest.mock import patch

from casaubon import provenance
from casaubon.corpus import Rule
from casaubon.rulecheck import validate_rules


TWO = "count(naturalwills,two)"


class ProofCountTests(unittest.TestCase):
    def assert_counts(self, report, expected):
        before = deepcopy(report)
        with patch.object(provenance, "_trees", side_effect=AssertionError("expanded trees")):
            self.assertEqual(provenance.proof_counts(report), expected)
        self.assertEqual(report, before)

    def test_distinct_grants_and_repeated_document(self):
        self.assertTrue(hasattr(provenance, "proof_counts"))
        report = provenance.explore(TWO, ("681", "2014"), limit=1)
        self.assertEqual(len(report["signs"][TWO]["proofs"]), 1)
        self.assertTrue(report["signs"][TWO]["truncated"])
        self.assert_counts(report, {TWO: 2, "!" + TWO: 0})
        repeated = provenance.explore(TWO, ("681", "681"), limit=1)
        self.assert_counts(repeated, {TWO: 1, "!" + TWO: 0})

    def test_independent_choices_under_shared_premises(self):
        self.assertTrue(hasattr(provenance, "proof_counts"))
        one = "!count(naturalwills,one)"
        three = "!count(naturalwills,three)"
        trial = {
            "long": Rule((one, three), "fusion", "Hypothetical long rule"),
            "short": Rule((one,), "fusion", "Hypothetical short rule"),
        }
        both = ("681", "2014")
        with patch.dict(provenance.RULES, trial):
            validate_rules(provenance.RULES)
            for docs, local, positive, negative in (
                ((), {}, 0, 0),
                (("681",), {}, 2, 0),
                (both, {}, 6, 1),
                (both, {TWO: "hypothetical"}, 12, 1),
            ):
                with self.subTest(docs=docs, local=local):
                    report = provenance.explore("fusion", docs, local, limit=1)
                    self.assert_counts(report, {"fusion": positive, "!fusion": negative})
