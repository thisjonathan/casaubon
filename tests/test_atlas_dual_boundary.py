"""Column identity in the full dual and the maximal supplier nerve."""
import unittest

from casaubon import agreement, theory, visualize
from casaubon.corpus import DOCS

K = "crucified(word,human)"
P = "suffered(word,human)"
LEO = set(DOCS["Leo28"].claims)
CYRIL = set(DOCS["Cyril12"].claims)


class DowkerBoundary(unittest.TestCase):
    def test_repeated_requirement_is_one_column(self):
        grants = {"Leo28": LEO}
        single = agreement.dowker(grants, {P: [{K}]}, [P])
        repeated = agreement.dowker(grants, {P: iter([{K}, {K}])}, [P])
        self.assertEqual(single["columns"], [
            dict(claim=P, leaves=[K], witnesses=("Leo28",)),
        ])
        self.assertEqual(single["dual"], ((0,),))
        self.assertEqual(repeated, single)

    def test_same_support_for_two_conclusions(self):
        result = agreement.dowker({"Leo28": LEO}, {P: [{K}], K: [{K}]}, [P, K])
        self.assertEqual(result["columns"], [
            dict(claim=P, leaves=[K], witnesses=("Leo28",)),
            dict(claim=K, leaves=[K], witnesses=("Leo28",)),
        ])
        self.assertEqual(result["dual"], ((0, 1),))
        self.assertEqual(result["cover"], [0])
        self.assertEqual(result["nerve"], ((0,),))
        repeated = agreement.dowker({"Leo28": LEO}, {P: [{K}, {K}], K: [{K}]}, [P, K, P])
        self.assertEqual(repeated, result)

    def test_repeated_requirements_preserve_triple_collapse(self):
        grants = {key: set(doc.claims) for key, doc in DOCS.items()}
        questions = (P, visualize.TITLE, visualize.MIND)
        basis = theory.supports(frozenset().union(*grants.values())).requirements
        original = agreement.dowker(grants, basis, questions)
        self.assertEqual(original["cover"], [5, 1, 0, 3, 6])
        self.assertEqual(len(original["steps"]), 4)

        # Repeat each support out of order, mixing mutable and frozen sets.
        repeated = {}
        for claim in questions:
            supports = agreement.ordered(basis[claim])
            repeated[claim] = iter([set(s) for s in reversed(supports)] + supports)
        self.assertEqual(agreement.dowker(grants, repeated, questions), original)

    def test_equal_and_strictly_contained_supplier_sets(self):
        requirements = {P: [{P}, {K}]}
        for grants, suppliers in [
            ({"Cyril12": CYRIL}, ("Cyril12",)),
            ({"Cyril12": CYRIL, "Leo28": LEO}, ("Cyril12", "Leo28")),
        ]:
            with self.subTest(suppliers=suppliers):
                result = agreement.dowker(grants, requirements, [P])
                self.assertEqual(result["columns"], [
                    dict(claim=P, leaves=[K], witnesses=suppliers),
                    dict(claim=P, leaves=[P], witnesses=("Cyril12",)),
                ])
                self.assertEqual(result["dual"], ((0, 1),))
                self.assertEqual(result["cover"], [0])
                self.assertEqual(result["nerve"], ((0,),))
