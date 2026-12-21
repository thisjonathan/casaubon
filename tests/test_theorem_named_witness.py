"""Which part of the recipient forces the predecessor in the product?"""

import unittest
from itertools import product
from pathlib import Path


class NamedWitnessTests(unittest.TestCase):
    def test_images_of_the_witness_edge(self):
        fork = {("a", "b"), ("a", "c")}
        chain = {("a", "b"), ("b", "c")}
        edges = {((i, k), (j, l)) for (i, j), (k, l) in product(fork, chain)}
        cells = list(product("abc", repeat=2))
        a, b, c = ((i, i) for i in "abc")
        w = ("a", "b")
        self.assertIn((w, c), edges)
        # Every possible image of this one edge, even without a global map.
        images = {(x, y) for x, y in product(cells, repeat=2)
                  if (x, y) in edges and y[1] == "c"}
        self.assertEqual(images, {(w, c), (w, ("b", "c"))})
        self.assertTrue(all(x not in (a, b, c) for x, _ in images))

        # Plain.inc after Plain.proj preserves all four edges and fixes a and b.
        fold = {p: a if p[0] == "a" else b for p in cells}
        self.assertEqual((fold[a], fold[b]), (a, b))
        self.assertEqual((fold[w], fold[c]), (a, b))
        self.assertEqual({(fold[x], fold[y]) for x, y in edges}, {(a, b)})
        self.assertIn((a, b), edges)

    def test_guide_identifies_witness_laws(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "agda/Comparisons.agda").read_text(encoding="utf-8")
        guide = (root / "docs/laws/Patterns.md").read_text(encoding="utf-8")
        _, marker, body = source.partition("\nmodule WitnessImage where")
        self.assertTrue(marker, "missing WitnessImage module")
        body = body.partition("\nmodule ")[0]
        for law in ("forced", "noReplacement", "releaseC"):
            self.assertIn(f"\n  {law} :", body)
            self.assertIn(f"`WitnessImage.{law}`", guide)
