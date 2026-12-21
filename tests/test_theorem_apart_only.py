"""Independent checks on the unnamed product of the immediate fork and chain."""

import unittest
from itertools import product
from pathlib import Path


CELLS = tuple(x + i for x, i in product("abc", repeat=2))
EDGES = {("aa", "bb"), ("aa", "cb"), ("ab", "bc"), ("ab", "cc")}
APART = {(u, v) for u, v in product(CELLS, repeat=2)
         if u[0] != v[0] and u[1] != v[1]}


class NineCellsTests(unittest.TestCase):
    def test_independent_relations(self):
        diagonal = {u: u[0] * 2 for u in CELLS}
        fold = {u: "aa" if u == "ac" else u for u in CELLS}
        self.assertEqual(len(APART), 36)
        for f, kept, lost, witness, size in (
            (diagonal, APART, EDGES, ("ab", "cc"), 3),
            (fold, EDGES, APART, ("ac", "ba"), 8),
        ):
            self.assertEqual(f["aa"], f["ac"])
            self.assertEqual(len(set(f.values())), size)
            self.assertTrue(all(f[u] == u for u in ("aa", "bb", "cc")))
            self.assertTrue(all((f[u], f[v]) in kept for u, v in kept))
            self.assertIn(witness, lost)
            u, v = witness
            self.assertNotIn((f[u], f[v]), lost)

    def test_two_edges_force_the_chain_coordinate(self):
        # Test each coordinate independently before pairing all survivors.
        colours = []
        for values in product("abc", repeat=len(CELLS)):
            h = dict(zip(CELLS, values))
            if all(h[u] != h[v] for u, v in APART):
                colours.append(h)
        self.assertEqual(len(colours), 12)
        survivors = []
        single_edges = set()
        for left, right in product(colours, repeat=2):
            f = {u: left[u] + right[u] for u in CELLS}
            kept = {(u, v) for u, v in EDGES if (f[u], f[v]) in EDGES}
            if len(set(f.values())) < len(CELLS):
                single_edges.update(kept)
            if {("aa", "bb"), ("ab", "cc")} <= kept:
                survivors.append(f)
                self.assertEqual(kept, EDGES)
        self.assertEqual(single_edges, EDGES)
        swap = {"a": "a", "b": "c", "c": "b"}
        self.assertCountEqual(survivors, [
            {u: u for u in CELLS},
            {x + i: swap[x] + i for x, i in CELLS},
        ])

    def test_article_names_checked_results(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / "agda/Nine.agda").read_text(encoding="utf-8")
        guide = (root / "docs/laws/Patterns.md").read_text(encoding="utf-8")
        for module, laws in (
            ("TwoEdges", ("normal-form", "root", "distinct", "cancel")),
            ("IndependentRelations", ("collision", "keeps-apart", "keeps-edges",
                                      "loses-edge", "loses-apart")),
        ):
            _, found, body = source.partition("module " + module + " ")
            self.assertTrue(found, module)
            self.assertIn(f"`{module}.{laws[0]}`", guide)
            for law in laws:
                self.assertRegex(body.split("\nmodule ", 1)[0], rf"(?m)^  {law} :")
