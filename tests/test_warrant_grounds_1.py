"""Compare the component certificate with the inclusion on document faces."""
import unittest

from casaubon import agreement, theory
from tests.test_agreement_topology import GRANTS, M, P, close


class ComponentMap(unittest.TestCase):
    def setUp(self):
        self.component_map = getattr(agreement, "component_map", None)
        self.assertTrue(callable(self.component_map), "agreement.component_map is required")

    def check_map(self, grants, questions, expected):
        supports = theory.supports(frozenset.union(*grants.values())).requirements
        families = [agreement.maximal(
            [key for key, facts in grants.items() if support <= facts]
            for support in supports[q]) for q in questions]
        result = self.component_map(*map(iter, families))
        self.assertEqual((result["source"], result["target"], result["rank"]), expected)
        source, target, rank = expected
        self.assertEqual((result["kernel"], result["cokernel"]), (source - rank, target - rank))
        grounds = agreement.maximal(f for family in families for f in family)
        verdicts = agreement.maximal([k for k, g in grants.items() if q in close(g)]
                                     for q in questions)
        self.assertEqual((agreement.betti1(grounds), agreement.betti1(verdicts),
                          agreement.inclusion(grounds, verdicts)["rank"]), expected)
        return result

    def test_replacement_and_direct_suffering(self):
        questions = (P, M, "born(child,mary,human)")
        result = self.check_map(GRANTS, questions, (1, 1, 0))
        self.assertEqual(result["components"], [["431"], ["553", "Cyril12", "Gregory101", "Leo28"]])
        self.assertEqual(result["contacts"], [
            dict(vertices=["431"], component=0, side="Z"),
            dict(vertices=["553"], component=1, side="Y"),
            dict(vertices=["Gregory101"], component=1, side="Y")])
        trial = {**GRANTS, "431": GRANTS["431"] | {P}}
        self.assertNotIn(P, GRANTS["431"])
        self.assertEqual(close(trial["431"]), close(GRANTS["431"]))
        changed = self.check_map(trial, questions, (2, 1, 1))
        self.assertEqual([c["component"] for c in changed["contacts"]], [0, 0, 0])

    def test_survival(self):
        self.check_map(GRANTS, ("proceeds(spirit,father)", "sameessence(word,father)",
                                "!created(spirit)"), (1, 1, 1))

    def test_contacts_count_components_not_vertices(self):
        result = self.component_map(["abc"], ["abd"], ["cd"])
        self.assertEqual(result["contacts"], [dict(vertices=["a", "b"], component=0, side="Y"),
                                              dict(vertices=["c"], component=0, side="Z")])
        self.assertEqual(result["source"], 1)

    def test_hypotheses(self):
        for families in ((["ab"], ["bc"], ["ca", "b"]),  # Z is not a simplex
                         (["ab"], ["bc", "a"], ["ca"]),
                         (["ab", "bc", "ca"], ["ad"], ["bd"]),  # H₁(X)
                         (["ab"], ["bc"], ["acb"]),  # triple contact
                         (["ab"], ["bc"], ["ad"]),  # disjoint Y and Z
                         (["a"], ["bc"], ["ac"]),
                         (["a"], ["ac"], ["bc"])):
            with self.subTest(families=families), self.assertRaises(ValueError):
                self.component_map(*families)
