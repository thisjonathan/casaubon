"""De decretis, decrees-lat §1.11 (Loeschke and Heinemann, 1918).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading omits the
footnote and collapses whitespace. The joined query omits the hyphen and space.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class DecreesLatinTokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("join_line_breaks", inspect.signature(patristics.concordance).parameters)

    def search(self, term, **options):
        return patristics.concordance(term, edition="decrees-lat", whole_words=True, **options)

    def test_word_across_footnote_and_page_break(self):
        reading = patristics.read_edition("decrees-lat")[2]["1.11"]
        options = dict(reference="1.11", width=9, limit=1)
        result = self.search("subtile", join_line_breaks=True, include_tokens=True, **options)
        self.assertEqual(len(result["hits"]), 1)
        self.assertFalse(result["truncated"])
        hit = result["hits"][0]
        self.assertEqual((hit["reference"], hit["start"], hit["end"]), ("1.11", 80, 89))
        self.assertEqual(hit["form"], "sub- tile")
        self.assertEqual(hit["form"], reading[hit["start"]:hit["end"]])
        self.assertEqual(hit["context"], hit["form"])
        self.assertEqual(hit["tokens"], [dict(start=80, end=89, form=hit["form"])])
        self.assertEqual(self.search("subtile", **options), {"hits": [], "truncated": False})
        split = self.search("sub tile", **options)
        self.assertEqual([(h["start"], h["end"]) for h in split["hits"]], [(80, 89)])
        self.assertFalse(split["truncated"])
        with self.assertRaisesRegex(ValueError, "width 9"):
            self.search("subtile", reference="1.11", join_line_breaks=True, width=8)

    def test_only_visible_source_newlines_license_joins(self):
        body = ET.fromstring("""<div xmlns="http://www.tei-c.org/ns/1.0" n="test">
            <div n="1"><p>ab-cd ab- cd ab-<note>hidden
            text</note> cd ab-
            <del>x</del>cd ab-</p><p>cd</p></div>
            <div n="2"><p>ab-
            cd ab-
            <note>hidden</note>cd</p></div>
        </div>""")
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            result = self.search("abcd", join_line_breaks=True, limit=2)
            self.assertEqual([(h["reference"], h["start"], h["form"]) for h in result["hits"]],
                             [("2", 0, "ab- cd"), ("2", 7, "ab- cd")])
            self.assertFalse(result["truncated"])
            self.assertEqual(self.search("abcd", join_line_breaks=True, limit=1),
                             {"hits": result["hits"][:1], "truncated": True})
            self.assertEqual(self.search("hidden", join_line_breaks=True)["hits"], [])
