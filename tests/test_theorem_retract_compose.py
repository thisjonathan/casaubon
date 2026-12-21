"""Successive reductions and the finite criterion for the last fold."""

import unittest
from itertools import product
from pathlib import Path


class RetractCompositionTests(unittest.TestCase):
    def test_square_to_fork_to_edge(self):
        # One vertex sort, one source constant and one ordered binary relation.
        fork = {("a", "b"), ("a", "c")}
        square = {((x, u), (y, v)) for (x, y), (u, v) in product(fork, repeat=2)}
        edge = {("root", "leaf")}
        up = {"root": "a", "leaf": "b"}
        down = {"a": "root", "b": "leaf", "c": "leaf"}
        diagonal = {x: (x, x) for x in down}
        first = {p: p[0] for p in product(down, repeat=2)}
        include = {x: diagonal[up[x]] for x in up}
        project = {p: down[x] for p, x in first.items()}

        for f, src, dst, before, after in (
            (up, "root", "a", edge, fork),
            (down, "a", "root", fork, edge),
            (diagonal, "a", ("a", "a"), fork, square),
            (first, ("a", "a"), "a", square, fork),
            (include, "root", ("a", "a"), edge, square),
            (project, ("a", "a"), "root", square, edge),
        ):
            self.assertEqual(f[src], dst)
            self.assertLessEqual({(f[x], f[y]) for x, y in before}, after)

        for x in up:
            self.assertEqual(project[include[x]], x)
        fold = {p: include[project[p]] for p in first}
        for p, x in first.items():
            self.assertEqual(fold[p] == p, diagonal[x] == p and up[down[x]] == x)
        self.assertEqual({p for p in first if fold[p] == p}, {("a", "a"), ("b", "b")})
        # Each condition alone misses a different failure at an actual target.
        for p in (("b", "c"), ("c", "c")):
            self.assertIn((("a", "a"), p), square)
            self.assertEqual(fold[p], ("b", "b"))
            self.assertNotEqual(fold[p], p)

    def test_checked_laws_in_article(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Patterns.agda"
        guide = root / "docs/laws/Patterns.md"
        self.assertTrue(module.is_file() and guide.is_file())
        _, marker, body = module.read_text(encoding="utf-8").partition(
            "module RetractComposition where")
        self.assertTrue(marker, "missing composition of successive retractions")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("Retract A B → Retract B C → Retract A C", " ".join(body.split()))
        for law in ("compose", "fixed→stages", "stages→fixed", "square-to-edge"):
            self.assertRegex(body, rf"(?m)^ +{law} : ")
            self.assertIn(f"`{law}`", article)


class FinitePowerTests(unittest.TestCase):
    def test_minimality_laws_in_article(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Patterns.agda"
        guide = root / "docs/laws/Patterns.md"
        self.assertTrue(module.is_file() and guide.is_file())
        _, marker, body = module.read_text(encoding="utf-8").partition(
            "module FinitePowers ")
        self.assertTrue(marker, "missing finite idempotent power construction")
        article = guide.read_text(encoding="utf-8")
        for law in ("idempotent-power", "collision", "no-fold→minimal",
                    "minimal→no-fold", "certify"):
            self.assertRegex(body, rf"(?m)^ +{law} : ")
            self.assertIn(f"`{law}`", article)
        declarations = " ".join(body.split())
        self.assertIn("Finite → NoProperFold → (f : C ⇒ C) → Injective f", declarations)
        self.assertIn("Finite → (f : C ⇒ C) → Power f Idempotent", declarations)
        self.assertIn("foldPower = idempotent-power finiteFork (up ∘ᵐ down)", article)
        self.assertIn("stillMerged = collision (Power.exponent foldPower)", article)

    def test_star_powers_and_names(self):
        vertices = "abcd"
        edges = {("a", "b"), ("a", "c"), ("a", "d")}
        identity = dict(zip(vertices, vertices))
        assignments = [dict(zip(vertices, row)) for row in product(vertices, repeat=4)]
        self.assertEqual(len(assignments), 256)

        def endomorphisms(names):
            return [f for f in assignments if all(f[x] == x for x in names)
                    and all((f[x], f[y]) in edges for x, y in edges)]

        def square(f):
            return {x: f[f[x]] for x in vertices}

        maps = endomorphisms("a")
        collisions = [f for f in maps if len(set(f.values())) < len(vertices)]
        folds = [f for f in maps if f != identity and square(f) == f]
        self.assertEqual((len(maps), len(collisions), len(folds)), (27, 21, 9))
        self.assertEqual(endomorphisms(vertices), [identity])

        swap = dict(a="a", b="c", c="b", d="b")
        self.assertIn(swap, collisions)
        self.assertNotEqual(square(swap), swap)
        self.assertEqual(square(swap), dict(a="a", b="b", c="c", d="c"))
        self.assertIn(square(swap), folds)
        for f in maps:
            # All cycles on the three leaves have length dividing six.
            power = identity
            for _ in range(6):
                power = {x: f[power[x]] for x in vertices}
            self.assertIn(power, maps)
            self.assertEqual(square(power), power)
            self.assertEqual(power in folds, f in collisions)
            for x, y in product(vertices, repeat=2):
                if f[x] == f[y]:
                    self.assertEqual(power[x], power[y])

    def test_last_visit_after_a_fold(self):
        from casaubon.explore import Model, search_core

        star = Model(tuple("abcd"), {"E": {("a", x) for x in "bcd"}}, {"source": "a"})
        partial = search_core(star, limit=9)
        self.assertEqual((partial.steps, partial.retractions), (9, 1))
        self.assertTrue(partial.truncated)
        self.assertIsNone(partial.result)
        complete = search_core(star, limit=10)
        self.assertEqual((complete.steps, complete.retractions), (10, 1))
        self.assertFalse(complete.truncated)
        edge, projection = complete.result
        self.assertEqual(edge.vertices, ("a", "b"))
        self.assertEqual(edge.relations, {"E": {("a", "b")}})
        self.assertEqual(projection, dict(a="a", b="b", c="b", d="b"))
