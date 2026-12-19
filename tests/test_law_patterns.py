"""Check the public Agda laws and their finite named fork × chain analogue."""

import unittest
from pathlib import Path

from casaubon.explore import CHAIN, FORK, core, graph, product


class WitnessTransportTests(unittest.TestCase):
    def test_documented_round_trip_law(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Patterns.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        self.assertRegex(source, r"(?m)^∘ᵐ-cong :")
        self.assertRegex(source, r"(?m)^  compress-expand : .*compress \(expand f\) ≈ f$")

        guide = root / "docs" / "laws" / "Patterns.md"
        self.assertTrue(guide.is_file())
        _, fence, rest = guide.read_text(encoding="utf-8").partition("```agda\n")
        self.assertTrue(fence)
        example, end, _ = rest.partition("```")
        self.assertTrue(end)
        self.assertIn("back = CoreOf.compress-expand four", example)
        self.assertIn("fourth = back idᵐ tt w", example)
        self.assertIn("{-# OPTIONS --safe --without-K #-}", example)
        self.assertIn(
            "noReverse : CoreOf.expand four (CoreOf.compress four idᵐ) ≈ idᵐ → ⊥",
            example,
        )
        self.assertIn("noReverse agree = c≢b (cong fst (agree tt (b , c)))", example)
        self.assertIn("c≢b ()", example)

    def test_named_edge_round_trip(self):
        joint = product(graph(FORK, named=True), graph(CHAIN, named=True))
        small, reduce = core(joint)
        # Three named vertices and one edge x → y between two additional
        # variables. A map is determined by the edge chosen for x and y.
        self.assertEqual(joint.names, {n: (n, n) for n in "abc"})
        a, b, c = (joint.names[n] for n in "abc")
        w = ("a", "b")
        self.assertEqual(len(joint.vertices), 9)
        self.assertEqual(set(small.vertices), {a, b, c, w})
        self.assertEqual(small.names, joint.names)
        self.assertEqual(small.relations["E"], {(a, b), (w, c)})
        self.assertEqual(set(reduce), set(joint.vertices))
        self.assertEqual(set(reduce.values()), set(small.vertices))
        for v in joint.names.values():
            self.assertEqual(reduce[v], v)

        def compress(edge):
            x, y = edge
            return reduce[x], reduce[y]

        # Expansion is inclusion. Check both variables of every core map.
        for edge in small.relations["E"]:
            self.assertIn(edge, joint.relations["E"])
            self.assertEqual(compress(edge), edge)

        # The reverse trip merges two choices of target at each source.
        expected = {
            (a, b): (a, b), (a, ("c", "b")): (a, b),
            (w, c): (w, c), (w, ("b", "c")): (w, c),
        }
        self.assertEqual({e: compress(e) for e in joint.relations["E"]}, expected)
