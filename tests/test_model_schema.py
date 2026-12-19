"""Signatures of finite models, products and induced cores."""

import unittest
from itertools import permutations

from casaubon.explore import (
    Model, alignments, closure, core, examples, graph, product, proper_retraction,
)


class ModelSchemaTests(unittest.TestCase):
    def test_named_nan_is_fixed(self):
        v = float("nan")
        for rows, arities in ((set(), {"R": 0}), (set(), {}), ({()}, {}),
                              (set(), {"R": 2}), ({(v, v)}, {})):
            with self.subTest(rows=rows, arities=arities):
                model = Model((v,), {"R": rows}, {"a": v}, arities=arities)
                self.assertIsNone(proper_retraction(model))
                k, r = core(model)
                self.assertIs(k.vertices[0], v)
                self.assertIs(k.names["a"], v)
                self.assertIs(r[v], v)
                self.assertEqual(k.arities, model.arities)
                self.assertEqual(k.relations["R"], rows)

    def test_distinct_nan_vertices_can_fold_onto_a_name(self):
        v, w = float("nan"), float("nan")
        model = Model((v, w), {"R": {(v,), (w,)}}, {"a": v})
        k, r = core(model)
        self.assertEqual(k.vertices, (v,))
        self.assertEqual(k.relations["R"], {(v,)})
        self.assertIs(r[v], v)
        self.assertIs(r[w], v)

    def test_closure_joins_only_the_same_nan(self):
        v, w = float("nan"), float("nan")
        edges = {(0, v), (v, 1), (w, 2)}
        self.assertEqual(closure(edges), edges | {(0, 1)})

    def test_empty_product_remembers_inferred_zero(self):
        unknown = Model((1,), {"R": set()})
        true = Model((1,), {"R": {()}})
        unary = Model((1,), {"R": {(1,)}})
        for left, right in ((unknown, true), (true, unknown)):
            empty = product(left, right)
            self.assertEqual(empty.relations["R"], set())
            with self.assertRaises(ValueError):
                product(empty, unary)
        self.assertEqual(product(unknown, unknown).arities, {})

    def test_invalid_signatures_and_rows(self):
        self.assertTrue(hasattr(Model((), {}), "arities"))
        for declaration in ({"missing": 1}, {"R": -1}, {"R": True},
                            {"R": 1.0}, {"R": None}, {"R": "0"}):
            with self.subTest(declaration=declaration), self.assertRaises(ValueError):
                Model((), {"R": set()}, arities=declaration)
        for key in ("", "  ", 1):
            with self.subTest(key=key), self.assertRaises(ValueError):
                Model((), {key: set()})
        for rows in ({()}, {(1, 1)}, {(1,), ()}, {(2,)}, {"x"}):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                Model((1, "x"), {"R": rows}, arities={"R": 1})
        with self.assertRaises(ValueError):
            Model((1,), {"R": {(), (1,)}})
        with self.assertRaises(ValueError):
            Model((1, 1), {})
        with self.assertRaises(ValueError):
            Model((1,), {}, {"a": 2})
        with self.assertRaises(ValueError):
            Model(([],), {})
        with self.assertRaises(ValueError):
            Model((1,), {}, {"a": []})

    def test_empty_and_nullary_tables(self):
        self.assertTrue(hasattr(Model((), {}), "arities"))
        false = Model((), {"R": set()}, arities={"R": 0})
        true = Model((), {"R": {()}})
        for left in (false, true):
            for right in (false, true):
                p = product(left, right)
                self.assertEqual(p.arities, {"R": 0})
                self.assertEqual(p.relations["R"], left.relations["R"] & right.relations["R"])
            for other in (Model((), {"R": set()}, arities={"R": 2}),
                          Model((1,), {"R": {(1,)}})):
                with self.assertRaises(ValueError):
                    product(left, other)
                with self.assertRaises(ValueError):
                    product(other, left)

    def test_partial_declarations_survive_retraction(self):
        self.assertTrue(hasattr(Model((), {}), "arities"))
        declared = {"E": 2, "T": 0}
        a = Model((0, 1), {"E": set(), "T": {()}, "P": {(0,)}}, {"a": 0},
                  arities=declared)
        b = Model((0, 1), {"E": set(), "T": {()}, "P": set()}, {"a": 0})
        self.assertEqual(declared, {"E": 2, "T": 0})
        for p in (product(a, b), product(b, a)):
            k, r = core(p)
            self.assertEqual(p.arities, {"E": 2, "T": 0, "P": 1})
            self.assertEqual(k.arities, p.arities)
            self.assertEqual(k.relations, {"E": set(), "T": {()}, "P": set()})
            self.assertEqual(r, dict.fromkeys(p.vertices, (0, 0)))
            self.assertEqual(k.names, {"a": (0, 0)})
            with self.assertRaises(ValueError):
                product(k, Model((0,), b.relations, {"a": 0}, arities={"E": 1}))

    def test_graph_signatures_and_alignments(self):
        self.assertEqual(getattr(graph(set()), "arities", None), {"E": 2})
        with self.assertRaises(ValueError):
            product(graph(set()), Model(("a",), {"E": {("a",)}}))
        sizes = []
        for title, p in examples():
            with self.subTest(title=title):
                k, _ = core(p)
                sizes.append(len(k.vertices))
                self.assertEqual(p.arities, dict.fromkeys(p.relations, 2))
                self.assertEqual(k.arities, p.arities)
        self.assertEqual(sizes, [2, 4, 9, 3, 9])
        for reach in (False, True):
            results = list(alignments(reach=reach))
            self.assertEqual([order for order, _ in results], list(permutations("abc")))
            for _, k in results:
                self.assertEqual(k.arities, {"E": 2})
            self.assertEqual([(len(k.vertices), len(k.relations["E"])) for _, k in results],
                             [(3 if reach else 4, 2)] * 2 + [(3, 1)] * 2 + [(4, 1)] * 2)
