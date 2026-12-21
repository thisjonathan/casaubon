"""Check reversal directly on endpoint sets, without a graph search."""

import unittest
from itertools import product
from pathlib import Path


def subsets(items):
    items = tuple(items)
    for mask in range(1 << len(items)):
        yield {x for i, x in enumerate(items) if mask & (1 << i)}


def reverse(edges):
    return {(v, u) for u, v in edges}


def profile(edges, boundary, x):
    return (any((x, u) in edges for u in boundary),
            any((u, x) in edges for u in boundary))


class TransposeTests(unittest.TestCase):
    def test_fixed_for_every_boundary(self):
        vertices = "ab"
        for edges in subsets(product(vertices, repeat=2)):
            opposite = reverse(edges)
            fixed = True
            for boundary in subsets(vertices):
                for x in vertices:
                    before = profile(edges, boundary, x)
                    after = profile(opposite, boundary, x)
                    self.assertEqual(after, before[::-1])
                    self.assertEqual(before == after, before[0] == before[1])
                    fixed &= before == after
            self.assertEqual(fixed, edges == opposite)

    def test_reversing_one_factor_is_insufficient(self):
        def paired(left, right):
            return {((x, y), (u, v)) for x, u in left for y, v in right}

        edge = {("a", "b")}
        back = reverse(edge)
        point = ("a", "a")
        boundary = {("b", "b")}
        self.assertEqual(profile(paired(edge, edge), boundary, point), (1, 0))
        self.assertEqual(profile(paired(back, back), boundary, point), (0, 1))
        self.assertEqual(profile(paired(back, edge), boundary, point), (0, 0))

    def test_article_names_checked_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Fourfold.agda"
        guide = root / "docs/laws/Fourfold.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("module Transpose where", source)
        body = source.split("module Transpose where", 1)[1].split("\nmodule ", 1)[0]
        for name in ("swap", "fixed", "productSwap", "sufficient", "necessary",
                     "asymmetric", "square", "oneFactor"):
            self.assertRegex(body, rf"(?m)^  {name} :")
            self.assertIn(f"`Transpose.{name}`", article)
