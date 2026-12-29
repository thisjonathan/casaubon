"""Follow the same document edges from common grounds to common verdicts."""
from itertools import combinations
import unittest

from casaubon import agreement, theory
from tests.test_agreement_topology import GRANTS, M, P, T, image_rank, measure, skeleton


def faces(facets, size):
    return {f for facet in facets for f in combinations(sorted(facet), size)}


class FacetPresentation(unittest.TestCase):
    def setUp(self):
        supports = theory.supports(frozenset.union(*GRANTS.values())).requirements
        self.passion, self.title, self.mind = (
            tuple(map(tuple, agreement.complex_data(GRANTS, supports[q])["facets"]))
            for q in (P, T, M))

    def test_reversed_facets(self):
        loop = ("Gregory101", "Cyril12", "553")
        facets = self.passion + self.title
        self.assertEqual(agreement.triangle_class(facets, loop), "nonzero")
        reversed_facets = tuple(f[::-1] for f in facets)
        self.assertEqual(agreement.triangle_class(reversed_facets, loop), "nonzero")
        self.assertEqual(agreement.triangle_class(map(iter, reversed_facets), loop), "nonzero")

    def test_one_shot_incidence(self):
        expected = agreement.incidence(self.passion, self.title)
        self.assertEqual(expected["intersection"], [["431"], ["553"], ["Gregory101"]])
        self.assertEqual(expected["kernel"], 1)
        self.assertEqual(agreement.incidence(iter(self.passion), iter(self.title)), expected)
        self.assertEqual(agreement.incidence(map(reversed, self.passion),
                                            map(reversed, self.title)), expected)

    def test_title_mind_comparison(self):
        keys = ("553", "Gregory101")
        pair = (T, M)
        expected = agreement.comparison({T: self.title, M: self.mind}, pair, keys)
        self.assertEqual((expected["betti1"], expected["local"]), (0, 0))
        self.assertEqual(expected["facets"], [(keys,), (keys,)])
        self.assertEqual(expected["intersection"], [["451"], ["553", "681", "Gregory101"]])
        reversed_mind = tuple(f[::-1] for f in self.mind)
        for label, families in (
            ("reversed mind", {T: self.title, M: reversed_mind}),
            ("one-shot", {T: map(iter, self.title), M: map(iter, reversed_mind)}),
        ):
            with self.subTest(label=label):
                try:
                    actual = agreement.comparison(families, pair, keys)
                except (ValueError, TypeError) as error:
                    self.fail(f"Equivalent facets rejected: {error}")
                self.assertEqual(actual, expected)

    def test_comparison_detects_internal_cycle(self):
        families = {"rim": ("ab", "bc", "ac"), "point": ("a",)}
        with self.assertRaisesRegex(ValueError, "Component calculation disagrees"):
            agreement.comparison(families, ("rim", "point"), "abc")

    def test_one_shot_comparison_keys(self):
        families = {P: self.passion, T: self.title}
        keys = ("Gregory101", "Cyril12", "553", "Leo28")
        cross = ("553", "Cyril12", "Leo28")
        full = agreement.incidence(self.passion, self.title)
        for witnesses, local, facets in (
            (keys, 1, [(("Cyril12", "Gregory101"), cross), (("553", "Gregory101"),)]),
            (keys[1:], 0, [(cross,), (("553",),)]),
        ):
            with self.subTest(witnesses=witnesses):
                expected = dict(full, betti1=1, local=local, facets=facets)
                self.assertEqual(agreement.comparison(families, (P, T), witnesses), expected)
                self.assertEqual(agreement.comparison(families, (P, T), iter(witnesses)), expected)


