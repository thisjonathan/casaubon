"""A coherent document link can still disagree with the attribution of leo-cross."""

from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, tei
from casaubon.registry import ROOT


TEI = {"": "http://www.tei-c.org/ns/1.0"}
ID = "{http://www.w3.org/XML/1998/namespace}id"


class LeoCrossExportTests(unittest.TestCase):
    def setUp(self):
        rows = {row.id: row for row in catalog.load()}
        self.assertIn("leo-cross", rows)
        self.leo = rows["leo-cross"]
        self.assertEqual(self.leo.document, "Leo28")
        self.assertEqual(self.leo.grants, ("crucified(word,human)",))
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "leo.xml"

    def inspect_file(self, *options):
        return subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.tei", "--inspect", self.path, *options],
            cwd=ROOT, capture_output=True)

    def check_mapping(self, root, key, case, locator):
        mapping = f"sources/{case}/case.json"
        doc = json.loads((ROOT / mapping).read_text(encoding="utf-8"))["documents"][key]
        self.assertIn(self.leo.grants[0], doc["passages"][locator])
        records = root.findall("text/back/div/listBibl/bibl", TEI)
        self.assertEqual([record.get(ID) for record in records], ["doc." + key])
        record = records[0]
        self.assertEqual(record.get("n"), key)
        self.assertEqual(record.findtext("title", namespaces=TEI), doc["title"])
        self.assertEqual([ptr.get("target") for ptr in record.findall("ptr", TEI)],
                         [doc["url"]])
        self.assertEqual(record.findtext("note[@type='mapping']", namespaces=TEI), mapping)

    def test_document_reassignment_preserves_leo_citation(self):
        for key, case, locator in (
            ("Leo28", "04-ephesus", "Letter 28 to Flavian, V, opening paragraph"),
            ("Cyril12", "04-ephesus", "Twelve Anathemas, 12"),
            ("553", "06-one-nature", "Anathema 10"),
        ):
            with self.subTest(document=key):
                row = self.leo if key == "Leo28" else replace(self.leo, document=key)
                data = tei.render((row,))
                root = ET.fromstring(data)
                entries = root.findall("text/body/div", TEI)
                self.assertEqual([entry.get(ID) for entry in entries], ["leo-cross"])
                entry = entries[0]
                self.assertEqual(entry.get("corresp"), "#doc." + key)
                self.assertEqual(entry.findtext("p/cit/quote", namespaces=TEI), self.leo.excerpt)
                self.assertEqual(entry.findtext("p/cit/bibl/edition", namespaces=TEI),
                                 self.leo.edition)
                self.assertEqual(entry.findtext("p/cit/bibl/citedRange", namespaces=TEI),
                                 self.leo.locator)
                grants = entry.findall("p/note[@type='grant']", TEI)
                self.assertEqual(len(grants), 1)
                self.assertEqual(grants[0].findtext("code", namespaces=TEI), self.leo.grants[0])
                self.assertEqual(grants[0].findtext("seg[@type='locator']", namespaces=TEI),
                                 locator)
                self.check_mapping(root, key, case, locator)

                self.path.write_bytes(data)
                ordinary = self.inspect_file()
                self.assertEqual(ordinary.returncode, 0, ordinary.stderr)
                self.assertEqual(ordinary.stdout, (catalog.format_passage(row) + "\n\n").encode())
                strict = self.inspect_file("--compare-catalog")
                if key == "Leo28":
                    self.assertEqual(strict.returncode, 0, strict.stderr)
                    self.assertEqual(strict.stdout, ordinary.stdout)
                else:
                    self.assertEqual(strict.returncode, 2, strict.stderr)
                    self.assertEqual(strict.stdout, b"")
                    self.assertTrue(strict.stderr.decode().endswith(
                        f"{self.path} — leo-cross — changed fields: document\n"), strict.stderr)

    def test_pointer_only_edit_leaves_stale_leo_locator(self):
        data = tei.render((self.leo,))
        self.assertEqual(data.count(b"#doc.Leo28"), 1)
        stale = data.replace(b"#doc.Leo28", b"#doc.Cyril12")
        entry = ET.fromstring(stale).find("text/body/div", TEI)
        self.assertEqual(entry.get("corresp"), "#doc.Cyril12")
        self.assertEqual(entry.findtext("p/note[@type='grant']/seg", namespaces=TEI),
                         "Letter 28 to Flavian, V, opening paragraph")
        self.path.write_bytes(stale)
        result = self.inspect_file()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"Twelve Anathemas, 12", result.stderr)
