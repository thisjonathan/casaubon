"""Follow the same labelled proofs from common grounds to common verdicts."""
from itertools import combinations
import unittest

from casaubon import agreement, theory
from tests.test_agreement_topology import GRANTS, M, P, image_rank, measure, skeleton


BIRTH = "born(child,mary,human)"
CROSS = "crucified(word,human)"
QUESTIONS = (BIRTH, M, P)
H, E, B = ((q, (q,)) for q in QUESTIONS)
C = (P, (CROSS,))
F = (P, ("sameperson(child,word)", "suffered(child,human)"))
K = (CROSS, (CROSS,))


class LabelledDowker(unittest.TestCase):
    def compare(self, grants, questions):
        self.assertTrue(hasattr(agreement, "dowker_comparison"))
        requirements = theory.supports(frozenset().union(*grants.values())).requirements
        return agreement.dowker_comparison(grants, requirements, questions)

    def test_replacement(self):
        result = self.compare(GRANTS, QUESTIONS)
        grounds, verdicts = result["grounds"], result["verdicts"]
        for layer in grounds, verdicts:
            self.assertEqual(set().union(*layer), {B, C, E, F, H})
        self.assertEqual(grounds, agreement.maximal([(B, C), (B, E), (C, E), (E, H), (F, H)]))
        self.assertEqual(verdicts, agreement.maximal([(B, C, E, F), (B, C, F, H), (E, H)]))
        ranks = (agreement.betti1(grounds), agreement.betti1(verdicts), result["rank"])
        self.assertEqual(ranks, (1, 1, 0))
        triangle = tuple(sorted((B, C, E)))
        self.assertEqual(result["kernel"], [
            dict(cycle=list(combinations(triangle, 2)), filling=[triangle])])
        self.assertEqual(result["image"], [])
        self.assertEqual(agreement.triangle_class(verdicts, (H, E, B)), "nonzero")

        # Close intersections of grants and intersect closures independently
        # of the support index. Project boundaries onto the added edges.
        def documents(verdict):
            faces = skeleton(GRANTS, verdicts=verdict)
            return frozenset().union(*(faces[q] for q in QUESTIONS))

        g, v = documents(False), documents(True)
        self.assertEqual((measure(g)[0], measure(v)[0], image_rank(g, v)), ranks)

    def test_equal_leaves(self):
        result = self.compare(GRANTS, QUESTIONS + (CROSS,))
        for name in "grounds", "verdicts":
            layer = result[name]
            self.assertEqual(set().union(*layer), {B, C, E, F, H, K})
            pairs = agreement.edges(layer)
            self.assertIn(tuple(sorted((C, K))), pairs)
            self.assertNotIn(tuple(sorted((H, K))), pairs)
            self.assertEqual(tuple(sorted((H, C))) in pairs, name == "verdicts")

    def test_identity(self):
        # One route per question, with a nontrivial cycle to preserve.
        result = self.compare({"a": {BIRTH, M}, "b": {M, P}, "c": {P, BIRTH}}, QUESTIONS)
        self.assertEqual(result["grounds"], result["verdicts"])
        self.assertEqual(result["rank"], 1)
        self.assertEqual(result["kernel"], [])
        self.assertEqual(result["image"], [list(combinations(sorted((H, E, B)), 2))])
