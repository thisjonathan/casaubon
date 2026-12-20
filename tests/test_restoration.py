"""Study 14. Hypothetical premises have no effect on the registered calculus."""
from itertools import combinations
import unittest

from casaubon.corpus import Rule
from casaubon.theory import closure, supports


RULES = {
    "definition": Rule(("R", "definition"), "N", "Apply the definition to everyone rising."),
    "participation": Rule(("N", "participation"), "P", "Access to the good."),
    "healing": Rule(("N", "healing"), "W", "Each will is restored."),
    "reception": Rule(("P", "W", "reception"), "J", "Enjoyment requires a separate bridge."),
    "pain": Rule(("P", "some-resist", "intrinsic"), "some-suffer", "A present disposition."),
    "exclusion": Rule(("endless-for-some", "incompatible"), "!J", "A disputed incompatibility."),
}
OPTIONS = ("definition", "participation", "healing", "reception")
TRIAL = {"R", "P", "distinct", "intrinsic"}


class UniversalReturn(unittest.TestCase):
    def test_every_choice_of_bridges(self):
        for given in ({"R"}, TRIAL):
            basis = supports(given | set(OPTIONS), RULES)
            needed = set(OPTIONS) - ({"participation"} if "P" in given else set())
            self.assertEqual(basis.report(given, ["J"]), (({frozenset(needed)}, set()),))
            for n in range(len(OPTIONS) + 1):
                for chosen in combinations(OPTIONS, n):
                    known = closure(given.union(chosen), RULES)
                    self.assertEqual("J" in known, needed.issubset(chosen))
                    self.assertTrue(known.isdisjoint({"!J", "deification", "separated"}))

    def test_duration_requires_a_bridge_to_disagreement(self):
        given = TRIAL | {"definition", "healing", "reception", "endless-for-some"}
        self.assertEqual(closure(given, RULES) & {"J", "!J"}, {"J"})
        both = closure(given | {"incompatible"}, RULES)
        self.assertEqual(both & {"J", "!J"}, {"J", "!J"})
        self.assertNotIn("deification", both)
        self.assertNotIn("J", closure(given - {"healing"}, RULES))

    def test_present_resistance_does_not_settle_duration(self):
        known = closure(TRIAL | {"some-resist"}, RULES)
        self.assertIn("some-suffer", known)
        self.assertTrue(known.isdisjoint({"endless-for-some", "!J", "W", "J"}))
        self.assertNotIn("some-suffer", closure(TRIAL, RULES))
