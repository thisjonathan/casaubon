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


class PermissionTests(unittest.TestCase):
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
