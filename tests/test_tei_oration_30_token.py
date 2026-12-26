"""Gregory of Nazianzus, Oration 30 §§2, 6, 11, 21 (Mason, 1899), oration-30.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit
notes and deletions and collapse whitespace. Queries omit accents and
line-end hyphens.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class Oration30TokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("join_line_breaks", inspect.signature(patristics.concordance).parameters)

    def search(self, term, **options):
        return patristics.concordance(term, edition="oration-30", whole_words=True, **options)

    def test_repetition_in_reader_order(self):
        term = "χρισις γαρ αυτη της ανθρωποτητος"
        sections = patristics.read_edition("oration-30")[2]
        default = self.search(term)
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in default["hits"]],
                         [("21", 697, 729)])
        result = self.search(term, join_line_breaks=True, limit=2)
        hits = result["hits"]
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"], h["form"]) for h in hits],
                         [("2", 1301, 1337, sections["2"][1301:1337]),
                          ("21", 697, 729, sections["21"][697:729])])
        self.assertEqual(default, {"hits": hits[1:], "truncated": False})
        self.assertEqual(self.search(term, join_line_breaks=True, limit=1),
                         {"hits": hits[:1], "truncated": True})

    def test_section_2_original_word_width(self):
        term = "ανθρωποτητος"
        default = self.search(term, reference="2")
        self.assertEqual([(h["start"], h["end"]) for h in default["hits"]], [(844, 856)])
        hits = self.search(term, reference="2", join_line_breaks=True,
                           width=16, include_tokens=True)["hits"]
        self.assertEqual([(h["start"], h["end"]) for h in hits], [(844, 856), (1321, 1337)])
        section = patristics.read_edition("oration-30")[2]["2"]
        self.assertEqual([h["form"] for h in hits], [section[844:856], section[1321:1337]])
        self.assertEqual(default["hits"][0]["form"], section[844:856])
        form = "α\u0313νθρωπο\u0301- τητος"
        self.assertEqual(hits[1]["form"], form)
        self.assertEqual(hits[1]["context"], form)
        self.assertEqual(hits[1]["tokens"], [dict(start=1321, end=1337, form=form)])
        with self.assertRaisesRegex(ValueError, "width 16"):
            self.search(term, reference="2", join_line_breaks=True, width=15)

    def test_five_physical_wraps(self):
        sections = patristics.read_edition("oration-30")[2]
        for ref, start, end, term in (
            ("2", 518, 532, "διακελευεται"),
            ("2", 1321, 1337, "ανθρωποτητος"),
            ("6", 1289, 1305, "καταληφθειημεν"),
            ("11", 855, 873, "χειραγωγουμενους"),
            ("11", 1564, 1579, "οικειοτερον"),
        ):
            with self.subTest(reference=ref, term=term):
                form = sections[ref][start:end]
                self.assertIn("- ", form)
                default = self.search(term, reference=ref)["hits"]
                self.assertNotIn((start, end), [(h["start"], h["end"]) for h in default])
                hits = self.search(term, reference=ref, join_line_breaks=True,
                                   include_tokens=True)["hits"]
                self.assertEqual([h["tokens"] for h in hits if h["start"] == start],
                                 [[dict(start=start, end=end, form=form)]])

    def test_source_boundary_and_notes(self):
        self.assertTrue(patristics.lookup_notes("oration-30", "κτιζειν")["hits"])
        self.assertEqual(self.search("κτιζειν", join_line_breaks=True)["hits"], [])
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>α-\nβ</p></div>
            <div n="2"><p>α- β</p></div>
            <div n="3"><p>α-<note>αβ</note>\nβ</p></div>
            <div n="4"><p>α-<lb/></p><p>β</p></div>
        </div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            sections = patristics.read_edition("oration-30")[2]
            self.assertEqual([sections[ref] for ref in ("1", "2", "3")], ["α- β"] * 3)
            hits = self.search("αβ", join_line_breaks=True)["hits"]
            self.assertEqual([(h["reference"], h["form"]) for h in hits], [("1", "α- β")])
            separate = self.search("α β", reference="2", join_line_breaks=True)
            self.assertEqual(separate, self.search("α β", reference="2"))
            self.assertEqual([h["form"] for h in separate["hits"]], ["α- β"])
            self.assertEqual(self.search("α β", reference="4", join_line_breaks=True)["hits"], [])
