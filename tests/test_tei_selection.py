"""Exercise export filters against the catalog and the emitted XML links."""

from contextlib import redirect_stderr, redirect_stdout
from io import BytesIO, StringIO, TextIOWrapper
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import catalog, tei


class SelectionTests(unittest.TestCase):
    def run_cli(self, *args):
        errors = StringIO()
        with TextIOWrapper(BytesIO(), encoding="utf-8") as output:
            with redirect_stdout(output), redirect_stderr(errors):
                try:
                    tei.main(args)
                    status = 0
                except SystemExit as error:
                    status = error.code
            output.flush()
            return status, output.buffer.getvalue(), errors.getvalue()

    def test_selected_rows_and_references(self):
        rows = catalog.load()
        for args, expected in (
            ((), rows),
            (("--document", "325"), tuple(p for p in rows if p.document == "325")),
            (("--language", "la"), tuple(p for p in rows if p.language == "la")),
            (("--unlinked", "--language", "grc"),
             tuple(p for p in rows if p.document is None and p.language == "grc")),
        ):
            with self.subTest(args=args):
                status, data, errors = self.run_cli(*args)
                self.assertEqual(status, 0, errors)
                self.assertEqual(data, tei.render(expected))
                self.assertEqual(tei.parse(data), expected)
                root = ET.fromstring(data)
                key = "{http://www.w3.org/XML/1998/namespace}id"
                ids = [node.get(key) for node in root.iter() if key in node.attrib]
                self.assertEqual(len(ids), len(set(ids)))
                targets = {"#" + ident for ident in ids}
                for node in root.iter():
                    for attr in ("corresp", "resp"):
                        if attr in node.attrib:
                            self.assertIn(node.get(attr), targets)
                docs = list(dict.fromkeys(p.document for p in expected if p.document))
                records = root.findall(".//{*}listBibl/{*}bibl")
                self.assertEqual([record.get("n") for record in records], docs)
                if not docs:
                    self.assertIsNone(root.find(".//{*}back"))
                    self.assertIsNone(root.find(".//*[@corresp]"))
                    self.assertIsNone(root.find(".//{*}note[@type='grant']"))

    def test_intersection_and_inspection(self):
        with TemporaryDirectory() as folder:
            path = str(Path(folder) / "latin.xml")
            result = self.run_cli("--document", "325", "--language", "la", "--output", path)
            self.assertEqual(result, (0, b"", ""))
            self.assertEqual(self.run_cli("--output", path)[:2], (2, b""))
            status, data, errors = self.run_cli("--inspect", path, "--compare-catalog")
            self.assertEqual(status, 0, errors)
            latin = next(p for p in catalog.load() if p.id == "nicaea-latin")
            self.assertEqual(data.decode(), catalog.format_passage(latin) + "\n\n")
            self.assertEqual(self.run_cli("--inspect", path, "--language", "la")[:2], (2, b""))

    def test_repeated_inspect_rejected_before_reading(self):
        with TemporaryDirectory() as folder:
            valid = Path(folder) / "valid.xml"
            latin = next(p for p in catalog.load() if p.id == "nicaea-latin")
            valid.write_bytes(tei.render((latin,)))
            for options in ((), ("--compare-catalog",)):
                for first in (Path(folder) / "missing.xml", valid):
                    with self.subTest(first=first, options=options):
                        with patch.object(Path, "read_bytes", autospec=True,
                                          side_effect=Path.read_bytes) as read:
                            status, data, errors = self.run_cli(
                                "--inspect", str(first), "--inspect", str(valid), *options)
                        self.assertEqual(status, 2)
                        self.assertEqual(data, b"")
                        self.assertIn("--inspect may only be specified once", errors)
                        read.assert_not_called()
                self.assertEqual(self.run_cli("--inspect", str(valid), *options),
                                 (0, (catalog.format_passage(latin) + "\n\n").encode(), ""))

    def test_repeated_output_creates_neither_file(self):
        for destination in ("second.xml", "first.xml"):
            with self.subTest(destination=destination), TemporaryDirectory() as folder:
                first = Path(folder) / "first.xml"
                second = Path(folder) / destination
                status, data, errors = self.run_cli(
                    "--output", str(first), "--output", str(second),
                    "--document", "325", "--language", "la")
                self.assertEqual((status, data), (2, b""))
                self.assertFalse(first.exists())
                self.assertFalse(second.exists())
                self.assertIn("--output may only be specified once", errors)

    def test_repeated_filters_write_nothing(self):
        for args in (
            ("--document", "missing", "--document", "325", "--language", "la"),
            ("--language", "grc", "--language", "la", "--document", "325"),
            ("--document", "325", "--document=325"),
            ("--language", "la", "--language=la"),
        ):
            with TemporaryDirectory() as folder:
                path = Path(folder) / "selection.xml"
                for output in ((), ("--output", str(path))):
                    with self.subTest(args=args, output=output):
                        status, data, errors = self.run_cli(*args, *output)
                        self.assertEqual(status, 2)
                        self.assertEqual(data, b"")
                        self.assertFalse(path.exists())
                        self.assertIn(f"{args[0]} may only be specified once", errors)

    def test_catalog_selectors_rejected_before_search(self):
        languages = ((), ("--language", "grc"), ("--language", "la"))
        for key, joined, language in product(("seven", "none"), (False, True), languages):
            document = (f"--document={key}",) if joined else ("--document", key)
            with TemporaryDirectory() as folder:
                path = Path(folder) / "selection.xml"
                for output in ((), ("--output", str(path))):
                    args = document + language + output
                    with self.subTest(args=args):
                        with patch.object(catalog, "search", wraps=catalog.search) as search:
                            status, data, errors = self.run_cli(*args)
                        self.assertEqual(status, 2)
                        self.assertIn(f"unknown document {key!r}", errors)
                        self.assertEqual(data, b"")
                        self.assertFalse(path.exists())
                        search.assert_not_called()

        latin = next(p for p in catalog.load() if p.id == "nicaea-latin")
        self.assertEqual(self.run_cli("--document", "325", "--language", "la"),
                         (0, tei.render((latin,)), ""))

    def test_empty_or_invalid_selection_writes_nothing(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "empty.xml"
            for args, message in (
                (("--document", "Tert25", "--language", "grc"), "no matching passages"),
                (("--document", "missing"), "unknown document"),
                (("--language", "en"), "invalid choice"),
                (("--document", "325", "--unlinked"), "not allowed"),
            ):
                with self.subTest(args=args):
                    status, data, errors = self.run_cli(*args, "--output", str(path))
                    self.assertEqual((status, data), (2, b""))
                    self.assertIn(message, errors)
                    self.assertFalse(path.exists())
