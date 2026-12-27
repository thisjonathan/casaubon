"""Gregory of Nazianzus, Oration 29 §§8, 17 (Mason, 1899), oration-29.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit
notes and deletions and collapse whitespace. Queries omit accents and
line-end hyphens.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class Oration29TokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("join_line_breaks", inspect.signature(patristics.concordance).parameters)

    def search(self, term, **options):
        return patristics.concordance(term, edition="oration-29", whole_words=True, **options)

    def test_section_17_preposition_and_prefix(self):
        default = self.search("προς", reference="17")
        self.assertEqual([(h["start"], h["end"]) for h in default["hits"]],
                         [(208, 212), (1008, 1012)])
        self.assertEqual(self.search("προς", reference="17", join_line_breaks=True, limit=1),
                         {"hits": default["hits"][:1], "truncated": False})

        term = "προσγενομενον"
        self.assertEqual(self.search(term, reference="17"), {"hits": [], "truncated": False})
        reading = patristics.read_edition("oration-29")[2]["17"]
        hit, = self.search(term, reference="17", join_line_breaks=True,
                           include_tokens=True, width=15)["hits"]
        self.assertEqual((hit["start"], hit["end"], hit["form"]),
                         (1008, 1023, "προσ- γενόμενον"))
        self.assertEqual(hit["tokens"], [dict(start=1008, end=1023, form=reading[1008:1023])])
        self.assertEqual(hit["context"], reading[1008:1023])
        with self.assertRaisesRegex(ValueError, "width 15"):
            self.search(term, reference="17", join_line_breaks=True, width=14)
        self.assertEqual(patristics.read_edition("oration-29")[2]["17"], reading)

    def test_section_8_plain_newline_between_intact_hits(self):
        result = self.search("γεννησις", reference="8", join_line_breaks=True, limit=3)
        hits = result["hits"]
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["start"], h["end"], h["form"]) for h in hits], [
            (39, 47, "γέννησις"),
            (840, 851, "γέν- νησις"),
            (1318, 1326, "γέννησις"),
        ])
        self.assertEqual(self.search("γεννησις", reference="8"),
                         {"hits": [hits[0], hits[2]], "truncated": False})
        self.assertEqual(self.search("γεννησις", reference="8", join_line_breaks=True, limit=2),
                         {"hits": hits[:2], "truncated": True})

    def test_lb_without_newline_and_identical_reader_separators(self):
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>α-β α-<lb/>β α- β α-<lb/> β</p></div>
            <div n="2"><p>α-<note>αβ</note><lb/>β α-<lb/><del>αβ</del>β</p></div>
            <div n="3"><p>α-<lb/></p><p>β γ-<lb/></p></div>
            <div n="4"><p>δ</p></div>
        </div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            hits = self.search("αβ", join_line_breaks=True)["hits"]
            self.assertEqual([(h["reference"], h["start"], h["form"]) for h in hits],
                             [("1", 4, "α-β"), ("1", 13, "α- β")])
            separate = self.search("α β", reference="1", join_line_breaks=True)["hits"]
            self.assertEqual([h["start"] for h in separate], [0, 8])
            self.assertEqual(self.search("α β", reference="3", join_line_breaks=True)["hits"], [])
            for term in ("γ δ", "γδ"):
                self.assertEqual(self.search(term, join_line_breaks=True)["hits"], [])
