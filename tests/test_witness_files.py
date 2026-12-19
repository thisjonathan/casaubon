"""Check supplied projections against the bundled boards."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import witness


class WitnessFileTests(unittest.TestCase):
    title = "Immediate, named"

    def setUp(self):
        self.assertTrue(hasattr(witness, "verify_json"))
        # Four fixed vertices, two forced folds and three isolated cells.
        # Send the isolated (a,c) to (c,c), unlike the default search.
        aa, ab, ac, ba, bb, bc, ca, cb, cc = [(x, y) for x in "abc" for y in "abc"]
        self.proposal = {aa: aa, ab: ab, ac: cc, ba: aa, bb: bb, bc: cc,
                         ca: aa, cb: bb, cc: cc}

    def test_default_maps_and_alternative(self):
        cases = list(witness.certificates())
        self.assertEqual(len(cases), 17)
        for title, _, _, mapping in cases:
            with self.subTest(title=title):
                data = json.dumps(list(mapping.items()))
                self.assertIsNone(witness.verify_json(title, data))
        self.assertNotEqual(self.proposal, cases[1][3])
        data = json.dumps(list(reversed(self.proposal.items())))
        self.assertIsNone(witness.verify_json(self.title, data))
        with self.assertRaisesRegex(ValueError, "unknown comparison"):
            witness.verify_json("Immediate alignment", data)

    def test_malformed_or_duplicate(self):
        rows = list(self.proposal.items())
        for data in ["[", "{}", "null", "[[]]", '[["aa","aa"]]',
                     '[[["a","a"],["a",false]]]', '[[["a"],["a","a"]]]',
                     json.dumps(rows + rows[:1]), "[" * 2000 + "]" * 2000]:
            with self.subTest(data=data[:50]), self.assertRaises(ValueError):
                witness.verify_json(self.title, data)

    def test_assignment_and_exact_edge_failures(self):
        aa, ac, cb = ("a", "a"), ("a", "c"), ("c", "b")
        del self.proposal[ac]
        for change, code, vertex in [
            ({}, "missing", ac), ({ac: ac}, "outside", ac),
            ({ac: aa, ("a", "d"): aa}, "extra", ("a", "d")),
            ({ac: aa, aa: ("b", "b")}, "moved_name", aa),
            ({ac: aa, cb: aa}, "lost_tuple", None),
        ]:
            with self.subTest(code=code):
                data = json.dumps(list((self.proposal | change).items()))
                with self.assertRaises(witness.WitnessError) as caught:
                    witness.verify_json(self.title, data)
                error = caught.exception
                self.assertEqual((error.phase, error.code, error.vertex),
                                 ("projection", code, vertex))
                if code == "lost_tuple":
                    self.assertEqual((error.symbol, error.row, error.image),
                                     ("E", (aa, cb), (aa, aa)))

    def test_isolated_for_edges_but_not_apartness(self):
        aa, ac, ba = ("a", "a"), ("a", "c"), ("b", "a")
        mapping = {v: v for v in self.proposal}
        mapping[ac] = aa
        with self.assertRaises(witness.WitnessError) as caught:
            witness.verify_json("Immediate, Apart", json.dumps(list(mapping.items())))
        error = caught.exception
        self.assertEqual((error.code, error.symbol, error.row, error.image),
                         ("lost_tuple", "Apart", (ac, ba), (aa, ba)))

    def test_repeated_check_rejected_before_open(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "proposal.json"
            path.write_text(json.dumps(list(self.proposal.items())), encoding="utf-8")
            for first in (path.with_name("missing.json"), path):
                with self.subTest(first=first.name):
                    args = ["--check", self.title, str(first), "--check", self.title, str(path)]
                    output, errors = StringIO(), StringIO()
                    with (
                        patch("builtins.open", wraps=open) as opened,
                        redirect_stdout(output), redirect_stderr(errors),
                        self.assertRaises(SystemExit) as caught,
                    ):
                        witness.main(args)
                    self.assertEqual(caught.exception.code, 2)
                    self.assertIn("--check may be specified only once", errors.getvalue())
                    self.assertEqual(output.getvalue(), "")
                    opened.assert_not_called()

    def test_file_command(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "proposal.json"
            args = ["--check", self.title, str(path)]
            data = json.dumps(list(self.proposal.items()))
            path.write_text(data.ljust(65536), encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                witness.main(args)
            self.assertIn(self.title + " | retraction verified", output.getvalue())
            for data, message in [(b"[]", "missing"), (b"\xff", "utf-8"),
                                  (b" " * 65537, "65536")]:
                path.write_bytes(data)
                errors = StringIO()
                with redirect_stderr(errors), self.assertRaises(SystemExit) as caught:
                    witness.main(args)
                self.assertEqual(caught.exception.code, 2)
                self.assertIn(message, errors.getvalue())
