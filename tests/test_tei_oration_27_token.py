"""Gregory of Nazianzus, Oration 27 §§5, 7–9 (Mason, 1899), oration-27.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit
notes and collapse whitespace. Queries omit accents and line-end hyphens.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg007/tlg2022.tlg007.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class Oration27TokenTests(unittest.TestCase):
    def search(self, term, **options):
        self.assertIn("join_line_breaks", inspect.signature(patristics.concordance).parameters)
        return patristics.concordance(term, edition="oration-27", whole_words=True,
                                     join_line_breaks=True, **options)

    def test_original_slices_and_tokens(self):
        sections = patristics.read_edition("oration-27")[2]
        for query, ref, start, end, form in (
            ("κατασυρωμεθα", "5", 351, 365, "κατασυ- ρώμεθα"),
            ("θηρευουσι", "5", 839, 850, "θη- ρεύουσι"),
            ("ανδριαντα", "7", 206, 217, "ἀνδρι- ἄντα"),
            ("ανδριαντα τον θεολογον", "7", 206, 231, "ἀνδρι- ἄντα, τὸν θεόλογον"),
        ):
            with self.subTest(query=query):
                default = patristics.concordance(query, edition="oration-27", whole_words=True)
                self.assertEqual(default, {"hits": [], "truncated": False})
                result = self.search(query, limit=1, width=end - start, include_tokens=True)
                self.assertFalse(result["truncated"])
                hit, = result["hits"]
                self.assertEqual((hit["reference"], hit["start"], hit["end"], hit["form"]),
                                 (ref, start, end, form))
                self.assertEqual(hit["context"], sections[ref][start:end])
                spans = [(206, 217), (219, 222), (223, 231)] if end == 231 else [(start, end)]
                self.assertEqual(hit["tokens"], [
                    dict(start=a, end=b, form=sections[ref][a:b]) for a, b in spans])

    def test_suffix_and_bounds(self):
        default = patristics.concordance("τον θεολογον", edition="oration-27", whole_words=True)
        self.assertEqual(self.search("τον θεολογον"), default)
        self.assertEqual([(h["start"], h["end"], h["form"]) for h in default["hits"]],
                         [(219, 231, "τὸν θεόλογον")])
        with self.assertRaisesRegex(ValueError, "width 11"):
            self.search("ανδριαντα", width=10)
        self.assertTrue(self.search("και", reference="7", limit=1)["truncated"])
        with self.assertRaises(ValueError):
            self.search("και", limit=0)
        with self.assertRaises(ValueError):
            patristics.concordance("και", join_line_breaks=True)

    def test_boundaries_and_excluded_text(self):
        default = patristics.concordance("ἐκκαρπούμενος Ἀντιλέγεις", edition="oration-27",
                                         whole_words=True)
        self.assertEqual([h["form"] for h in default["hits"]], ["ἐκκαρπούμενος;\nἈντιλέγεις"])
        for query in ("ἐκκαρπούμενος Ἀντιλέγεις", "παρρησίαν Καίτοιγε", "πρότερον"):
            self.assertEqual(self.search(query)["hits"], [])
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>α-β α- β α-<note>κρυφον</note>
            β α-<del>γ</del>
            β a-
            b α-</p><p>β α-</p></div><div n="2"><p>β</p><p>δ-<lb/>ε</p></div></div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            for query in ("αβ", "κρυφον", "ab"):
                self.assertEqual(self.search(query)["hits"], [])
            joined, = self.search("δε")["hits"]
            self.assertEqual((joined["start"], joined["end"], joined["form"]), (2, 5, "δ-ε"))
