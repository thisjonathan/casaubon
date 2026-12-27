"""Inspect failed obligations without parsing diagnostic messages."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from casaubon import witness
from casaubon.explore import Model, core, examples


class WitnessExplanationTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(witness, "WitnessError"))
        self.error = witness.WitnessError
        self.assertTrue(issubclass(self.error, ValueError))

    def failure(self, check, *args, **kwargs):
        with self.assertRaises(ValueError) as caught:
            check(*args, **kwargs)
        self.assertIsInstance(caught.exception, self.error)
        return caught.exception

    def test_duplicate_source(self):
        title = "Immediate, named"
        aa, bb, cb = ("a", "a"), ("b", "b"), ("c", "b")
        first, second = (cb, aa), (cb, bb)
        malformed = (cb, ["b"])
        with self.assertRaises(ValueError) as caught:
            witness.verify_json(title, json.dumps([first, malformed, second]))
        self.assertEqual(str(caught.exception), "assignment 2: expected two pairs of strings")

        for rows, original, repeated in [
            ([first, second], aa, bb),
            ([first, first], aa, aa),
            ([second, first], bb, aa),
            ([first, second, malformed], aa, bb),
        ]:
            with self.subTest(rows=rows):
                e = self.failure(witness.verify_json, title, json.dumps(rows))
                self.assertEqual(str(e), "assignment 2: duplicate source ('c', 'b')")
                self.assertEqual((e.phase, e.code, e.vertex), ("input", "duplicate_source", cb))
                for field in ("first_index", "repeated_index", "first_image", "repeated_image"):
                    self.assertTrue(hasattr(e, field), field)
                self.assertEqual((e.first_index, e.repeated_index), (1, 2))
                self.assertEqual((e.first_image, e.repeated_image), (original, repeated))

        for row in (first, second):
            e = self.failure(witness.verify_json, title, json.dumps([row]))
            self.assertEqual((e.phase, e.code, e.vertex), ("projection", "missing", aa))

    def test_duplicate_recovery(self):
        title = "Immediate, named"
        aa, ab, ac, ba, bb, bc, ca, cb, cc = [(x, y) for x in "abc" for y in "abc"]
        rows = [(aa, aa), (ab, ab), (ac, cc), (ba, aa), (bb, bb),
                (bc, cc), (ca, aa), (cb, aa), (cc, cc), (cb, bb)]
        conflict = json.dumps(rows)
        recovered = json.dumps(rows[:7] + rows[8:])
        self.assertIsNone(witness.verify_json(title, recovered))
        e = self.failure(witness.verify_json, title, json.dumps(rows[:-1]))
        self.assertEqual((e.phase, e.code, e.symbol, e.row, e.image),
                         ("projection", "lost_tuple", "E", (aa, cb), (aa, aa)))

        message = "assignment 10: duplicate source ('c', 'b')"
        repeat = json.dumps(rows[:-1] + [rows[7]])
        cases = [
            (conflict, 2, "conflicting images (assignment 8: ('a', 'a'), assignment 10: ('b', 'b'))"),
            (repeat, 2, "the same image (assignments 8 and 10: ('a', 'a'))"),
            (recovered, 0, None),
        ]
        for data, status, detail in cases:
            with self.subTest(detail=detail), TemporaryDirectory() as directory:
                path = Path(directory) / "fold.json"
                path.write_bytes(data.encode())
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "casaubon.witness", "--check", title, str(path)],
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, status)
                self.assertEqual(path.read_bytes(), data.encode())
                if status:
                    self.assertEqual(result.stdout, "")
                    self.assertTrue(result.stderr.endswith(f"error: {message} with {detail}\n"), result.stderr)
                else:
                    self.assertEqual(result.stderr, "")
                    self.assertEqual(result.stdout, title + " | retraction verified (minimality unchecked)\n")

        e = self.failure(witness.verify_json, title, conflict)
        self.assertEqual(str(e), message)
        self.assertEqual((e.phase, e.code, e.vertex), ("input", "duplicate_source", cb))
        for field in ("first_index", "repeated_index", "first_image", "repeated_image"):
            self.assertTrue(hasattr(e, field), field)
        self.assertEqual((e.first_index, e.repeated_index), (8, 10))
        self.assertEqual((e.first_image, e.repeated_image), (aa, bb))

    def test_signature_difference(self):
        binary = Model((), {"E": set()}, arities={"E": 2})
        empty = Model((), {})
        named = Model((0,), {}, {"root": 0})
        unnamed = Model((0,), {})
        left = Model((0,), {"A": set()}, {"z": 0, "y": 0})
        right = Model((0,), {"B": set()}, {"x": 0})
        legacy = Model((0,), {}, {1: 0, "z": 0, None: 0})
        common = Model((0,), {}, {1: 0})
        for check, phase in [(witness.verify_homomorphism, "homomorphism"),
                             (witness.verify_retraction, "projection")]:
            for a, b, kind, symbol, present in [
                (binary, empty, "relation", "E", True),
                (named, unnamed, "constant", "root", True),
                (left, right, "constant", "x", False),
                (Model((), {"Z": set(), "F": set()}), binary, "relation", "E", False),
                (legacy, common, "constant", "z", True),
            ]:
                for source, target, expected in [(a, b, present), (b, a, not present)]:
                    with self.subTest(phase=phase, symbol=symbol, expected=expected):
                        e = self.failure(check, source, target, {v: v for v in source.vertices})
                        self.assertEqual((e.phase, e.code), (phase, "signature"))
                        self.assertTrue(hasattr(e, "symbol_kind"))
                        self.assertEqual((e.symbol_kind, e.symbol), (kind, symbol))
                        self.assertIs(e.expected, expected)
                        self.assertIs(e.actual, not expected)

            self.assertIsNone(check(legacy, legacy, {0: 0}))
            self.assertIsNone(check(binary, Model((), {"E": set()}), {}))
            unary = Model((), {"E": set()}, arities={"E": 1})
            e = self.failure(check, binary, unary, {})
            self.assertEqual((e.phase, e.code, e.symbol, e.expected, e.actual),
                             (phase, "arity", "E", 2, 1))

    def test_named_product(self):
        _, board = list(examples())[1]
        kept, projection = core(board)
        self.assertIsNone(witness.verify_retraction(board, kept, projection))
        a = ("a", "a")
        e = self.failure(witness.verify_retraction, board, kept, projection | {("c", "b"): a})
        self.assertEqual((e.phase, e.code, e.symbol), ("projection", "lost_tuple", "E"))
        self.assertEqual((e.row, e.image), ((a, ("c", "b")), (a, a)))
        self.assertNotIn(e.image, kept.relations[e.symbol])

    def test_writable_view_before_later_missing_assignment(self):
        y = memoryview(bytearray())
        for vertices in ((0,), (0, 1)):
            m = Model(vertices, {})
            for check, phase in [(witness.verify_homomorphism, "homomorphism"),
                                 (witness.verify_retraction, "projection")]:
                with self.subTest(vertices=vertices, phase=phase):
                    self.assertIsNone(check(m, m, {x: x for x in vertices}))
                    e = self.failure(check, m, m, {0: y})
                    self.assertEqual((e.phase, e.code, e.vertex), (phase, "outside", 0))
                    self.assertIs(e.image, y)

    def test_assignment_before_name_before_fact(self):
        m = Model((0, 1, 2), {"E": {(0, 1), (0, 2)}}, {"z": 0, "a": 0})
        for proposal, code in [({0: 1, 2: []}, "missing"), ({0: 1, 1: [], 2: 2}, "outside")]:
            e = self.failure(witness.verify_homomorphism, m, m, proposal)
            self.assertEqual((e.code, e.vertex), (code, 1))
        e = self.failure(witness.verify_homomorphism, m, m, {2: 2, 1: 1, 0: 1})
        self.assertEqual((e.code, e.symbol, e.vertex, e.image, e.expected),
                         ("moved_name", "a", 0, 1, 0))

    def test_sort_and_reverse_inclusion(self):
        m = Model((0, 1, 2), {"R": {(0, 1)}, "S": {(1, 0)}})
        kinds = {0: "person", 1: "text", 2: "person"}
        fold = {0: 0, 1: 1, 2: 1}
        self.assertIsNone(witness.verify_homomorphism(m, m, fold))
        e = self.failure(witness.verify_homomorphism, m, m, fold, sorts=(kinds, kinds))
        self.assertEqual((e.code, e.vertex, e.image, e.expected, e.actual),
                         ("sort", 2, 1, "person", "text"))
        k = Model((0, 1), m.relations)
        sorts = kinds, {0: "person", 1: "text"}
        self.assertIsNone(witness.verify_retraction(m, k, fold | {2: 0}, sorts=sorts))
        e = self.failure(witness.verify_retraction, m, k, fold,
                         sorts=(kinds, {0: "text", 1: "text"}))
        self.assertEqual(e.code, "sort_signature")

    def test_first_fact_by_symbol_then_vertex_index(self):
        vertices = ("z", 0, "a")
        rows = {(0, "a"), ("z", 0), ("z", "z")}
        for keys in ("ZA", "AZ"):
            p = Model(vertices, {key: rows for key in keys})
            k = Model(vertices, {key: set() for key in keys})
            e = self.failure(witness.verify_homomorphism, p, k, {x: x for x in reversed(vertices)})
            self.assertEqual((e.phase, e.symbol, e.row), ("homomorphism", "A", ("z", "z")))

    def test_inclusion_and_fixed_point(self):
        m = Model((0, 1), {"P": set()})
        k = Model((0,), {"P": {()}})
        e = self.failure(witness.verify_retraction, m, k, {0: 0, 1: 0})
        self.assertEqual((e.phase, e.code, e.row, e.image), ("inclusion", "lost_tuple", (), ()))
        e = self.failure(witness.verify_retraction, m, m, {0: 1, 1: 0})
        self.assertEqual((e.phase, e.code, e.vertex, e.image, e.expected),
                         ("fixed_point", "not_fixed", 0, 1, 0))

    def test_unprintable_vertices(self):
        class Unprintable:
            def __repr__(self):
                raise RuntimeError("no representation")

        for x in (0, 10**4300, Unprintable()):
            singleton = Model((x,), {})
            self.assertIsNone(witness.verify_retraction(singleton, singleton, {x: x}))
            e = self.failure(witness.verify_homomorphism, singleton, singleton, {})
            self.assertEqual((e.phase, e.code), ("homomorphism", "missing"))
            self.assertIs(e.vertex, x)
            if x == 0:
                self.assertEqual(str(e), "missing image for 0")
            elif isinstance(x, Unprintable):
                self.assertIn("missing", str(e))

            m = Model((x, 1, 2), {"E": {(x, 1), (x, 2)}}, {"z": x, "a": x})
            kinds = {x: "P", 1: "T", 2: "T"}
            move = {x: 1, 1: 1, 2: 2}
            for code, mapping, sorts in [
                ("sort", move, (kinds, kinds)),
                ("moved_name", move, None),
                ("lost_tuple", {x: x, 1: x, 2: x}, None),
            ]:
                e = self.failure(witness.verify_homomorphism, m, m, mapping, sorts=sorts)
                self.assertEqual((e.phase, e.code), ("homomorphism", code))
                if code == "lost_tuple":
                    self.assertEqual((e.symbol, e.row, e.image), ("E", (x, 1), (x, x)))
                    if x == 0:
                        self.assertEqual(str(e), "E(0, 1) maps to absent E(0, 0)")
                else:
                    self.assertIs(e.vertex, x)
                    self.assertEqual(e.image, 1)
