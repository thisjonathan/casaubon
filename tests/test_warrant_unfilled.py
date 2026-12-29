"""Replay edge marks against triangles recovered from shared grants."""
from itertools import combinations
import unittest

from casaubon import agreement
from tests.test_agreement_topology import CYCLE, GRANTS, M, P, T, close, measure, skeleton


RIM = ("Gregory101", "Cyril12", "553")
MARK = ("Cyril12", "Gregory101")
JOHN = "IV.7"
SPOKE = ("Gregory101", JOHN)


class Unfilled(unittest.TestCase):
    def setUp(self):
        self.find = getattr(agreement, "cycle_cocycle", None)
        self.check = getattr(agreement, "verify_cocycle", None)
        self.assertTrue(callable(self.find), "agreement.cycle_cocycle is required")
        self.assertTrue(callable(self.check), "agreement.verify_cocycle is required")

    def test_registered_and_council_readings(self):
        self.assertEqual(len(GRANTS), 22)
        edited = GRANTS | {"553": GRANTS["553"] | {P}}
        self.assertNotIn(P, GRANTS["553"])
        self.assertEqual(close(edited["553"]), close(GRANTS["553"]))
        original, extended = skeleton(GRANTS), skeleton(edited)
        for question, count in ((T, 5), (M, 11)):
            with self.subTest(question=question):
                faces = original[P] | original[question]
                self.assertEqual(measure(faces), (1, "nonzero"))
                triangles = {f for f in faces if len(f) == 3}
                self.assertEqual(len(triangles), count)
                self.assertFalse(any(set(MARK) <= set(t) for t in triangles))
                marks = self.find(faces, RIM)
                self.assertEqual(marks, [MARK])
                self.assertTrue(self.check(faces, RIM, marks))
                filled = extended[P] | extended[question]
                self.assertEqual(filled - faces, {tuple(sorted(RIM))})
                self.assertEqual(measure(filled), (0, "boundary"))
                self.assertFalse(self.check(filled, RIM, marks))
                self.assertIsNone(self.find(filled, RIM))
                self.assertFalse(self.check(faces - {MARK}, RIM, marks))
                self.assertIsNone(self.find(faces - {MARK}, RIM))

    def test_john_covers_the_edge_but_only_the_title_fills(self):
        trial = GRANTS | {JOHN: frozenset({P, "crucified(word,human)", T})}
        s = skeleton(trial)
        mind, title = s[P] | s[M], s[P] | s[T]
        self.assertEqual(measure(mind), (1, "nonzero"))
        self.assertEqual(measure(title), (0, "boundary"))
        self.assertFalse(self.check(mind, RIM, [MARK]))
        marks = self.find(mind, RIM)
        self.assertEqual(marks, [MARK, SPOKE])
        self.assertEqual(CYCLE.intersection(marks), {MARK})
        title_conflicts = {(key, *SPOKE) for key in ("553", "681", "1994")}
        for faces, expected in ((mind, set()), (title, title_conflicts)):
            triangles = {f for f in faces if len(f) == 3}
            self.assertEqual(len(triangles), 15)
            self.assertNotIn(tuple(sorted(RIM)), triangles)
            odd = {t for t in triangles if len(set(combinations(t, 2)) & set(marks)) % 2}
            self.assertEqual(odd, expected)
        self.assertTrue(self.check(mind, RIM, marks))
        self.assertFalse(self.check(title, RIM, marks))
        self.assertIsNone(self.find(title, RIM))
        boundary = set()
        for edge in CYCLE:
            triangle = tuple(sorted((*edge, JOHN)))
            self.assertIn(triangle, title)
            boundary.symmetric_difference_update(combinations(triangle, 2))
        self.assertEqual(boundary, CYCLE)

    def test_without_crucifixion_mark_the_other_spoke(self):
        extra = frozenset({P, T, M})
        s = skeleton(GRANTS | {"extra": extra})
        for q in (T, M):
            faces = s[P] | s[q]
            self.assertEqual(measure(faces), (1, "nonzero"))
            self.assertTrue(self.check(faces, RIM, [MARK, ("Cyril12", "extra")]))
            self.assertFalse(self.check(faces, RIM, [MARK, ("Gregory101", "extra")]))

    def test_replay_checks_edges_and_faces_of_larger_facets(self):
        facets = ["abcd", "ae", "be"]
        self.assertTrue(self.check(map(reversed, facets), iter("eba"), ["ea"]))
        self.assertFalse(self.check(facets, "abe", ["ab"]))  # inside a tetrahedron
        self.assertFalse(self.check(facets, "abe", ["ae", "be"]))
        self.assertFalse(self.check(facets, "abe", ["ae", "ce"]))
        self.assertFalse(self.check(facets, "abe", ["ae", "ea"]))
        self.assertFalse(self.check(facets, "abe", ["ae", "abc"]))
        self.assertFalse(self.check(facets, "ace", ["ae"]))
        with self.assertRaises(ValueError):
            self.find(facets, "aba")