class Inclusion(unittest.TestCase):
    def setUp(self):
        self.inclusion = getattr(agreement, "inclusion", None)
        self.assertTrue(callable(self.inclusion), "agreement.inclusion is required")

    def check_map(self, source, target, expected):
        result = self.inclusion(iter(source), iter(target))
        small, large = (frozenset().union(*(faces(fs, n) for n in (1, 2, 3)))
                        for fs in (source, target))
        self.assertEqual((measure(small)[0], measure(large)[0], image_rank(small, large)),
                         expected)
        self.assertEqual(result["rank"], expected[2])
        self.assertEqual(len(result["kernel"]), expected[0] - expected[2])
        # Check fillings by parity and independence by adjoining successive
        # cycles to the old boundaries, without using the map's pivots.
        columns = [set(combinations(t, 2)) for t in faces(source, 3)]
        for witness in result["kernel"]:
            cycle = set(witness["cycle"])
            self.assertLessEqual(cycle, faces(source, 2))
            boundary = set()
            for triangle in witness["filling"]:
                self.assertIn(triangle, large)
                self.assertEqual(len(triangle), 3)
                boundary.symmetric_difference_update(combinations(triangle, 2))
            self.assertEqual(boundary, cycle)
            self.assertEqual(agreement.rank(columns + [cycle]), agreement.rank(columns) + 1)
            columns.append(cycle)
        return result["kernel"]

    def test_historical_replacement(self):
        questions = ("born(child,mary,human)", M, P)
        supports = theory.supports(frozenset.union(*GRANTS.values())).requirements
        grounds = agreement.maximal(
            [d for d, grants in GRANTS.items() if support <= grants]
            for q in questions for support in supports[q])
        verdicts = agreement.maximal(
            [d for d, grants in GRANTS.items() if any(s <= grants for s in supports[q])]
            for q in questions)
        # Independently close intersections and intersect individual closures.
        self.assertEqual(len(GRANTS), 22)
        for facets, full in ((grounds, False), (verdicts, True)):
            layer = skeleton(GRANTS, full)
            self.assertEqual(set().union(*(faces(facets, n) for n in (1, 2, 3))),
                             set().union(*(layer[q] for q in questions)))
        old = ("553", "Cyril12", "Gregory101")
        new = ("431", "451", "553")
        lost, = self.check_map(grounds, verdicts, (1, 1, 0))
        self.assertEqual(set(lost["cycle"]), set(combinations(old, 2)))
        self.assertEqual(lost["filling"], [old])
        for facets, edge in ((grounds, {"Cyril12", "Gregory101"}),
                             (verdicts, {"431", "451"})):
            self.assertFalse(any(edge <= set(t) for t in faces(facets, 3)))
        self.assertEqual(faces([new], 2) - faces(grounds, 2), {("431", "553")})
        self.assertEqual([agreement.triangle_class(k, old) for k in (grounds, verdicts)],
                         ["nonzero", "boundary"])
        self.assertEqual([agreement.triangle_class(k, new) for k in (grounds, verdicts)],
                         ["absent", "nonzero"])

    def test_survival_and_fillings(self):
        rim = ("ab", "bc", "ca")
        cone = tuple(edge + "d" for edge in rim)
        self.assertEqual(agreement.triangle_class(rim[:2], "abc"), "absent")
        self.assertEqual(agreement.triangle_class(rim, "abc"), "nonzero")
        self.assertEqual(agreement.triangle_class(cone, "abc"), "boundary")
        self.check_map(rim, rim + ("ad",), (1, 1, 1))
        lost, = self.check_map(rim, cone, (1, 0, 0))
        self.assertEqual(len(lost["filling"]), 3)
        self.check_map(cone, cone + ("abc",), (0, 0, 0))
        other = ("ef", "fg", "eg")
        self.check_map(rim + other, cone + other, (2, 1, 1))
        self.check_map(rim + other, cone + ("efg",), (2, 0, 0))
        self.check_map((), rim, (0, 1, 0))

    def test_missing_face(self):
        for face in ("a", "ab", "abc", "abcd"):
            boundary = tuple(combinations(face, len(face) - 1))
            with self.subTest(face=face), self.assertRaises(ValueError):
                self.inclusion([face], boundary)
