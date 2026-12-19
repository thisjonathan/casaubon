"""Check image search against direct enumeration of formulas."""

import unittest
from itertools import combinations, product

from casaubon import explore


def holds(model, atoms, values):
    for key, terms in atoms:
        row = tuple(model.names[t] if isinstance(t, str) else values[t] for t in terms)
        if key is None:
            if row[0] not in {row[1]}:
                return False
        elif row not in model.relations[key]:
            return False
    return True


class CountermodelTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(explore, "distinguish"))
        self.search = explore.distinguish

    def test_fork_chain(self):
        fork, chain = map(explore.graph, (explore.FORK, explore.CHAIN))
        result = self.search(fork, chain, max_atoms=2, max_variables=3)
        self.assertEqual((result.status, result.side), ("found", "right"))
        self.assertEqual(result.atoms, (("E", (0, 1)), ("E", (1, 2))))
        self.assertEqual(result.witness, ("a", "b", "c"))
        self.assertEqual(result.failed_maps, 27)
        self.assertTrue(holds(chain, result.atoms, result.witness))
        self.assertFalse(any(holds(fork, result.atoms, f)
                             for f in product(fork.vertices, repeat=3)))
        self.assertEqual(self.search(fork, chain, max_atoms=1).status, "exhausted")
        self.assertEqual(self.search(fork, chain, max_variables=2).status, "exhausted")
        fork.names = chain.names = {v: v for v in fork.vertices}
        named = self.search(fork, chain, max_variables=0)
        self.assertEqual((named.side, named.atoms, named.witness, named.failed_maps),
                         ("left", (("E", ("a", "c")),), (), 1))

    def test_budget(self):
        left = explore.Model((0,), {"P": {(0,)}})
        right = explore.Model((1, 2), {"P": set()})
        for limit in range(3):
            result = self.search(left, right, limit=limit)
            self.assertEqual((result.status, result.steps, result.side),
                             ("truncated", limit, None))
        result = self.search(left, right, limit=3)
        self.assertEqual((result.status, result.steps, result.failed_maps), ("found", 3, 2))
        self.assertEqual(self.search(left, right, max_variables=0, limit=1).status,
                         "exhausted")
        for kwargs in (dict(limit=-1), dict(max_atoms=True), dict(max_variables=1.5)):
            with self.assertRaises(ValueError):
                self.search(left, right, **kwargs)

    def test_sorts_and_signatures(self):
        sorts = {0: "a", 1: "b", 2: "a"}
        left = explore.Model((0, 1, 2), {"R": {(0, 1)}, "S": {(1, 0)}})
        right = explore.Model((0, 1, 2), {"R": {(0, 1)}, "S": {(1, 2)}})
        result = self.search(left, right, sorts=(sorts, sorts))
        self.assertEqual(result.variable_sorts, ("a", "b"))
        self.assertEqual((result.side, result.witness, result.failed_maps), ("left", (0, 1), 2))
        self.assertTrue(holds(left, result.atoms, result.witness))
        self.assertFalse(any(holds(right, result.atoms, f) for f in ((0, 1), (2, 1))))
        self.assertEqual(self.search(left, right, sorts=(sorts, sorts),
                                     max_atoms=1).status, "exhausted")
        for bad in ({0: "a"}, sorts | {3: "b"}, sorts | {1: "a"}):
            with self.assertRaises(ValueError):
                self.search(left, right, sorts=(sorts, bad))
        left.names = {"x": 0}
        with self.assertRaises(ValueError):
            self.search(left, right)
        right.names = {"x": 1}
        with self.assertRaises(ValueError):
            self.search(left, right, sorts=(sorts, sorts))
        with self.assertRaises(ValueError):
            self.search(explore.Model((), {"P": set()}, arities={"P": 2}),
                        explore.Model((), {"P": {()}}))

    def test_empty_sort_equality_and_nullary(self):
        v = float("nan")
        left = explore.Model((v,), {"Ready": {()}}, {"x": v, "y": v})
        right = explore.Model((0, 1), {"Ready": set()}, {"x": 0, "y": 1})
        self.assertEqual(self.search(left, right, limit=1).status, "truncated")
        result = self.search(left, right, max_variables=0)
        self.assertEqual(result.atoms, ((None, ("x", "y")),))
        self.assertTrue(holds(left, result.atoms, ()))
        self.assertFalse(holds(right, result.atoms, ()))
        right.names["y"] = 0
        self.assertEqual(self.search(left, right).atoms, (("Ready", ()),))
        a, b = explore.Model((0,), {}), explore.Model((0, 1), {})
        result = self.search(a, b, sorts=({0: "a"}, {0: "a", 1: "b"}), max_atoms=0)
        self.assertEqual((result.side, result.atoms, result.variable_sorts,
                          result.witness, result.failed_maps), ("right", (), ("b",), (1,), 0))
        self.assertEqual(self.search(a, b, max_atoms=0).status, "exhausted")

    def test_brute_force_two_vertices(self):
        vertices = (0, 1)
        edges = list(product(vertices, repeat=2))
        for names in ({}, {"root": 0}):
            models = [explore.Model(vertices, {"E": {e for i, e in enumerate(edges)
                                                      if mask & (1 << i)}}, names)
                      for mask in range(16)]
            terms = (*vertices, *names)
            atoms = [("E", row) for row in product(terms, repeat=2)]
            formulas = [q for n in (1, 2) for q in combinations(atoms, n)]
            truths = [[any(holds(m, q, f) for f in edges) for q in formulas] for m in models]
            for i, j in product(range(16), repeat=2):
                minimum = next((len(q) for q, x, y in zip(formulas, truths[i], truths[j])
                                if x != y), None)
                result = self.search(models[i], models[j], max_variables=2, max_atoms=2)
                if minimum is None:
                    self.assertEqual(result.status, "exhausted")
                    continue
                self.assertEqual((result.status, len(result.atoms)), ("found", minimum))
                yes, no = (i, j) if result.side == "left" else (j, i)
                self.assertTrue(holds(models[yes], result.atoms, result.witness))
                self.assertFalse(any(holds(models[no], result.atoms, f) for f in edges))
