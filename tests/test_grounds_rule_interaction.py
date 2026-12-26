"""Compare cuts from permission grounds with direct rule restriction."""
from itertools import combinations
import unittest

from casaubon import sensitivity
from casaubon.corpus import DOCS, RULES
from casaubon.standpoints import Reader, compare
from casaubon.theory import closure


EVENT = "suffered(word,human)"
PAIR = frozenset({"cross", "passion"})
LETTER = frozenset(DOCS["431"].claims)
FULL = LETTER | DOCS["Cyril12"].claims.keys()
SHORT = FULL - {EVENT}


class RuleInteraction(unittest.TestCase):
    def test_equal_closures_different_cuts(self):
        self.assertTrue(hasattr(sensitivity, "minimal_rule_cuts"))
        cuts = sensitivity.minimal_rule_cuts
        self.assertEqual(SHORT, LETTER | DOCS["Leo28"].claims.keys())
        self.assertEqual(closure(SHORT), closure(FULL))
        for grants, witness, expected, shared in (
                (SHORT, "Leo28", {PAIR}, "open"), (FULL, "Cyril12", set(), "supported")):
            left = Reader(grants, RULES.keys() - {"cross"})
            right = Reader(grants, RULES.keys() - {"passion"})
            self.assertEqual(compare(left, right, EVENT), dict(
                editor="supported", left="supported", right="supported", shared=shared))
            self.assertEqual(cuts(grants=grants, rules=RULES, claim=EVENT), expected)
            report = sensitivity.analyze_pairs(
                docs=["431", witness], rules=PAIR, max_checks=1)
            self.assertFalse(report["truncated"])
            trial, = report["trials"]
            self.assertEqual(trial["joint_only"], [EVENT] if expected else [])

    def test_all_restrictions_of_four_rules(self):
        self.assertTrue(hasattr(sensitivity, "minimal_rule_cuts"))
        labels = sorted(PAIR | {"birth", "title"})
        for grants in (SHORT, FULL, LETTER, set()):
            baseline = closure(grants)
            losses = {}
            for size in range(len(labels) + 1):
                for subset in combinations(labels, size):
                    enabled = {k: r for k, r in RULES.items() if k not in subset}
                    losses[frozenset(subset)] = baseline - closure(grants, enabled)
            for sign in (EVENT, "theotokos(mary)", "!suffered(word,divine)", "!" + EVENT):
                losing = {d for d, lost in losses.items() if sign in lost}
                expected = {d for d in losing if not any(e < d for e in losing)}
                actual = sensitivity.minimal_rule_cuts(grants=grants, rules=labels, claim=sign)
                self.assertEqual(actual, expected if sign in baseline else None)

    def test_fixed_rule_and_signed_loss(self):
        self.assertTrue(hasattr(sensitivity, "minimal_rule_cuts"))
        cuts = sensitivity.minimal_rule_cuts
        self.assertEqual(cuts(grants=SHORT, rules=["cross"], claim=EVENT), frozenset())
        self.assertEqual(cuts(grants=SHORT, rules=RULES, claim="theotokos(mary)"),
                         {frozenset({"birth"}), frozenset({"title"})})
        # A direct birth leaves two proofs but both still use title.
        self.assertEqual(cuts(grants=SHORT | {"born(word,mary,human)"}, rules=RULES,
                              claim="theotokos(mary)"), {frozenset({"title"})})
        self.assertEqual(cuts(grants=DOCS["681"].claims, rules=RULES,
                              claim="!count(naturalwills,one)"),
                         {frozenset({"naturalwillsTwoExcludesOne"})})
        with self.assertRaises(ValueError):
            cuts(grants=[], rules=["unknown"], claim=EVENT)
