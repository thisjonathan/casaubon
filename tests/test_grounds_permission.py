"""Compare the two attributions of suffering in the Ephesus study."""
from itertools import combinations, product
import unittest

from casaubon import standpoints
from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT
from casaubon.standpoints import Reader


I, H = "sameperson(child,word)", "suffered(child,human)"
K, P = "crucified(word,human)", "suffered(word,human)"
EMPTY = Reader([], [])
PASSION = Reader({I, H}, {"passion"})
CROSS = Reader({K}, {"cross"})
C, D = "born(child,mary,human)", "god(word)"
W, T = "born(word,mary,human)", "theotokos(mary)"
TRANSFERS = {"birth", "title", "cross", "passion"}
A = Reader({C, D, H, I}, TRANSFERS)
B = Reader({C, D, H, W, K}, TRANSFERS)


class PermissionTests(unittest.TestCase):
    def test_one_identification_for_both_events(self):
        self.assertTrue(hasattr(standpoints, "joint_ground_gaps"))
        for sign in T, P:
            self.assertEqual(standpoints.compare(A, B, sign), dict(
                editor="open", left="supported", right="supported", shared="open"))
        result = standpoints.joint_ground_gaps(A, B, (T, P))
        self.assertFalse(result.truncated)
        self.assertEqual(result.additions, {
            (EMPTY, Reader({I}, [])), (Reader({W, K}, []), EMPTY),
        })
        study = (ROOT / "docs/studies/04-ephesus.md").read_text(encoding="utf-8")
        self.assertIn("joint_ground_gaps(a, b, (T, P)", study)

    def test_withholding_passion_against_all_sixteen_extensions(self):
        self.assertTrue(hasattr(standpoints, "joint_ground_gaps"))
        b = Reader(B.grants, B.accepts - {"passion"})
        result = standpoints.joint_ground_gaps(A, b, (T, P))
        self.assertFalse(result.truncated)
        self.assertEqual(result.additions, {
            (EMPTY, Reader({I}, {"passion"})),
            (Reader({K}, []), Reader({I}, [])),
            (Reader({W, K}, []), EMPTY),
        })
        # Only A lacks W and K. Only B lacks I and the passion rule.
        successful = set()
        for n in range(5):
            for subset in combinations((W, K, I, "passion"), n):
                extra = frozenset(subset)
                left = Reader(A.grants | (extra & {W, K}), A.accepts)
                right = Reader(b.grants | (extra & {I}), b.accepts | (extra & {"passion"}))
                if {T, P} <= left.common(right).closure():
                    successful.add(extra)
        minimal = {s for s in successful if not any(t < s for t in successful)}
        self.assertEqual(minimal, {x.grants | y.grants | y.accepts
                                   for x, y in result.additions})

    def test_joint_bound_and_empty_requests(self):
        self.assertTrue(hasattr(standpoints, "joint_ground_gaps"))
        joint = standpoints.joint_ground_gaps
        self.assertEqual(joint(A, A, (T, P)).additions, {(EMPTY, EMPTY)})
        self.assertEqual(joint(A, B, ()).additions, {(EMPTY, EMPTY)})
        impossible = joint(A, B, (T, "!" + P))
        self.assertFalse(impossible.truncated)
        self.assertEqual(impossible.additions, set())
        self.assertEqual(joint(EMPTY, EMPTY, ()).checked, 0)
        limited = joint(A, B, (T, P), max_checks=5)
        self.assertTrue(limited.truncated)
        self.assertEqual(limited.additions, set())
        complete = joint(A, B, (P, T, P), max_checks=6)
        self.assertEqual(complete.checked, 6)
        self.assertFalse(complete.truncated)
        self.assertEqual(complete, joint(A, B, (T, P)))
        with self.assertRaises(ValueError):
            joint(A, B, (T,), max_checks=-1)

    def test_same_grants_same_closure_no_common_route(self):
        self.assertTrue(hasattr(standpoints, "ground_gaps"))
        self.assertTrue({I, H} <= DOCS["431"].claims.keys())
        self.assertEqual(set(DOCS["Cyril12"].claims), {K, P})
        grants = {I, H, K}
        a, b = Reader(grants, {"passion"}), Reader(grants, {"cross"})
        self.assertEqual(a.closure(), grants | {P})
        self.assertEqual(a.closure(), b.closure())
        self.assertEqual(standpoints.compare(a, b, P), dict(
            editor="supported", left="supported", right="supported", shared="open"))
        gaps = standpoints.ground_gaps(a, b, P)
        self.assertEqual(gaps, {
            PASSION: (EMPTY, Reader([], {"passion"})),
            CROSS: (Reader([], {"cross"}), EMPTY),
        })
        self.assertEqual(set(gaps), standpoints.grounds(grants, {"passion", "cross"}, P))
        for sign, verdict, individual in [(P, "supported", "supported"), ("!" + P, "opposed", "both")]:
            left = Reader(grants | {sign}, a.accepts)
            right = Reader(grants | {sign}, b.accepts)
            self.assertEqual(standpoints.compare(left, right, P), dict(
                editor=individual, left=individual, right=individual, shared=verdict))
            direct = {Reader({sign}, []): (EMPTY, EMPTY)}
            self.assertEqual(standpoints.ground_gaps(left, right, sign),
                             gaps | direct if sign == P else direct)
        self.assertEqual(standpoints.ground_gaps(a, b, "!" + P), {})
        study = (ROOT / "docs/studies/04-ephesus.md").read_text(encoding="utf-8")
        self.assertIn("ground_gaps(a, b, P)", study)

    def test_all_restrictions_of_the_two_routes(self):
        self.assertTrue(hasattr(standpoints, "ground_gaps"))
        inputs = (I, H, K, "passion", "cross")
        readers = [Reader(set(s) & {I, H, K}, set(s) & {"passion", "cross"})
                   for n in range(len(inputs) + 1) for s in combinations(inputs, n)]
        for a, b in product(readers, repeat=2):
            gaps = standpoints.ground_gaps(a, b, P)
            for reader, index in [(a, 0), (b, 1)]:
                self.assertEqual(any(pair[index] == EMPTY for pair in gaps.values()),
                                 P in reader.closure())
            self.assertEqual((EMPTY, EMPTY) in gaps.values(), P in a.common(b).closure())
            self.assertEqual(bool(gaps), P in Reader(a.grants | b.grants, RULES).closure())

    def test_split_birth_and_permission_neither_reader_accepts(self):
        self.assertTrue(hasattr(standpoints, "ground_gaps"))
        c, d = "born(child,mary,human)", "god(word)"
        a, b = Reader({I, c}, {"birth"}), Reader({d}, [])
        self.assertEqual(standpoints.ground_gaps(a, b, "theotokos(mary)"), {
            Reader({I, c, d}, {"birth", "title"}):
                (Reader({d}, {"title"}), Reader({I, c}, {"birth", "title"})),
        })
