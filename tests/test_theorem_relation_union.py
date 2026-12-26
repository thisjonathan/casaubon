"""Immediate arrows with a common carrier, boundary and query point."""

import unittest
from itertools import combinations, product
from pathlib import Path

from tests.test_theorem_boundary_growth import witnesses


class RelationUnionTests(unittest.TestCase):
    def test_each_direction_and_mixed_pairs(self):
        def subsets(items):
            return [set(s) for n in range(len(items) + 1) for s in combinations(items, n)]

        vertices = "ab"
        relations = subsets(list(product(vertices, repeat=2)))
        for left, right, boundary, x in product(relations, relations, subsets(vertices), vertices):
            i, o = witnesses(left, boundary, x)
            j, p = witnesses(right, boundary, x)
            pooled = witnesses(left | right, boundary, x)
            self.assertEqual(pooled, (i | j, o | p))
            same = all((i, o)) or all((j, p))
            mixed = all((i, p)) or all((j, o))
            self.assertEqual(all(pooled), same or mixed)

    def test_split_chain(self):
        left, right = {("a", "b")}, {("b", "c")}
        full = set("abc")
        self.assertEqual(witnesses(left, full, "b"), ({"a"}, set()))
        self.assertEqual(witnesses(right, full, "b"), (set(), {"c"}))
        self.assertEqual(witnesses(left | right, full, "b"), ({"a"}, {"c"}))
        for edges in (left, right):
            self.assertFalse(any(all(witnesses(edges, full, x)) for x in full))

    def test_article_names_checked_declarations(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Fourfold.agda"
        guide = root / "docs/laws/Fourfold.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        for namespace, names in (
            ("RelationUnion", ("outgoing", "combineOut", "incoming", "combineIn")),
            ("MiddleOrigin", ("sufficient", "necessary")),
            ("SplitChain", ("pooled", "neither")),
        ):
            self.assertIn(f"module {namespace} ", source)
            body = source.split(f"module {namespace} ", 1)[1].split("\nmodule ", 1)[0]
            for name in names:
                self.assertRegex(body, rf"(?m)^  {name} :")
                self.assertIn(f"`{namespace}.{name}`", article)
