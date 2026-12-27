"""Gregory of Nazianzus, Oration 28 §§14, 28, 30 (Mason, 1899), oration-28.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices collapse
whitespace and omit notes and deletions. Queries fold accents and case
and may omit line-end hyphens.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class Oration28TokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("join_line_breaks", inspect.signature(patristics.concordance).parameters)

    def search(self, term, **options):
        return patristics.concordance(term, edition="oration-28", whole_words=True, **options)

    def test_section_30_word_and_phrase(self):
        sections = patristics.read_edition("oration-28")[2]
        self.assertEqual(self.search("προσληψισ"), {"hits": [], "truncated": False})
        result = self.search("προσληψισ", reference="30", join_line_breaks=True,
                             include_tokens=True, limit=1, width=12)
        self.assertFalse(result["truncated"])
        hit, = result["hits"]
        self.assertEqual((hit["reference"], hit["start"], hit["end"], hit["form"]),
                         ("30", 574, 586, "πρόσλη- ψίς"))
        self.assertEqual(hit["context"], sections["30"][574:586])
        self.assertEqual(hit["tokens"], [dict(start=574, end=586, form=hit["form"])])
        with self.assertRaisesRegex(ValueError, "width 12"):
            self.search("προσληψισ", join_line_breaks=True, width=11)

        split, = self.search("προσλη ψισ τε και")["hits"]
        joined, = self.search("προσληψισ τε και", join_line_breaks=True)["hits"]
        self.assertEqual(joined, split)
        self.assertEqual(joined["form"], sections["30"][574:593])
        self.assertEqual(patristics.read_edition("oration-28")[2], sections)

    def test_joined_hit_between_unsplit_hits(self):
        sections = patristics.read_edition("oration-28")[2]
        default = self.search("δυναστειαν")
        result = self.search("δυναστειαν", join_line_breaks=True, limit=3)
        hits = result["hits"]
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"], h["form"]) for h in hits], [
            ("14", 721, 731, "δυναστείαν"),
            ("28", 793, 805, "δυνα- στείαν"),
            ("30", 1074, 1084, "δυναστείαν"),
        ])
        for h in hits:
            self.assertEqual(h["form"], sections[h["reference"]][h["start"]:h["end"]])
        self.assertEqual(default, {"hits": [hits[0], hits[2]], "truncated": False})
        self.assertEqual(self.search("δυναστειαν", join_line_breaks=True, limit=2),
                         {"hits": hits[:2], "truncated": True})

    def test_only_source_line_break_licenses_join(self):
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>α β α-β α- β</p></div>
            <div n="2"><p>α-
            β α-</p><p>β α-</p></div>
            <div n="3"><p>β</p></div>
        </div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            sections = patristics.read_edition("oration-28")[2]
            self.assertEqual(sections["1"][-4:], sections["2"][:4])
            hit, = self.search("αβ", join_line_breaks=True)["hits"]
            self.assertEqual((hit["reference"], hit["start"], hit["end"], hit["form"]),
                             ("2", 0, 4, "α- β"))
