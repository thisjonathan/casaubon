"""Exchange the factors of a fork square before or after folding its leaves."""

import unittest
from itertools import product
from pathlib import Path


def swap(point):
    x, y = point
    return y, x


def apply_pair(f, g, point):
    x, y = point
    return f[x], g[y]


class SwapProductTests(unittest.TestCase):
    def test_naturality_requires_exchanging_the_maps(self):
        # Only a is named. Each fold chooses a different surviving leaf.
        edges = {("a", "b"), ("a", "c")}
        f = dict(a="a", b="b", c="b")
        g = dict(a="a", b="c", c="c")
        for fold in (f, g):
            self.assertEqual(fold["a"], "a")
            self.assertLessEqual({(fold[x], fold[y]) for x, y in edges}, edges)

        square = {((x, u), (y, v)) for (x, y), (u, v) in product(edges, repeat=2)}
        self.assertEqual(swap(("a", "a")), ("a", "a"))
        self.assertEqual({(swap(p), swap(q)) for p, q in square}, square)
        for p in product("abc", repeat=2):
            self.assertEqual(swap(swap(p)), p)
            self.assertEqual(swap(p)[0], p[1])
            self.assertEqual(swap(p)[1], p[0])
            self.assertEqual(swap(apply_pair(f, g, p)), apply_pair(g, f, swap(p)))

        target = ("b", "c")
        self.assertIn((("a", "a"), target), square)
        self.assertEqual(swap(apply_pair(f, g, target)), ("c", "b"))
        self.assertEqual(apply_pair(f, g, swap(target)), ("b", "c"))

    def test_article_identifies_swap_laws(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Patterns.agda"
        guide = root / "docs/laws/Patterns.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        _, declaration, body = source.partition("\nmodule SwapProduct where")
        self.assertTrue(declaration, "missing SwapProduct module")
        body = body.partition("\nmodule ")[0]
        _, section, article = article.partition("`SwapProduct`")
        self.assertTrue(section)
        article = article.partition("\n## ")[0]
        for name in ("swap", "first", "second", "involutive", "mapFactors", "natural"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`{name}`", article)
