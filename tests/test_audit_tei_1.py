"""Grant formulas must be unique within each TEI passage."""

from dataclasses import replace
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, tei


class PassageGrantTests(unittest.TestCase):
    def setUp(self):
        self.rows = {p.id: p for p in catalog.load()}

    def test_repeated_grant(self):
        p = self.rows["tertullian-unity"]
        q = replace(p, grants=p.grants * 2)
        with self.assertRaisesRegex(ValueError, r"tertullian-unity.*repeated grant.*count\(essences,one\)"):
            tei.render(iter((q,)))

    def test_nonadjacent_repeated_grant(self):
        p = self.rows["nicaea-son"]
        q = replace(p, grants=p.grants + (p.grants[0],))
        with self.assertRaisesRegex(ValueError, r"nicaea-son.*repeated grant.*!created\(word\)"):
            tei.render(iter((q,)))

    def test_interleaved_shared_grants(self):
        rows = (self.rows["nicaea-latin"], self.rows["tertullian-unity"], self.rows["nicaea-son"])
        data = tei.render(iter(rows))
        self.assertEqual(tei.parse(data), rows)

        root = ET.fromstring(data)
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        records = root.findall("text/back/div/listBibl/bibl", ns)
        self.assertEqual([record.get("n") for record in records], ["325", "Tert25"])
        entries = root.findall("text/body/div[@corresp='#doc.325']", ns)
        self.assertEqual(len(entries), 2)
        for entry in entries:
            codes = entry.findall("p/note[@type='grant']/code", ns)
            self.assertEqual([code.text for code in codes],
                             ["!created(word)", "sameessence(word,father)"])
