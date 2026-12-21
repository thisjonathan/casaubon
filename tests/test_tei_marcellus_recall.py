"""Eusebius, Against Marcellus, Klostermann (1906), 2.2.11.

Short form from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
The reduced query omits accents and the comma. The reading slice and label are unchanged.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import library, patristics


class MarcellusRecallTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("whole_words", inspect.signature(patristics.concordance).parameters)

    def section_hits(self, term, **options):
        result = patristics.concordance(term, limit=1000, **options)
        self.assertFalse(result["truncated"])
        return [h for h in result["hits"]
                if (h["edition"], h["reference"]) == ("marcellus", "2.2.11")]

    def test_comma_in_original_form(self):
        term = "λογος και"
        self.assertEqual(self.section_hits(term), [])
        hits = self.section_hits(term, whole_words=True)
        self.assertEqual([(h["start"], h["end"], h["form"]) for h in hits],
                         [(373, 383, "λόγος, καὶ")])
        self.assertEqual(hits, self.section_hits("λογος, και"))

    def test_john_in_quotation(self):
        verse = library.read_book("wh")["1:1"]
        text = patristics.read_edition("marcellus")[2]["2.2.11"]
        self.assertEqual(self.section_hits(verse), [])
        hits = self.section_hits(verse, whole_words=True, include_region=True,
                                 include_region_spans=True, width=79)
        self.assertEqual(len(hits), 1)
        hit = hits[0]
        self.assertEqual((hit["start"], hit["end"], hit["region"]), (360, 429, "quote"))
        self.assertEqual(hit["region_spans"], ((360, 429, "quote"),))
        self.assertEqual(hit["form"], text[360:429])
        self.assertEqual(hit["context"], text[355:434])
        for query in (verse[:-1], verse.replace("λογος και", "λογος δε και", 1),
                      verse.replace("λογος και", "λογος", 1)):
            with self.subTest(query=query):
                self.assertEqual(self.section_hits(query, whole_words=True), [])

    def test_order_overlap_section_edges_and_limits(self):
        readings = {"z": ("Z", "urn:z", {"2": "a", "1": "a,a a"}),
                    "a": ("A", "urn:a", {"1": "a b a a"})}
        with patch.object(patristics, "editions", return_value=readings), \
             patch.object(patristics, "read_edition", side_effect=readings.__getitem__):
            result = patristics.concordance("a a", whole_words=True, limit=3)
            self.assertFalse(result["truncated"])
            self.assertEqual([(h["edition"], h["reference"], h["start"], h["form"])
                              for h in result["hits"]],
                             [("z", "1", 0, "a,a"), ("z", "1", 2, "a a"),
                              ("a", "1", 4, "a a")])
            self.assertEqual(patristics.concordance("a,a", whole_words=True, limit=2),
                             {"hits": result["hits"][:2], "truncated": True})

    def test_enclosing_quote_keeps_label_beyond_window(self):
        self.assertIn("include_quote", inspect.signature(patristics.concordance).parameters)
        text = patristics.read_edition("marcellus")[2]["2.2.11"]
        expected = (149, 491, ((149, 157),))
        self.assertEqual(patristics.quotation_spans("marcellus", "2.2.11", include_labels=True),
                         [expected])
        label = patristics.concordance(text[149:157], include_quote=True, include_region=True)
        self.assertEqual([(h["start"], h["end"], h["region"], h["enclosing_quote"])
                          for h in label["hits"]], [(149, 157, "label", expected)])
        for term, limit, start, end in [("λογος και", 2, 373, 383),
                                        (library.read_book("wh")["1:1"], 1, 360, 429)]:
            with self.subTest(term=term):
                options = dict(whole_words=True, limit=limit, width=end - start)
                result = patristics.concordance(term, include_quote=True, **options)
                self.assertTrue(result["truncated"])
                hit = result["hits"][-1]
                self.assertEqual((hit["edition"], hit["reference"], hit["start"], hit["end"]),
                                 ("marcellus", "2.2.11", start, end))
                self.assertEqual(hit["context"], text[start:end])
                self.assertEqual(hit["enclosing_quote"], expected)
                self.assertEqual([text[a:b] for a, b in hit["enclosing_quote"][2]], ["(Nr. 46)"])
                for row in result["hits"]:
                    row.pop("enclosing_quote")
                self.assertEqual(result, patristics.concordance(term, **options))

    def test_quote_requires_one_enclosing_element(self):
        self.assertIn("include_quote", inspect.signature(patristics.concordance).parameters)
        body = ET.fromstring(
            '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test"><div n="1">'
            '<p>x <quote><label>a</label>, b</quote> <q>c</q></p></div></div>')
        with patch.object(patristics, "editions", return_value={"test": {}}), \
             patch.object(patristics, "_load_edition", return_value=("Test", body)):
            for term, expected in [("x a", None), ("a b", (2, 6, ((2, 3),))),
                                   ("b c", None), ("c", (7, 8, ()))]:
                with self.subTest(term=term):
                    result = patristics.concordance(term, whole_words=True, include_quote=True)
                    self.assertEqual([h["enclosing_quote"] for h in result["hits"]], [expected])

    def test_width_counts_marks_and_punctuation(self):
        text = "x a\u0301, b\u0301"
        with patch.object(patristics, "editions", return_value={"key": {}}), \
             patch.object(patristics, "read_edition", return_value=("", "urn", {"1": text})):
            result = patristics.concordance("a b", whole_words=True, width=6)
            self.assertEqual([(h["start"], h["end"], h["form"], h["context"])
                              for h in result["hits"]], [(2, 8, text[2:], text[2:])])
            with self.assertRaisesRegex(ValueError, "original match"):
                patristics.concordance("a b", whole_words=True, width=5)
            for term, options in [("...", {}), ("a b", {"width": 2}),
                                  ("a", {"limit": 1001}), ("a", {"width": 241})]:
                with self.subTest(term=term, options=options), self.assertRaises(ValueError):
                    patristics.concordance(term, whole_words=True, **options)
