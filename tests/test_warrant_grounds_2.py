"""Check surviving source cycles against the full target boundary matrix."""
from itertools import chain, combinations
import unittest

from casaubon import agreement, dialogue, rulecheck, theory
from tests.test_agreement_topology import GRANTS, M, P, T, close, dimension, measure, skeleton


FOUR = (P, M, "count(naturalwills,two)", "!divided")
BIRTH = ("born(child,mary,human)", M, P)
WORD = "born(word,mary,human)"


def selected(grants, questions, full=False):
    layer = skeleton(grants, full)
    return frozenset().union(*(layer[q] for q in questions))


class InclusionBasis(unittest.TestCase):
    def setUp(self):
        self.calculate = getattr(agreement, "inclusion_basis", None)
        self.assertTrue(callable(self.calculate), "agreement.inclusion_basis is required")

    def check_image(self, source, target, expected):
        old = agreement.inclusion(source, target)
        self.assertEqual(set(old), {"rank", "kernel"})
        result = self.calculate(map(reversed, source), map(reversed, target))
        self.assertEqual({key: result[key] for key in old}, old)
        self.assertEqual((measure(source)[0], measure(target)[0], result["rank"]), expected)
        self.assertEqual(len(result["image"]), expected[2])

        # Low-bit binary elimination, independent of the inclusion's edge pivots.
        bits = {e: 1 << i for i, e in enumerate(sorted(f for f in target if len(f) == 2))}
        columns = [sum(bits[e] for e in combinations(t, 2)) for t in target if len(t) == 3]
        for cycle in result["image"]:
            self.assertEqual(cycle, sorted(set(cycle)))
            odd = set()
            for edge in cycle:
                self.assertEqual(len(edge), 2)
                self.assertIn(edge, source)
                odd.symmetric_difference_update(edge)
            self.assertFalse(odd)
            before = dimension(columns)
            columns.append(sum(bits[e] for e in cycle))
            self.assertEqual(dimension(columns), before + 1)
        return result["image"]

    def test_five_witnesses(self):
        five = {k: GRANTS[k] for k in ("2014", "553", "681", "Gregory101", "Cyril12")}
        questions = FOUR
        least = {}
        for key, grants in five.items():
            full = close(grants)
            least[key] = full - {r.conclusion for r in dialogue.RULES.values()
                                 if full.issuperset(r.premises)}
            self.assertEqual(close(least[key]), full)
        target = selected(five, questions, True)
        source, middle = selected(least, questions), selected(five, questions)
        self.assertEqual(agreement.inclusion(source, middle)["rank"], 1)
        for stage, result in zip((source, middle, target), ("absent", "nonzero", "boundary")):
            self.assertEqual(agreement.triangle_class(map(reversed, stage),
                             ("Gregory101", "Cyril12", "553")), result)
        for grants, count in ((least, 1), (five, 2)):
            with self.subTest(source=count):
                cycle, = self.check_image(selected(grants, questions), target, (count, 1, 1))
                self.assertIn(("2014", "681"), cycle)

    def test_birth_replacement(self):
        questions = BIRTH
        source, target = (selected(GRANTS, questions, full) for full in (False, True))
        self.assertEqual(self.check_image(source, target, (1, 1, 0)), [])
        trial = {**GRANTS, "553": GRANTS["553"] | {P}}
        self.assertEqual(close(trial["553"]), close(GRANTS["553"]))
        middle = selected(trial, questions)
        self.assertTrue(source < middle < target)
        self.assertEqual(measure(middle), (0, "boundary"))

    def test_two_independent_images(self):
        # Four paths from a to b. A cone identifies the paths via c and d.
        edges = {(v, w) for v in "ab" for w in "cdef"}
        source = frozenset(edges | {(v,) for v in "abcdef"})
        target = source | {("x",)} | {(v, "x") for v in "abcd"} | {
            (v, w, "x") for v in "ab" for w in "cd"}
        self.check_image(source, target, (3, 2, 2))

    def test_missing_source_face(self):
        with self.assertRaises(ValueError):
            self.calculate(["abc"], ["ab", "bc", "ac"])

    def test_reverse_prerequisite_attachments(self):
        full = {k: close(g) for k, g in GRANTS.items()}
        least = {k: c - {r.conclusion for r in dialogue.RULES.values()
                        if c.issuperset(r.premises)} for k, c in full.items()}
        self.assertEqual({k: close(g) for k, g in least.items()}, full)
        order = rulecheck.validate_rules(dialogue.RULES)
        steps = [(p, k) for p in reversed(order)
                 for k in sorted(full) if p in full[k] - least[k]]
        self.assertEqual((len(full), len(steps)), (22, 66))
        supports = theory.supports(frozenset.union(*full.values())).requirements

        def facets(grants, q):
            return agreement.maximal([k for k, g in grants.items() if support <= g]
                                     for support in supports[q])

        # Entering birth early creates a shared proof of a different sign.
        early = {**least, "431": least["431"] | {WORD}}
        self.assertEqual(close(early["431"]), full["431"])
        self.assertNotIn(("1994", "431"), agreement.edges(facets(least, T)))
        self.assertIn(("1994", "431"), agreement.edges(facets(early, T)))
        self.assertEqual(measure(selected(GRANTS, FOUR)), (2, "nonzero"))
        for questions, changes in (
            (FOUR, []),
            (BIRTH, [(P, "431", 1)]),
            ((WORD, T, M), [(T, "1994", 1), (T, "431", 2), (T, "451", 1), (T, "553", 0)]),
        ):
            grants = least.copy()
            layers = {q: facets(grants, q) for q in questions}
            old = agreement.maximal(chain.from_iterable(layers.values()))
            self.assertEqual(agreement.betti1(old), 1 if questions == FOUR else 0)
            observed = []
            for p, key in steps:
                with self.subTest(questions=questions, sign=p, witness=key):
                    grants[key] |= {p}
                    suppliers = [k for k, g in grants.items() if p in g]
                    for q in questions:
                        predicted = layers[q] + ((suppliers,) if p == q else ())
                        layers[q] = facets(grants, q)
                        self.assertEqual(layers[q], agreement.maximal(predicted))
                    new = agreement.maximal(chain.from_iterable(layers.values()))
                    m, n = agreement.betti1(old), agreement.betti1(new)
                    self.assertEqual(agreement.inclusion(old, new)["rank"], min(m, n))
                    if m != n:
                        observed.append((p, key, n))
                    old = new
            self.assertEqual(grants, full)
            self.assertEqual(observed, changes)
