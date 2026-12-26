"""Independent finite check with one vertex sort, names a,b,c and binary E."""

import re
import unittest
from itertools import product
from pathlib import Path


def square(edges):
    return {((x, u), (y, v)) for (x, y), (u, v) in product(edges, repeat=2)}


class ProductRetractTests(unittest.TestCase):
    def test_guide_introduction_distinguishes_merging_from_mediation(self):
        guide = Path(__file__).resolve().parents[1] / "docs/laws/Patterns.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        opening = " ".join(article.partition("\n## ")[0].split())
        self.assertIn("merge distinct product assignments", opening)
        self.assertIn("a fixed pair may have no mediator", opening)
        self.assertIn("any mediator is pointwise unique", opening)
        self.assertIn("](#can-the-diagonal-still-pair-the-two-assignments)", opening)
        self.assertIn("\n### Can the diagonal still pair the two assignments?\n", article)

    def test_overview_links_existence_to_the_inherited_projections(self):
        overview = Path(__file__).resolve().parents[1] / "README.md"
        text = " ".join(overview.read_text(encoding="utf-8").split())
        self.assertIn("(docs/laws/Patterns.md#can-the-diagonal-still-pair-the-two-assignments)", text)
        self.assertNotIn("can lose uniqueness of the maps", text)

    def test_two_leaf_folds(self):
        # Two copies of the extended fork choose different images for d.
        fork = {("a", "b"), ("a", "c")}
        extended = fork | {("a", "d")}
        small = set(product("abc", repeat=2))
        large = set(product("abcd", repeat=2))
        include = {p: p for p in small}
        reduce = {(x, y): ("b" if x == "d" else x, "c" if y == "d" else y)
                  for x, y in large}
        for f, source, target in ((include, fork, extended), (reduce, extended, fork)):
            for n in "abc":
                self.assertEqual(f[n, n], (n, n))
            self.assertLessEqual({(f[x], f[y]) for x, y in square(source)}, square(target))
        self.assertEqual(reduce["d", "d"], ("b", "c"))
        for p in small:
            self.assertEqual(reduce[include[p]], p)
        for p in large:
            image = include[reduce[p]]
            self.assertEqual(include[reduce[image]], image)
        self.assertNotEqual(include[reduce["d", "d"]], ("d", "d"))

    def test_named_core_square_has_a_proper_retract(self):
        fork = {("a", "b"), ("a", "c")}
        names = "abc"
        maps = [dict(zip(names, images)) for images in product(names, repeat=3)]
        endos = [f for f in maps if all(f[n] == n for n in names)
                 and all((f[x], f[y]) in fork for x, y in fork)]
        self.assertEqual(endos, [dict(zip(names, names))])

        fold = {(x, y): (x, x) for x, y in product(names, repeat=2)}
        diagonal = {(n, n) for n in names}
        self.assertEqual(set(fold.values()), diagonal)
        for p in diagonal:
            self.assertEqual(fold[p], p)
        edges = square(fork)
        self.assertLessEqual({(fold[x], fold[y]) for x, y in edges}, edges)
        self.assertEqual(fold["a", "b"], fold["a", "a"])

    def test_diagonal_loses_the_pair_of_projections(self):
        names = "abc"
        vertices = list(product(names, repeat=2))
        fork = {("a", "b"), ("a", "c")}
        edges = square(fork)
        left = {p: p[0] for p in vertices}
        right = {p: p[1] for p in vertices}
        include = {n: (n, n) for n in names}
        fold = {p: include[left[p]] for p in vertices}
        self.assertEqual(len(vertices), 9)
        self.assertEqual({p for p in vertices if fold[p] == p},
                         {("a", "a"), ("b", "b"), ("c", "c")})

        # Names force three values. Try every image of the six other vertices.
        free = [p for p in vertices if p not in include.values()]
        self.assertEqual(len(free), 6)
        maps = []
        for images in product(names, repeat=len(free)):
            h = {v: n for n, v in include.items()}
            h.update(zip(free, images))
            if all((h[x], h[y]) in fork for x, y in edges):
                maps.append(h)
        self.assertEqual(len(maps), 324)
        self.assertIn(left, maps)
        self.assertIn(right, maps)

        def mediators(f, g):
            return [h for h in maps if all(include[h[p]] == (f[p], g[p])
                                           for p in vertices)]

        self.assertEqual(mediators(left, left), [left])
        self.assertEqual(mediators(left, right), [])

    def test_inherited_projection_laws(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "agda/Patterns.agda").read_text(encoding="utf-8")
        article = (root / "docs/laws/Patterns.md").read_text(encoding="utf-8")
        self.assertIn("module Inherited ", source)
        for law in ("mediator-unique", "mediator-fixes", "mediate-fixed",
                    "universal→identity", "identity→universal"):
            self.assertRegex(source, rf"(?m)^    {law} : ")
            self.assertIn(f"`{law}`", article)
        self.assertIn("noMediator : D.Mediator (π₁ {B = namedFork}) (π₂ {A = namedFork}) → ⊥",
                      article)
        self.assertIn("D.mediator-fixes", article)

    def test_guide_identifies_checked_laws(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Patterns.agda"
        guide = root / "docs/laws/Patterns.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("module ProductRetract where", source)
        for name in ("combine", "square-not-core"):
            self.assertRegex(source, rf"(?m)^  {name} : ")
            self.assertIn(f"`ProductRetract.{name}`", article)

    def test_mixed_retract_example(self):
        guide = Path(__file__).resolve().parents[1] / "docs/laws/Patterns.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        examples = re.findall(r"^```agda\n(.*?)^```$", article, re.MULTILINE | re.DOTALL)
        blocks = [block for block in examples if "module MixedRetract where" in block]
        self.assertEqual(len(blocks), 1)
        example = " ".join(blocks[0].split())
        self.assertIn("{-# OPTIONS --safe --without-K #-}", example)
        self.assertIn("ProductRetract.combine (from-core four) (diagonal {A = namedFork})",
                      example)
        self.assertIn("run R.project tt (run R.include tt (w , c)) ≡ (w , c)", example)
        self.assertIn("R.round-trip tt (w , c)", example)
        self.assertIn("(R.fold ∘ᵐ R.fold) ≈ R.fold", example)
        self.assertIn("stable = R.idempotent", example)
        self.assertIn("run R.fold tt ((b , c) , (a , b)) ≡ ((c , c) , (a , a))", example)
        self.assertIn("changed = refl", example)
