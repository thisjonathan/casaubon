"""Check TEI selection boundaries and registry metadata round-trips."""

from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from io import BytesIO, StringIO, TextIOWrapper
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import catalog, registry, tei


class PassageSelectionTests(unittest.TestCase):
    def test_render_rejects_empty_selections(self):
        filtered = catalog.search(catalog.load(), document="Tert25", language="grc")
        for name, rows in (("filtered", filtered), ("list", []), ("iterator", iter(()))):
            with self.subTest(selection=name):
                with self.assertRaisesRegex(ValueError, "empty.*body"):
                    tei.render(rows)

    def test_parse_rejects_empty_body(self):
        data = b'<TEI xmlns="http://www.tei-c.org/ns/1.0"><text><body /></text></TEI>'
        with self.assertRaisesRegex(ValueError, "nonempty text/body"):
            tei.parse(data)

    def test_render_one_shot_selection(self):
        rows = catalog.load()
        expected = tuple(row for row in rows if row.document == "325")
        data = tei.render(catalog.search(rows, document="325"))
        self.assertEqual(data, tei.render(expected))
        self.assertEqual(tei.parse(data), expected)


class RegistryXMLTests(unittest.TestCase):
    def setUp(self):
        self.rows = (next(row for row in catalog.load() if row.id == "nicaea-son"),)
        self.doc = registry.DOCS["325"]

    def modified(self, field, suffix):
        if field == "locator":
            claims = self.doc.claims.copy()
            claims["!created(word)"] += suffix
            doc = replace(self.doc, claims=claims)
        else:
            doc = replace(self.doc, **{field: getattr(self.doc, field) + suffix})
        return patch.dict(registry.DOCS, {"325": doc})

    def test_forbidden_registry_characters(self):
        for field in ("title", "locator", "url"):
            for char in ("\ufffe",) if field == "url" else ("\0", "\x01"):
                with self.subTest(field=field, char=char), self.modified(field, char):
                    with self.assertRaisesRegex(ValueError, f"325.*{field}.*U\\+{ord(char):04X}"):
                        tei.render(self.rows)

    def test_registry_line_endings(self):
        for field, path, original in (
            ("title", ".//{*}bibl[@n='325']/{*}title", self.doc.title),
            ("locator", ".//{*}seg", self.doc.claims["!created(word)"]),
        ):
            for ending in ("\r", "\r\n"):
                with self.subTest(field=field, ending=ending), self.modified(field, ending):
                    data = tei.render(self.rows)
                    self.assertEqual(ET.fromstring(data).findtext(path), original + ending)
                    self.assertEqual(tei.parse(data), self.rows)
                    altered = data.replace(b"&#13;", b"\n", 1)
                    with self.assertRaisesRegex(ValueError, "title|seg"):
                        tei.parse(altered)

    def test_invalid_title_stops_cli_before_output(self):
        with TemporaryDirectory() as folder, self.modified("title", "\0"):
            path = Path(folder) / "catalog.xml"
            for args in ([], ["--output", str(path)]):
                with self.subTest(args=args), TextIOWrapper(BytesIO()) as stdout:
                    stderr = StringIO()
                    with redirect_stdout(stdout), redirect_stderr(stderr):
                        with self.assertRaises(SystemExit) as failure:
                            tei.main(args)
                    self.assertEqual(failure.exception.code, 2)
                    self.assertIn("325", stderr.getvalue())
                    self.assertEqual(stdout.buffer.getvalue(), b"")
                    self.assertFalse(path.exists())
