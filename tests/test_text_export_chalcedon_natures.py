"""Distinguish Chalcedon's TEI document key from a catalog collection."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog
from casaubon.registry import ROOT


TEI = {"": "http://www.tei-c.org/ns/1.0"}
ID = "{http://www.w3.org/XML/1998/namespace}id"


class ChalcedonExportTests(unittest.TestCase):
    def export(self, key, *options):
        return subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.tei", "--document", key, *options],
            cwd=ROOT, capture_output=True)

    def test_seven_selects_a_collection_only_in_catalog(self):
        rows = catalog.load()
        for language in (None, "grc"):
            with self.subTest(language=language), TemporaryDirectory() as directory:
                matches = catalog.search(rows, document="seven", language=language)
                documents = {row.document for row in matches}
                self.assertIn("451", documents)
                self.assertGreater(len(documents), 1)

                options = ("--language", language) if language else ()
                path = Path(directory) / "selection.xml"
                result = self.export("seven", *options, "--output", path)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(result.stdout, b"")
                self.assertFalse(path.exists())
                self.assertIn(b"unknown document 'seven'", result.stderr)

    def test_invalid_document_writes_no_xml_to_stdout(self):
        for key, options in (("seven", ()), ("seven", ("--language", "grc")),
                             ("missing", ())):
            with self.subTest(key=key, options=options):
                result = self.export(key, *options)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertEqual(result.stdout, b"")
                self.assertIn(f"unknown document {key!r}".encode(), result.stderr)

    def test_451_exports_the_four_adverbs_in_order(self):
        result = self.export("451")
        self.assertEqual(result.returncode, 0, result.stderr)
        root = ET.fromstring(result.stdout)
        passages = root.findall("text/body/div", TEI)
        self.assertEqual([p.get(ID) for p in passages], ["chalcedon-natures"])
        self.assertEqual(passages[0].get("corresp"), "#doc.451")
        codes = passages[0].findall("p/note[@type='grant']/code", TEI)
        self.assertEqual([code.text for code in codes], [
            "count(natures,two)", "!fusion", "!changed", "!divided", "!separated",
        ])
        records = root.findall("text/back/div/listBibl/bibl", TEI)
        self.assertEqual([record.get(ID) for record in records], ["doc.451"])
