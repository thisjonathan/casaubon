"""Compare the support criterion with direct comparison of equal closures."""

from itertools import combinations
import unittest

from casaubon import dialogue, theory
from casaubon.corpus import DOCS, Rule


def subsets(items):
    return [frozenset(xs) for n in range(len(items) + 1)
            for xs in combinations(items, n)]


class RetainedGrounds(unittest.TestCase):
    def test_cyril_and_gregory(self):
        self.assertTrue(hasattr(theory.Basis, "intersection_failures"))
        k, p = "crucified(word,human)", "suffered(word,human)"
        i, s = "sameperson(child,word)", "suffered(child,human)"
        xii = set(DOCS["Cyril12"].claims)
        gregory = set(DOCS["Gregory101"].claims)
        self.assertEqual(xii, {k, p})
        self.assertTrue({i, s} <= DOCS["431"].claims.keys())
        self.assertEqual(set(theory.intersection_failures(xii)), {"passion"})
        narrow = theory.supports(xii | {i})
        self.assertEqual(narrow.intersection_failures(xii), {})
        self.assertEqual(narrow.intersection_failures(gregory),
                         {p: {frozenset({k})}})
        self.assertEqual(narrow.intersection_failures(gregory - {p}), {})
        wide = theory.supports(xii | {i, s})
        self.assertEqual(wide.intersection_failures(xii), {p: {frozenset({i, s})}})
        self.assertEqual(wide.intersection_failures(gregory),
                         {p: {frozenset({i, s}), frozenset({k})}})

        def close(grants):
            return dialogue.close(local=dict.fromkeys(grants, "trial"))

        # Independently compare every distinct equal-closure pair in each stock.
        for basis, expected in ((narrow, (2, 0, 2, 0)), (wide, (5, 1, 5, 0))):
            states = subsets(basis.vocabulary)
            closed = {a: close(a).keys() for a in states}
            pairs = [(a, b) for a, b in combinations(states, 2) if closed[a] == closed[b]]
            losses = [sum(closed[a & x] != closed[b & x] for a, b in pairs)
                      for x in (xii, gregory, gregory - {p})]
            self.assertEqual((len(pairs), *losses), expected)

        for witness, a in ((xii, {i, s}), (gregory, {k})):
            b = a | {p}
            self.assertEqual(close(a).keys(), close(b).keys())
            self.assertEqual(dialogue.status(close(a & witness), p), "open")
            self.assertEqual(dialogue.status(close(b & witness), p), "supported")

    def test_hidden_intermediate_and_ineligible_head(self):
        self.assertTrue(hasattr(theory.Basis, "intersection_failures"))
        rules = {"start": Rule(("a",), "b", ""),
                 "end": Rule(("b", "c"), "!d", "")}
        # b remains derivable even when it cannot be entered directly.
        basis = theory.supports({"a", "c", "!d"}, rules)
        self.assertEqual(basis.intersection_failures({"!d", "b", "c"}),
                         {"!d": {frozenset({"a", "c"})}})
        self.assertEqual(basis.intersection_failures({"a", "c", "!d"}), {})
        self.assertEqual(theory.supports({"a", "c"}, rules).intersection_failures({"!d"}), {})

    def test_every_two_sign_program_vocabulary_and_witness(self):
        self.assertTrue(hasattr(theory.Basis, "intersection_failures"))
        inputs = subsets(("p", "!p"))
        rules = [Rule(tuple(body), head, "") for body in inputs for head in ("p", "!p")]
        for names in subsets(range(len(rules))):
            program = {i: rules[i] for i in names}
            closed = {a: theory.closure(a, program) for a in inputs}
            for vocabulary in inputs:
                basis = theory.supports(vocabulary, program)
                pairs = [(a, b) for a, b in combinations(subsets(vocabulary), 2)
                         if closed[a] == closed[b]]
                for x in inputs:
                    failures = basis.intersection_failures(x)
                    self.assertEqual(not failures,
                                     all(closed[a & x] == closed[b & x] for a, b in pairs))
                    for q, family in failures.items():
                        for m in family:
                            self.assertLessEqual(m | {q}, vocabulary)
                            self.assertEqual(closed[m], closed[m | {q}])
                            self.assertNotIn(q, closed[m & x])
                            self.assertIn(q, closed[(m | {q}) & x])
