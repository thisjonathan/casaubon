"""Check the image of a diagonal independently of the model search."""

from itertools import product
from pathlib import Path
import unittest


class DiagonalTests(unittest.TestCase):
    def test_common_preimage_on_one_sort(self):
        for size in range(4):
            with self.subTest(size=size):
                values = "abc"[:size]
                diagonal = {x: (x, x) for x in values}
                for x in values:
                    self.assertEqual(diagonal[x][0], x)
                    self.assertEqual(diagonal[x][1], x)

                square = set(product(values, repeat=2))
                reached = set(diagonal.values())
                self.assertEqual(reached, {p for p in square if p[0] == p[1]})
                self.assertEqual(reached, {p for p in square if diagonal[p[0]] == p})
                self.assertEqual(reached == square, size <= 1)

    def test_separate_choices_miss_a_pair(self):
        diagonal = {x: (x, x) for x in "abc"}
        image = set(diagonal.values())
        self.assertIn("b", {x for x, _ in image})
        self.assertIn("c", {y for _, y in image})
        self.assertNotIn(("b", "c"), image)
        pair = ("b", "c")
        self.assertEqual(diagonal[pair[0]], ("b", "b"))
        self.assertNotEqual(diagonal[pair[0]], pair)

    def test_guide_names_checked_criterion(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "agda/Patterns.agda").read_text(encoding="utf-8")
        guide = (root / "docs/laws/Patterns.md").read_text(encoding="utf-8")
        self.assertIn("module Diagonal ", source)
        section = source.split("module Diagonal ", 1)[1].split("\nmodule ", 1)[0]
        self.assertRegex(section, r"(?m)^  criterion : .*Onto.*Subsingleton")
        self.assertIn("`Diagonal.criterion`", guide)
