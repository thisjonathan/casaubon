"""Direct grant links in Gregory's Letter 101 and their TEI diagnostics."""

from dataclasses import replace
from hashlib import sha256
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, tei


class GregoryPassionExportTests(unittest.TestCase):
    def setUp(self):
        rows = {row.id: row for row in catalog.load()}
        self.assertIn("gregory-passion", rows)
        self.row = rows["gregory-passion"]
        self.assertEqual(self.row.document, "Gregory101")
        self.assertEqual(self.row.grants, ("suffered(word,human)", "!suffered(word,divine)"))

    def test_invalid_links_identify_passage_and_cause(self):
        for row, cause in (
            (replace(self.row, document=None, grants=("suffered(word,human)",)),
             "is unlinked but has grant 'suffered(word,human)'"),
            (replace(self.row, document="Missing", grants=()),
             "links to unknown document 'Missing'"),
            (replace(self.row, grants=("suffered(word,divine)",)),
             "'suffered(word,divine)' is not a direct grant of Gregory101"),
        ):
            with self.subTest(cause=cause):
                with self.assertRaises((ValueError, AttributeError, KeyError)) as caught:
                    tei.render((row,))
                self.assertIsInstance(caught.exception, ValueError)
                self.assertIn(row.id, str(caught.exception))
                self.assertIn(cause, str(caught.exception))

    def test_valid_exports_preserve_bytes_and_passages(self):
        # SHA-256 of the three singleton exports before link validation.
        for row, digest in (
            (self.row, "87c3077fa4e904ec0e9f92dd7aac2581ddaf7e242e5943911f351ebc60c31eb5"),
            (replace(self.row, grants=()),
             "93a50087a6afc225e33ba3d5456d5101c7233039cf6248308f433ba3016ed4a9"),
            (replace(self.row, document=None, grants=()),
             "caa87d94148f8d91b056c2b879e2e661de96ce1be0ca3b31eedf2e0c02b3266e"),
        ):
            with self.subTest(document=row.document, grants=row.grants):
                data = tei.render((row,))
                self.assertEqual(sha256(data).hexdigest(), digest)
                self.assertEqual(tei.parse(data), (row,))

    def test_shared_bibliography_with_and_without_passion_grants(self):
        healing = next(row for row in catalog.load() if row.id == "gregory-healing")
        for passion, digest in (
            (self.row, "423c2f7792309f22efd12dbf1342b357d86d6e40b9c27464f6b01170349eff6d"),
            (replace(self.row, grants=()),
             "4f13bb73e9dce58e50dc1b910f8ed5ad1cd4f1a7abb0ee3e96009cafd46c6c6c"),
        ):
            with self.subTest(grants=passion.grants):
                rows = (passion, healing)
                data = tei.render(iter(rows))
                self.assertEqual(sha256(data).hexdigest(), digest)
                self.assertEqual(tei.parse(data), rows)
                root = ET.fromstring(data)
                ns = {"": "http://www.tei-c.org/ns/1.0"}
                entries = root.findall("text/body/div", ns)
                records = root.findall("text/back/div/listBibl/bibl", ns)
                self.assertEqual([entry.get("corresp") for entry in entries],
                                 ["#doc.Gregory101", "#doc.Gregory101"])
                self.assertEqual([record.get("{http://www.w3.org/XML/1998/namespace}id")
                                  for record in records], ["doc.Gregory101"])

    def test_repeated_denial(self):
        row = replace(self.row, grants=self.row.grants[1:] * 2)
        with self.assertRaises(ValueError) as caught:
            tei.render((row,))
        self.assertEqual(str(caught.exception),
                         "TEI — passage 'gregory-passion' has repeated grant '!suffered(word,divine)'")

    def test_registered_alternative_differs_from_catalog(self):
        row = replace(self.row, grants=("suffered(word,human)", "theotokos(mary)"))
        recovered = tei.parse(tei.render((row,)))
        self.assertEqual(recovered, (row,))
        with self.assertRaisesRegex(ValueError, "^gregory-passion — changed fields: grants$"):
            tei._compare_catalog(recovered, (self.row,))
