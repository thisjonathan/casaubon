"""Two successive reductions of the square of the source-only fork."""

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
