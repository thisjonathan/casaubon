"""Check proposed maps separately from the finite core search."""

from contextlib import redirect_stdout
from importlib.util import find_spec
from io import StringIO
import unittest

from casaubon.explore import Model, alignments, core, examples


def endomorphism_sizes(model):
    """Enumerate all name-preserving endomorphisms of a binary graph."""
    edges = [(x, y, rows) for rows in model.relations.values() for x, y in rows]
    f = {x: x for x in model.names.values()}
    free = [x for x in model.vertices if x not in f]

    def visit(i):
        if any((f[x], f[y]) not in rows for x, y, rows in edges if x in f and y in f):
            return
        if i == len(free):
            yield len(set(f.values()))
            return
        x = free[i]
        for y in model.vertices:
            f[x] = y
            yield from visit(i + 1)
        del f[x]

    yield from visit(0)


class WitnessTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.witness"), "missing witness verifier")
        from casaubon import witness
        self.w = witness

    def test_hashable_images(self):
        x = frozenset()
        for tables in ({}, {"U": {(x,)}}):
            m = Model((x,), tables)
            for verify in (self.w.verify_homomorphism, self.w.verify_retraction):
                with self.subTest(tables=tables, check=verify.__name__):
                    self.assertIsNone(verify(m, m, {x: x}))
                    with self.assertRaisesRegex(ValueError, "image.*outside.*set"):
                        verify(m, m, {x: set()})

    def test_vertex_identity(self):
        x = float("nan")
        for names in ({}, {"a": x}):
            with self.subTest(named=bool(names)):
                try:
                    m = Model((x,), {"U": {(x,)}}, names)
                except ValueError as error:
                    # Allow only an explicit future restriction on these vertices.
                    self.assertRegex(str(error).lower(), "reflexiv|nan")
                    continue
                for verify in (self.w.verify_homomorphism, self.w.verify_retraction):
                    try:
                        self.assertIsNone(verify(m, m, {x: x}))
                    except ValueError as error:
                        self.fail(f"identity on an admitted vertex rejected: {error}")
                    with self.assertRaisesRegex(ValueError, "outside"):
                        verify(m, m, {x: float("nan")})

    def test_map_domain_and_range(self):
        m = Model((0, 1), {})
        for f, reason in [([0, 1], "mapping"), ({0: 0}, "missing"),
                          ({0: 0, 1: 1, 2: 0}, "extra"),
                          ({0: 0, 1: 2}, "outside"), ({0: [], 1: 1}, "outside")]:
            with self.subTest(f=f), self.assertRaisesRegex(ValueError, reason):
                self.w.verify_homomorphism(m, m, f)

    def test_signature(self):
        m = Model((0,), {"R": set()}, arities={"R": 2})
        self.w.verify_homomorphism(m, Model((0,), {"R": set()}), {0: 0})
        for other in (Model((0,), {}), Model((0,), {"R": set()}, {"a": 0}),
                      Model((0,), {"R": set()}, arities={"R": 0})):
            with self.assertRaisesRegex(ValueError, "signature|arit"):
                self.w.verify_homomorphism(m, other, {0: 0})

    def test_only_names_obstruct(self):
        together = Model((0,), {}, {"a": 0, "b": 0})
        separate = Model((1, 2), {}, {"a": 1, "b": 2})
        for y, name in [(1, "b"), (2, "a")]:
            with self.assertRaisesRegex(ValueError, f"name {name}"):
                self.w.verify_homomorphism(together, separate, {0: y})
        self.w.verify_homomorphism(separate, together, {1: 0, 2: 0})

    def test_all_tuple_positions_and_nullary(self):
        m = Model((0, 1, 2), {"P": {()}, "R": {(0, 0, 0), (0, 1, 2)}})
        k = Model((0, 1), {"P": {()}, "R": {(0, 0, 0), (0, 1, 1)}})
        fold = {0: 0, 1: 1, 2: 1}
        self.w.verify_homomorphism(m, k, fold)
        with self.assertRaisesRegex(ValueError, r"R.*absent.*\(0, 1, 0\)"):
            self.w.verify_homomorphism(m, k, fold | {2: 0})
        false = Model(k.vertices, k.relations | {"P": set()})
        with self.assertRaisesRegex(ValueError, r"P.*absent.*\(\)"):
            self.w.verify_homomorphism(m, false, fold)

    def test_inclusion_and_fixed_points(self):
        m = Model((0, 1), {"Q": set()})
        self.w.verify_retraction(m, m, {0: 0, 1: 1})  # Valid but reducible.
        self.w.verify_retraction(m, Model((0,), {"Q": set()}), {0: 0, 1: 0})
        with self.assertRaisesRegex(ValueError, "fixed"):
            self.w.verify_retraction(m, m, {0: 1, 1: 0})
        with self.assertRaisesRegex(ValueError, "absent"):
            self.w.verify_retraction(m, Model((0,), {"Q": {(0,)}}), {0: 0, 1: 0})
        with self.assertRaisesRegex(ValueError, "outside"):
            self.w.verify_retraction(m, Model((2,), {"Q": set()}), {0: 2, 1: 2})

    def test_corrupt_projection(self):
        _, m = list(examples())[1]
        k, f = core(m)
        f["c", "b"] = ("a", "a")
        with self.assertRaises(ValueError) as caught:
            self.w.verify_retraction(m, k, f)
        self.assertIn("E(('a', 'a'), ('c', 'b'))", str(caught.exception))
        self.assertIn("absent E(('a', 'a'), ('a', 'a'))", str(caught.exception))

    def test_bundled_projections_and_minimality(self):
        cases = list(self.w.certificates())
        self.assertEqual([(title, p) for title, p, _, _ in cases[:5]], list(examples()))
        self.assertEqual(len(cases), 17)
        for reach, start in [(False, 5), (True, 11)]:
            for (order, result), (title, p, k, _) in zip(
                    alignments(reach=reach), cases[start:start + 6], strict=True):
                self.assertIn("".join(order), title)
                self.assertEqual(p.names, {x: (x, y) for x, y in zip("abc", order)})
                self.assertEqual(k, result)
        sizes = [2, 4, 9, 3, 9, 4, 4, 3, 3, 4, 4, 3, 3, 3, 3, 4, 4]
        counts = [1, 1, 2, 2, 4] + [1] * 12
        for (title, p, k, f), size, count in zip(cases, sizes, counts, strict=True):
            with self.subTest(title=title):
                self.assertEqual((k, f), core(p))
                self.assertEqual(len(k.vertices), size)
                self.assertEqual(set(f.values()), set(k.vertices))
                self.w.verify_retraction(p, k, f)
                self.assertEqual(list(endomorphism_sizes(k)), [size] * count)

    def test_readable_maps(self):
        output = StringIO()
        with redirect_stdout(output):
            self.w.main()
        report = output.getvalue()
        self.assertIn("minimality unchecked", report)
        self.assertEqual(report.count("retraction verified"), 17)
        self.assertEqual(report.count(" -> "), 153)
        blocks = report.split("\n\n")[1:]
        for block, (title, p, k, f) in zip(blocks, self.w.certificates(), strict=True):
            self.assertTrue(block.startswith(title + " |"))
            self.assertIn("Fixed: " + " ".join(f"({','.join(x)})" for x in k.vertices), block)
            self.assertEqual([line.strip() for line in block.splitlines() if " -> " in line],
                             [f"({','.join(x)}) -> ({','.join(f[x])})" for x in p.vertices])
