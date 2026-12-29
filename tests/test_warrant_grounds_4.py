"""Follow named circuits as the readings of 553, Gregory and Cyril vary."""
from itertools import combinations, product
import unittest

from casaubon import agreement
from tests.test_agreement_topology import GRANTS, M, P, close, skeleton


def face(*vertices):
    return tuple(sorted(vertices))


GREGORY = "Gregory101"
PASSION = face(GREGORY, "Cyril12", "553")
CHALCEDON = (face("431", "451", "553"), face("431", "451", GREGORY))
MIND_HALF = face("431", GREGORY, "553")
CROSS_HALF = face(GREGORY, "Leo28", "553")
RIM = {face("431", GREGORY), face(GREGORY, "Leo28"),
       face("Leo28", "553"), face("553", "431")}


def cone(triangle, apex):
    return {face(a, b, apex) for a, b in combinations(triangle, 2)}


def circuit_class(faces):
    if not RIM <= agreement.edges(faces):
        return "absent"
    return "nonzero" if agreement.inclusion(RIM, faces)["rank"] else "boundary"


class WarrantGrounds(unittest.TestCase):
    def assert_filling(self, faces, triangles, rim):
        self.assertLessEqual(triangles, faces)
        boundary = set()
        for triangle in triangles:
            boundary.symmetric_difference_update(combinations(triangle, 2))
        self.assertEqual(boundary, rim)

    def test_diagonal_cancels_in_traversal_order(self):
        # Traverse the common diagonal in opposite directions in the two faces.
        halves = [("431", GREGORY, "553"), ("553", GREGORY, "Leo28")]
        first, second = agreement.boundaries(halves)
        self.assertEqual(first ^ second, RIM)
        self.assertEqual(agreement.edges(halves), RIM | {face(GREGORY, "553")})
        self.assertEqual(circuit_class(halves), "boundary")

    def test_bare_rim_survives(self):
        self.assertEqual(circuit_class(RIM), "nonzero")
        self.assertEqual(circuit_class([edge[::-1] for edge in RIM]), "nonzero")

    def test_three_readings(self):
        for council, gregory, cyril in product((False, True), repeat=3):
            with self.subTest(council=council, gregory=gregory, cyril=cyril):
                trial = GRANTS.copy()
                if council:
                    trial["553"] |= {P}
                if gregory:
                    trial[GREGORY] |= {"crucified(word,human)"}
                if cyril:
                    trial["431"] |= {M}
                self.assertEqual({k for k in trial if close(trial[k]) != close(GRANTS[k])},
                                 {k for k, added in ((GREGORY, gregory), ("431", cyril)) if added})
                # Keep every edge explicit when removing triangle columns.
                grounds, verdicts = (s[P] | s[M] | s["born(child,mary,human)"]
                                     for s in (skeleton(trial), skeleton(trial, True)))
                self.assertEqual(agreement.betti1(agreement.maximal(grounds)),
                                 int(not (council or gregory)))
                self.assertEqual(agreement.betti1(agreement.maximal(verdicts)), int(not cyril))
                self.assertEqual(agreement.inclusion(grounds, verdicts)["rank"], 0)
                self.assertEqual(agreement.triangle_class(grounds, PASSION),
                                 "boundary" if council or gregory else "nonzero")
                self.assertEqual(agreement.triangle_class(verdicts, PASSION), "boundary")
                for triangle in CHALCEDON:
                    self.assertEqual(agreement.triangle_class(grounds, triangle),
                                     "boundary" if cyril else "absent")
                    self.assertEqual(agreement.triangle_class(verdicts, triangle),
                                     "boundary" if cyril else "nonzero")
                    if cyril:
                        self.assertIn(triangle, grounds)
                        self.assert_filling(grounds - {triangle}, cone(triangle, "681"),
                                            set(combinations(triangle, 2)))

                self.assertEqual(circuit_class(verdicts), "boundary")
                self.assertEqual((face("431", GREGORY) in grounds,
                                  face("431", "553") in grounds,
                                  face(GREGORY, "Leo28") in grounds,
                                  face("Leo28", "553") in grounds),
                                 (cyril, cyril, gregory, True))
                self.assertEqual(circuit_class(grounds),
                                 "boundary" if gregory and cyril else "absent")
                if council or gregory:
                    self.assertIn(PASSION, grounds)
                    reduced = grounds - {PASSION}
                    self.assertEqual(agreement.triangle_class(reduced, PASSION),
                                     "boundary" if gregory else "nonzero")
                    if gregory:
                        self.assert_filling(reduced, cone(PASSION, "Leo28"),
                                            set(combinations(PASSION, 2)))
                if gregory and cyril:
                    halves = {MIND_HALF, CROSS_HALF}
                    self.assert_filling(grounds, halves, RIM)
                    reduced = grounds - halves
                    self.assertEqual(circuit_class(reduced), "boundary")
                    self.assert_filling(reduced, cone(MIND_HALF, "681") |
                                        cone(CROSS_HALF, "Cyril12"), RIM)

    def test_named_cycle_exclusions(self):
        check = getattr(agreement, "cycle_filling", None)
        self.assertTrue(callable(check), "agreement.cycle_filling is required")
        walk = ("431", GREGORY, "Leo28", "553")
        for gregory, cyril in product((False, True), repeat=2):
            with self.subTest(gregory=gregory, cyril=cyril):
                trial = GRANTS.copy()
                trial["553"] |= {P}
                if gregory:
                    trial[GREGORY] |= {"crucified(word,human)"}
                if cyril:
                    trial["431"] |= {M}
                s = skeleton(trial)
                grounds = s[P] | s[M] | s["born(child,mary,human)"]
                facets = agreement.maximal(grounds)
                self.assertEqual(agreement.betti1(facets), 0)
                self.assertEqual(check(facets, PASSION),
                                 dict(status="boundary", filling=[PASSION]))
                result = check(facets, PASSION, exclude=[PASSION[::-1]])
                if gregory:
                    self.assertEqual(result["status"], "boundary")
                    self.assertEqual(result["filling"], sorted(cone(PASSION, "Leo28")))
                    self.assert_filling(grounds - {PASSION}, set(result["filling"]),
                                        set(combinations(PASSION, 2)))
                else:
                    self.assertEqual(result, dict(status="nonzero", filling=[]))

                halves = {MIND_HALF, CROSS_HALF}
                result = check(facets, walk, exclude=halves)
                if gregory and cyril:
                    self.assertEqual(result["status"], "boundary")
                    self.assert_filling(grounds - halves, set(result["filling"]), RIM)
                else:
                    self.assertEqual(result, dict(status="absent", filling=[]))

    def test_exclude_only_one_column_of_a_tetrahedron(self):
        check = getattr(agreement, "cycle_filling", None)
        self.assertTrue(callable(check), "agreement.cycle_filling is required")
        for triangle in combinations("abcd", 3):
            others = set(combinations("abcd", 3)) - {triangle}
            result = check([iter("dcba")], triangle, exclude=[triangle])
            self.assertEqual(result, dict(status="boundary", filling=sorted(others)))
        self.assertEqual(check(["abc"], "abc", exclude=["abc"]),
                         dict(status="nonzero", filling=[]))
        with self.assertRaises(ValueError):
            check(["abcd"], "abac")
        with self.assertRaises(ValueError):
            check(["abcd"], "abc", exclude=["abb"])
