"""Follow the same mergers on documents and on fixed proof labels."""
import unittest

from casaubon import agreement
from casaubon.corpus import DOCS
from tests.test_agreement_topology import GRANTS, M, P, measure, skeleton


class MergerRank(unittest.TestCase):
    def setUp(self):
        self.map_rank = getattr(agreement, "map_rank", None)
        self.assertTrue(callable(self.map_rank), "agreement.map_rank is required")

    def test_identifications(self):
        square = ["ab", "bc", "cd", "da"]
        rim = ["xy", "yz", "zx"]
        # Contract ab. The other three edges still run once round the rim.
        contract = dict(a="x", b="x", c="y", d="z")
        self.assertEqual(self.map_rank(square, rim, contract), 1)
        self.assertEqual(self.map_rank(square, ["xyz"], contract), 0)
        # Contracting one side of a triangle leaves two copies of xy.
        self.assertEqual(self.map_rank(rim, rim, dict(x="x", y="y", z="x")), 0)
        identity = {v: v for v in "xyz"}
        # Two disjoint rims have the same nonzero image.
        self.assertEqual(self.map_rank(square + rim, rim, contract | identity), 1)
        for target in (rim, ["xyz"]):
            self.assertEqual(self.map_rank(rim, target, identity),
                             agreement.inclusion(rim, target)["rank"])
        with self.assertRaises(ValueError):
            self.map_rank(["xyz"], rim, identity)
        with self.assertRaises(ValueError):
            self.map_rank(["xyz"], rim, {"x": "x", "y": "y"})
        with self.assertRaises(ValueError):
            self.map_rank(["abcd"], ["abc", "abd", "acd", "bcd"], {v: v for v in "abcd"})

    def test_council_blocks(self):
        anchors = ("Anathema 1", "Anathemas 2–3", "Anathemas 4–5",
                   "Anathema 6", "Anathemas 7–8", "Anathema 10")
        claims = DOCS["553"].claims
        self.assertEqual(set(claims.values()), set(anchors))
        groups = {k: frozenset(q for q, loc in claims.items() if loc == anchor)
                  for k, anchor in zip("abcdef", anchors)}
        fixed = {k: GRANTS[k] for k in ("431", "451", "Gregory101", "Cyril12")}
        birth = "born(child,mary,human)"
        supports = {P: {P}, M: {M}, birth: {birth},
                    "cross": {"crucified(word,human)"},
                    "passion": {"sameperson(child,word)", "suffered(child,human)"}}

        for trial in (False, True):
            if trial:
                groups["b"] = groups["b"] | {P}
            previous = None
            for blocks, dimension in [(list("abcdef"), 0), (["a", "b", "cdef"], 1),
                                      (["a", "bcdef"], int(not trial))]:
                grants = {**fixed, **{b: frozenset().union(*(groups[k] for k in b))
                                      for b in blocks}}
                layers = []
                for verdicts, expected in ((False, dimension), (True, 1)):
                    faces = skeleton(grants, verdicts)
                    docs = faces[P] | faces[M] | faces[birth]
                    # Keep labels even when two proofs have the same suppliers.
                    dual = agreement.maximal(
                        {P if verdicts and label in ("cross", "passion") else label
                         for label, leaves in supports.items() if leaves <= row}
                        for row in grants.values())
                    self.assertEqual(measure(docs)[0], expected)
                    self.assertEqual(agreement.betti1(dual), expected)
                    layers.append((docs, dual))
                self.assertEqual(agreement.inclusion(layers[0][0], layers[1][0])["rank"], 0)
                if previous:
                    merger = {k: k for k in fixed}
                    merger.update({k: next(b for b in blocks if k in b) for k in old_blocks})
                    for (src, old), (dst, new), expected in zip(
                            previous, layers, (old_dimension * dimension, 1)):
                        self.assertEqual(self.map_rank(src, dst, merger), expected)
                        self.assertEqual(agreement.inclusion(old, new)["rank"], expected)
                previous, old_blocks, old_dimension = layers, blocks, dimension
