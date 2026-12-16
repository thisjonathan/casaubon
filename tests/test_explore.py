"""Regression tests for finite relational products and cores."""

import unittest
from itertools import product as tuples

from casaubon.explore import Model, alignments, closure, core, examples, product


class CoreTests(unittest.TestCase):
    def test_examples(self):
        sizes = []
        for title, p in examples():
            with self.subTest(example=title):
                c, r = core(p)
                sizes.append(len(c.vertices))
                self.assertEqual(set(r.values()), set(c.vertices))
                self.assertTrue(all(r[v] == v for v in c.vertices))
                self.assertEqual(c.names, p.names)
                for k, rows in p.relations.items():
                    self.assertEqual(c.relations[k],
                                     {tuple(r[x] for x in row) for row in rows})
                if p.names:
                    self.assertEqual(c.relations["E"], {
                        (("a", "a"), ("b", "b")), (("a", "b"), ("c", "c"))})
                if "Apart" in p.relations:
                    self.assertEqual(len(p.relations["Apart"]), 36)
                    self.assertNotIn((("a", "a"), ("a", "b")), p.relations["Apart"])
        self.assertEqual(sizes, [2, 4, 9, 3, 9])

    def test_all_three_vertex_digraphs(self):
        # Independent check against all maps, with no idempotence requirement.
        vertices = (0, 1, 2)
        pairs = list(tuples(vertices, repeat=2))
        for mask in range(1 << len(pairs)):
            edges = {e for i, e in enumerate(pairs) if mask & (1 << i)}
            minimum = min(len(set(f)) for f in tuples(vertices, repeat=3)
                          if all((f[x], f[y]) in edges for x, y in edges))
            result, _ = core(Model(vertices, {"E": edges}))
            self.assertEqual(len(result.vertices), minimum, edges)

    def test_heterogeneous_arities(self):
        m = Model((1, 2, 3), {"P": {()}, "Q": {(1,)}, "R": {(1, 2, 3)}})
        p = product(m, m)
        self.assertEqual(p.relations["R"], {((1, 1), (2, 2), (3, 3))})
        result, _ = core(p)
        self.assertEqual(result.relations, p.relations)
        self.assertEqual(len(result.vertices), 3)

    def test_alignments(self):
        counts = [(len(m.vertices), len(m.relations["E"])) for _, m in alignments()]
        self.assertEqual(counts, [(4, 2)] * 2 + [(3, 1)] * 2 + [(4, 1)] * 2)
        order, m = next(alignments(reach=True))
        self.assertEqual(order, ("a", "b", "c"))
        self.assertEqual((len(m.vertices), len(m.relations["E"])), (3, 2))

    def test_closure(self):
        self.assertEqual(closure({(1, 2), (2, 1)}), set(tuples((1, 2), repeat=2)))
        self.assertEqual(closure({(1, 2)}), {(1, 2)})


if __name__ == "__main__":
    unittest.main()
