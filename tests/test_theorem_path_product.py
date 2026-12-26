"""Compare entire walks, including intermediate vertices, at each length."""

import unittest
from itertools import product
from pathlib import Path


def walks(edges, steps):
    paths = set(edges)
    for _ in range(1, steps):
        paths = {p + (y,) for p in paths for x, y in edges if p[-1] == x}
    return paths


class PathProductTests(unittest.TestCase):
    def test_recover_the_chosen_walks(self):
        chain = {("a", "b"), ("b", "c")}
        fork = {("a", "b"), ("a", "c")}
        # The shortcut and two different detours have the same endpoints.
        routes = fork | {("b", "c"), ("a", "d"), ("d", "c")}
        for left in (fork, routes):
            edges = {((x, i), (y, j)) for (x, y), (i, j) in product(left, chain)}
            to_c = set()
            for n in (1, 2):  # No third step in the chain.
                actual = walks(edges, n)
                pairs = set(product(walks(left, n), walks(chain, n)))
                self.assertEqual(actual, {tuple(zip(p, q, strict=True)) for p, q in pairs})
                self.assertEqual({tuple(zip(*w, strict=True)) for w in actual}, pairs)
                to_c.update(w for w in actual if w[0] == ("a", "a") and w[-1] == ("c", "c"))
            self.assertIn(("a", "c"), walks(left, 1))
            self.assertIn(("a", "b", "c"), walks(chain, 2))
            self.assertEqual(to_c, set() if left == fork else {
                (("a", "a"), ("b", "b"), ("c", "c")),
                (("a", "a"), ("d", "b"), ("c", "c")),
            })

    def test_guide_identifies_the_checked_laws(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "agda/Comparisons.agda").read_text(encoding="utf-8")
        guide = (root / "docs/laws/Patterns.md").read_text(encoding="utf-8")
        _, marker, rest = source.partition("module PathProduct ")
        self.assertTrue(marker, "missing PathProduct")
        body = rest.split("\nmodule ", 1)[0]
        for law in ("synchronize", "projection-lengths", "same-length"):
            self.assertRegex(body, rf"(?m)^  {law} :")
            self.assertIn(f"`PathProduct.{law}`", guide)
