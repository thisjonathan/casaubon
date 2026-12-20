"""Independent endpoint sets for one binary relation on three vertices."""

import unittest
from itertools import combinations, product
from pathlib import Path


def witnesses(edges, boundary, x):
    incoming = {u for u, v in edges if v == x and u in boundary}
    outgoing = {v for u, v in edges if u == x and v in boundary}
    return incoming, outgoing


class BoundaryGrowthTests(unittest.TestCase):
    def test_chain_and_single_edge(self):
        single = {("a", "b")}
        chain = single | {("b", "c")}
        full = set("abc")
        self.assertEqual(witnesses(chain, {"b"}, "b"), (set(), set()))
        self.assertEqual(witnesses(chain, {"a", "b"}, "b"), ({"a"}, set()))
        self.assertEqual(witnesses(chain, full, "b"), ({"a"}, {"c"}))
        self.assertEqual(witnesses(single, full, "b"), ({"a"}, set()))

        boundaries = [set(s) for n in range(4) for s in combinations("abc", n)]
        inclusions = [(b, c) for b, c in product(boundaries, repeat=2) if b <= c]
        self.assertEqual(len(inclusions), 27)
        for edges in (single, chain):
            for small, large in inclusions:
                for x in "abc":
                    before = witnesses(edges, small, x)
                    after = witnesses(edges, large, x)
                    for old, new in zip(before, after, strict=True):
                        self.assertLessEqual(old, new)
            for boundary in boundaries:
                middles = {x for x in "abc" if all(witnesses(edges, boundary, x))}
                expected = {"b"} if edges == chain and {"a", "c"} <= boundary else set()
                self.assertEqual(middles, expected)

    def test_article_names_checked_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Fourfold.agda"
        guide = root / "docs/laws/Fourfold.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        for namespace, names in (
            ("BoundaryGrowth", ("incoming", "outgoing", "stable", "forcesNoWalk")),
            ("ChainGrowth", ("noSmallMiddle", "fullMiddle", "notStable", "noSingleMiddle")),
        ):
            self.assertIn(f"module {namespace} ", source)
            body = source.split(f"module {namespace} ", 1)[1].split("\nmodule ", 1)[0]
            for name in names:
                self.assertRegex(body, rf"(?m)^  {name} :")
                self.assertIn(f"`{namespace}.{name}`", article)
