"""Check surviving source cycles against the full target boundary matrix."""
from itertools import combinations
import unittest

from casaubon import agreement, dialogue
from tests.test_agreement_topology import GRANTS, M, P, close, dimension, measure, skeleton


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
        questions = (P, M, "count(naturalwills,two)", "!divided")
        least = {}
        for key, grants in five.items():
            full = close(grants)
            least[key] = full - {r.conclusion for r in dialogue.RULES.values()
                                 if full.issuperset(r.premises)}
            self.assertEqual(close(least[key]), full)
        target = selected(five, questions, True)
        for grants, count in ((least, 1), (five, 2)):
            with self.subTest(source=count):
                cycle, = self.check_image(selected(grants, questions), target, (count, 1, 1))
                self.assertIn(("2014", "681"), cycle)

    def test_birth_replacement(self):
        questions = ("born(child,mary,human)", M, P)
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
