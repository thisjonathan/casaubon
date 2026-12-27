"""Check image search against direct enumeration of formulas."""

import unittest
from copy import deepcopy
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

    def test_late_nullary_row(self):
        late = explore.Model((), {"R": set()})
        late.relations["R"].add(())
        fresh = explore.Model((), {"R": {()}})
        unary = explore.Model((), {"R": set()}, arities={"R": 1})
        empty = explore.Model((), {"R": set()})
        bounds = dict(sorts=({}, {}), max_atoms=1, max_variables=0)
        for model in (fresh, late):
            for left, right in ((model, unary), (unary, model)):
                for limit in (0, 2):
                    with self.subTest(late=model is late, reverse=left is unary, limit=limit):
                        before = deepcopy((left, right, bounds))
                        with self.assertRaisesRegex(ValueError, "^different arities for R$"):
                            self.search(left, right, limit=limit, **bounds)
                        self.assertEqual((left, right, bounds), before)
        before = deepcopy((late, empty, bounds))
        result = self.search(late, empty, limit=2, **bounds)
        self.assertEqual((late, empty, bounds), before)
        self.assertEqual((result.status, result.steps, result.side), ("found", 2, "left"))
        self.assertEqual((result.atoms, result.witness, result.failed_maps), ((("R", ()),), (), 1))
        self.assertEqual((late.arities, empty.arities), ({}, {}))

    def test_homomorphisms_with_late_nullary_row(self):
        late = explore.Model((), {"R": set()})
        late.relations["R"].add(())
        fresh = explore.Model((), {"R": {()}})
        unary = explore.Model((), {"R": set()}, arities={"R": 1})
        empty = explore.Model((), {"R": set()})
        sorts = ({}, {})
        for model in (fresh, late):
            for reverse in (False, True):
                for limit in (0, 1):
                    with self.subTest(late=model is late, reverse=reverse, limit=limit):
                        args = (unary, model) if reverse else (model, unary)
                        before = deepcopy((args, sorts))
                        with self.assertRaisesRegex(ValueError, "^different arities for R$"):
                            explore.enumerate_homomorphisms(*args, sorts=sorts, limit=limit)
                        self.assertEqual((args, sorts), before)

                    with self.subTest(late=model is late, reverse=reverse, limit=limit, valid=True):
                        args = (empty, model) if reverse else (model, empty)
                        before = deepcopy((args, sorts))
                        result = explore.enumerate_homomorphisms(*args, sorts=sorts, limit=limit)
                        self.assertEqual(result.maps, ({},) if reverse and limit else ())
                        self.assertEqual((result.steps, result.truncated), (limit, limit == 0))
                        self.assertEqual((args, sorts), before)

    def test_homomorphisms_recheck_recorded_binary_arity(self):
        peer = explore.Model((0, 1), {"E": {(0, 1), (1, 1)}})
        declared = explore.Model((0, 1), {"E": set()}, arities={"E": 2})
        inferred = explore.Model((0, 1), {"E": {(0, 1)}})
        for model in (declared, inferred):
            model.relations["E"] = {(0,)}
            for args in ((model, peer), (peer, model)):
                for limit in (-1, 0, 1):
                    with self.subTest(declared=model is declared, reverse=args[0] is peer,
                                      limit=limit):
                        before = deepcopy(args)
                        error = ("^expected a nonnegative integer limit$" if limit < 0
                                 else "^mixed arities in E$")
                        with self.assertRaisesRegex(ValueError, error):
                            explore.enumerate_homomorphisms(*args, limit=limit)
                        self.assertEqual(args, before)

            model.relations["E"] = {(0, 1)}
            before = deepcopy((model, peer))
            maps = ({0: 0, 1: 1}, {0: 1, 1: 1})
            for limit in (3, 4):
                result = explore.enumerate_homomorphisms(model, peer, limit=limit)
                self.assertEqual(result.maps, maps[:1] if limit == 3 else maps)
                self.assertEqual((result.steps, result.truncated), (limit, limit == 3))
                self.assertEqual((model, peer), before)

    def test_product_with_late_nullary_row(self):
        late = explore.Model((), {"R": set()})
        late.relations["R"].add(())
        fresh = explore.Model((), {"R": {()}})
        unary = explore.Model((), {"R": set()}, arities={"R": 1})
        empty = explore.Model((), {"R": set()})
        for model in (fresh, late):
            for reverse in (False, True):
                with self.subTest(late=model is late, reverse=reverse, valid=False):
                    args = (unary, model) if reverse else (model, unary)
                    before = deepcopy(args)
                    with self.assertRaisesRegex(ValueError, "^different arities for R$"):
                        explore.product(*args)
                    self.assertEqual(args, before)

                with self.subTest(late=model is late, reverse=reverse, valid=True):
                    args = (empty, model) if reverse else (model, empty)
                    before = deepcopy(args)
                    result = explore.product(*args)
                    self.assertEqual(result.relations, {"R": set()})
                    self.assertEqual(result.arities, {"R": 0})
                    self.assertEqual(args, before)

    def test_late_row_declaration_and_recovery(self):
        vertices = ("father", "spirit")
        left, right = (explore.Model(vertices, {"E": set()}, {"source": "father"}, {"E": 2})
                       for _ in range(2))
        sorts = tuple(dict.fromkeys(vertices, "Person") for _ in range(2))
        bounds = dict(sorts=sorts, max_atoms=1, max_variables=1)
        incomplete = ({"father": "Person"}, sorts[1])
        before = deepcopy((left, right, incomplete))
        with self.assertRaisesRegex(ValueError, "^expected nonnegative integer bounds$"):
            self.search(left, right, sorts=incomplete, limit=-1)
        self.assertEqual((left, right, incomplete), before)
        with self.assertRaisesRegex(ValueError, "^expected one nonblank sort per vertex$"):
            self.search(left, right, sorts=incomplete, limit=0)
        self.assertEqual((left, right, incomplete), before)

        rows = left.relations["E"]
        rows.add(("father",))
        before = deepcopy((left, right, bounds))
        with self.assertRaisesRegex(ValueError, "^expected nonnegative integer bounds$"):
            self.search(left, right, limit=-1, **bounds)
        for limit in (0, 2):
            with self.subTest(limit=limit):
                with self.assertRaisesRegex(ValueError, "^mixed arities in E$"):
                    self.search(left, right, limit=limit, **bounds)
        self.assertEqual((left, right, bounds), before)

        rows.remove(("father",))
        rows.add(("father", "spirit"))
        before = deepcopy((left, right, bounds))
        cut = self.search(left, right, limit=2, **bounds)
        self.assertEqual((cut.status, cut.steps), ("truncated", 2))
        self.assertEqual((left, right, bounds), before)
        result = self.search(left, right, limit=3, **bounds)
        self.assertEqual((result.status, result.steps, result.side), ("found", 3, "left"))
        self.assertEqual(result.atoms, (("E", ("source", 0)),))
        self.assertEqual((result.variable_sorts, result.witness, result.failed_maps),
                         (("Person",), ("spirit",), 2))
        same = self.search(left, left, limit=6, **bounds)
        self.assertEqual((same.status, same.steps), ("exhausted", 6))
        self.assertEqual((left, right, bounds), before)

    def test_replacing_all_rows_preserves_inferred_arity(self):
        model = explore.Model((0, 1), {"E": {(0, 1)}})
        peer = explore.Model((0, 1), {"E": set()})
        model.relations["E"] = {(0,)}
        before = deepcopy((model, peer))
        with self.assertRaisesRegex(ValueError, "^mixed arities in E$"):
            self.search(peer, model, limit=0)
        with self.assertRaisesRegex(ValueError, "^mixed arities in E$"):
            explore.product(peer, model)
        self.assertEqual((model, peer), before)

    def test_named_sorted_three_atom_separator(self):
        self.assertTrue(hasattr(explore, "distinguish"))
        vertices = (0, 1, 2, 3)
        sorts = {0: "A", 1: "A", 2: "B", 3: "B"}
        # Masks 69 and 198 in product(("R", "S"), (0, 1), (2, 3)) order.
        left = explore.Model(vertices, {"R": {(0, 2), (1, 2)}, "S": {(1, 2)}}, {"a": 0})
        right = explore.Model(vertices, {"R": {(0, 3), (1, 2)}, "S": {(1, 2), (1, 3)}},
                              {"a": 0})
        bounds = dict(sorts=(sorts, sorts), max_variables=3)
        self.assertEqual(self.search(left, right, max_atoms=2, **bounds).status, "exhausted")
        cut = self.search(left, right, max_atoms=3, limit=64, **bounds)
        self.assertEqual((cut.status, cut.steps, cut.side), ("truncated", 64, None))
        result = self.search(left, right, max_atoms=3, limit=65, **bounds)
        self.assertEqual((result.status, result.steps, result.side), ("found", 65, "left"))
        atoms = (("R", ("a", 0)), ("R", (1, 0)), ("S", (1, 0)))
        self.assertEqual(result.atoms, atoms)
        self.assertEqual(result.variable_sorts, ("B", "A"))
        self.assertEqual(result.witness, (2, 1))
        self.assertEqual(result.failed_maps, 4)
        self.assertTrue(holds(left, atoms, result.witness))

        # Every pair has a witness, but all three atoms must share one assignment.
        assignments = tuple(product((2, 3), (0, 1)))
        for pair, witness in zip(combinations(atoms, 2), ((3, 0), (3, 1), (2, 1)), strict=True):
            self.assertEqual([f for f in assignments if holds(right, pair, f)], [witness])
        self.assertFalse(any(holds(right, atoms, f) for f in assignments))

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
