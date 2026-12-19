"""Check first-use order independently of the TEI reader's fresh export."""

import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, tei


class TeiBibliographyTests(unittest.TestCase):
    def test_documents_follow_first_use_in_selection(self):
        rows = {row.id: row for row in catalog.load()}
        greek = rows["nicaea-son"]
        latin = rows["nicaea-latin"]
        tertullian = rows["tertullian-unity"]
        ns = {"": "http://www.tei-c.org/ns/1.0"}

        for selection, expected in (
            ((tertullian, greek, latin), ["Tert25", "325"]),
            ((greek, tertullian, latin), ["325", "Tert25"]),
        ):
            with self.subTest(first=selection[0].id):
                root = ET.fromstring(tei.render(selection))
                records = root.findall("text/back/div/listBibl/bibl", ns)
                self.assertEqual([record.get("n") for record in records], expected)
