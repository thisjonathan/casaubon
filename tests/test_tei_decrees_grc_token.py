"""De decretis, decrees-grc §§1.1–1.5 (Loeschke and Heinemann, 1918).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices collapse
whitespace and omit notes. Queries fold accents and omit line markers.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class DecreesGreekTokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("join_line_breaks", inspect.signature(patristics.concordance).parameters)

    def search(self, term, **options):
        return patristics.concordance(term, edition="decrees-grc", whole_words=True, **options)

    def test_divided_and_intact_word_in_reading_order(self):
        sections = patristics.read_edition("decrees-grc")[2]
        term = "αθανασιασ"
        options = dict(join_line_breaks=True, include_tokens=True, width=12)
        result = self.search(term, limit=2, **options)
        hits = result["hits"]
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in hits],
                         [("1.2", 67, 79), ("1.5", 450, 459)])
        self.assertFalse(result["truncated"])
        self.assertEqual(hits[0]["form"], "ἀθανα- >σίας")
        self.assertEqual(hits[0]["context"], hits[0]["form"])
        for hit in hits:
            start, end = hit["start"], hit["end"]
            self.assertEqual(hit["form"], sections[hit["reference"]][start:end])
            self.assertEqual(hit["tokens"], [dict(start=start, end=end, form=hit["form"])])
        self.assertEqual(self.search(term, width=12, include_tokens=True),
                         {"hits": hits[1:], "truncated": False})
        self.assertEqual(self.search(term, limit=1, **options),
                         {"hits": hits[:1], "truncated": True})
        with self.assertRaisesRegex(ValueError, "width 12"):
            self.search(term, join_line_breaks=True, width=11)
        self.assertEqual(patristics.read_edition("decrees-grc")[2], sections)

    def test_fragment_at_numbered_line_break(self):
        section = dict(reference="1.3")
        fragment = self.search("προς", **section)["hits"]
        self.assertEqual([(h["start"], h["end"]) for h in fragment], [(137, 142)])
        self.assertEqual(self.search("προσταγμα", **section)["hits"], [])
        joined = self.search("προσταγμα", join_line_breaks=True, width=13, **section)
        self.assertEqual([(h["start"], h["end"], h["form"]) for h in joined["hits"]],
                         [(137, 150, "πρόσ- >ταγμα")])
        self.assertEqual(self.search("προς", join_line_breaks=True, **section)["hits"], [])

    def test_reading_boundaries(self):
        joined = dict(join_line_breaks=True)
        self.assertEqual(self.search("Nachr", reference="1.1", **joined)["hits"], [])
        self.assertEqual(self.search("ο του", reference="1.2", **joined)["hits"][0]["form"],
                         "ὁ >τοῦ")
        self.assertEqual(self.search("οτου", reference="1.2", **joined)["hits"], [])
        self.assertEqual(self.search("πασχει το", reference="1.4")["hits"][0]["form"],
                         "πάσχει\n>τὸ")
        self.assertEqual(self.search("πασχει το", reference="1.4", **joined)["hits"], [])
        self.assertEqual(self.search("ουν εστι", **joined)["hits"], [])

    def test_same_visible_separator_requires_source_break(self):
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>α- &gt;β α-
            &gt;β α-<lb/> &gt;<note>γ</note>β α-
            &gt;<del>γ</del>β α-
            ,β</p></div>
        </div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            hits = self.search("αβ", join_line_breaks=True)["hits"]
            self.assertEqual([(h["start"], h["form"]) for h in hits], [(6, "α- >β")])
            separate = self.search("α β", join_line_breaks=True)["hits"]
            self.assertEqual([h["start"] for h in separate], [0, 12, 18, 24])

    def test_internal_hyphen_and_paragraph_end_are_not_line_breaks(self):
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>α-β α-<lb/>β α-</p><p>&gt;β</p></div>
        </div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            self.assertEqual([h["start"] for h in self.search("α β")["hits"]], [0, 4, 8])
            joined = self.search("αβ", join_line_breaks=True)["hits"]
            self.assertEqual([(h["start"], h["form"]) for h in joined], [(4, "α-β")])
            separate = self.search("α β", join_line_breaks=True)["hits"]
            self.assertEqual([h["start"] for h in separate], [0])
