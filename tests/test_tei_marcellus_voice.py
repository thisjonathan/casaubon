"""Eusebius, Against Marcellus, Klostermann (1906), 2.2.11, 1.4.49 and 2.3.16.

Short unchanged search forms from Open Greek and Latin, First1KGreek,
CC BY-SA 4.0. Surrounding text and XML markup omitted.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class MarcellusVoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("include_region", inspect.signature(patristics.concordance).parameters)

    def test_identical_windows_and_unchanged_default(self):
        plain = patristics.concordance("λόγον", limit=1000, width=5)
        result = patristics.concordance("λόγον", limit=1000, width=5, include_region=True)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["start"], h["end"], h["context"], h["region"])
                          for h in result["hits"]
                          if (h["edition"], h["reference"]) == ("marcellus", "2.2.11")],
                         [(124, 129, "λόγον", "outside"), (306, 311, "λόγον", "quote")])
        for hit in result["hits"]:
            hit.pop("region")
        self.assertEqual(result, plain)

    def test_label_and_quoted_text(self):
        for term, expected in [("Nr. 33", [(1, 7, "label")]),
                               ("κτίσμα", [(203, 209, "quote"), (299, 305, "quote")])]:
            with self.subTest(term=term):
                result = patristics.concordance(term, limit=2, include_region=True)
                self.assertEqual(result["truncated"], term == "κτίσμα")
                self.assertEqual([(h["start"], h["end"], h["region"]) for h in result["hits"]
                                  if (h["edition"], h["reference"]) == ("marcellus", "1.4.49")],
                                 expected)

    def test_parent_tails_and_crossings(self):
        body = ET.fromstring(
            '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test"><div n="1">'
            '<p>a <quote rend="bloclkquote"><label>b</label>  [c]<pb/>d'
            '<note>hidden</note>e<del>hidden</del>f</quote>g<q>h</q><q>i</q></p>'
            '</div></div>')
        with patch.object(patristics, "editions", return_value={"test": {}}), \
             patch.object(patristics, "_load_edition", return_value=("Test", body)):
            for term, region in [("a b", "mixed"), ("b [c]", "mixed"), ("[c]def", "quote"),
                                 ("fg", "mixed"), ("g", "outside"), ("h", "quote"),
                                 ("hi", "mixed")]:
                with self.subTest(term=term):
                    hits = patristics.concordance(term, include_region=True)["hits"]
                    self.assertEqual([(h["context"], h["region"]) for h in hits],
                                     [("a b [c]defghi", region)])
            self.assertEqual(patristics.concordance("hidden", include_region=True)["hits"], [])


class MarcellusStructureTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "marcellus_structure"))

    def test_same_window_different_structure(self):
        result = patristics.concordance("λόγον", limit=1000, width=5)
        self.assertFalse(result["truncated"])
        hits = [h for h in result["hits"]
                if (h["edition"], h["reference"]) == ("marcellus", "2.2.11")]
        self.assertEqual([(h["start"], h["end"], h["form"], h["context"]) for h in hits],
                         [(124, 129, "λόγον", "λόγον"), (306, 311, "λόγον", "λόγον")])
        self.assertEqual([patristics.marcellus_structure(h["reference"], h["start"], h["end"])
                          for h in hits], [
            dict(region="outside", quote_span=None, brackets="outside"),
            dict(region="quote", quote_span=(149, 491), brackets="outside"),
        ])

    def test_label_inside_the_same_quote_as_both_occurrences(self):
        for term, expected in [("Nr. 33", [(1, 7, "label")]),
                               ("κτίσμα", [(203, 209, "quote"), (299, 305, "quote")])]:
            result = patristics.concordance(term, limit=2)
            self.assertEqual(result["truncated"], term == "κτίσμα")
            for hit, (a, b, region) in zip(result["hits"], expected, strict=True):
                self.assertEqual((hit["edition"], hit["reference"], hit["start"], hit["end"]),
                                 ("marcellus", "1.4.49", a, b))
                self.assertEqual(patristics.marcellus_structure("1.4.49", a, b),
                                 dict(region=region, quote_span=(0, 332), brackets="outside"))

    def test_literal_brackets_and_index(self):
        hits = patristics.concordance("περιπίπτει", limit=1000)["hits"]
        offsets = [(h["start"], h["end"]) for h in hits
                   if (h["edition"], h["reference"]) == ("marcellus", "2.3.16")]
        self.assertEqual(offsets, [(40, 50), (73, 83)])
        self.assertEqual([patristics.marcellus_structure("2.3.16", a, b) for a, b in offsets], [
            dict(region="outside", quote_span=None, brackets="outside"),
            dict(region="outside", quote_span=None, brackets="inside"),
        ])
        for ref, start in [("1.Pin.1", 14), ("2.Pin.1", 7)]:
            self.assertEqual(patristics.marcellus_structure(ref, 0, 2)["region"], "label")
            self.assertEqual(patristics.marcellus_structure(ref, start, start + 4),
                             dict(region="index", quote_span=None, brackets="outside"))

    def test_mixed_spans_and_parent_tails(self):
        body = ET.fromstring(
            '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test"><div n="1">'
            '<p>á</p><p><quote><label>b</label> [c]<pb/>d<del>[x]</del>e'
            '<note>hidden</note>f</quote>g<q>h</q><q>i</q></p></div></div>')
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            self.assertEqual(patristics.read_edition("marcellus")[2]["1"], "á\nb [c]defghi")
            for a, b, region, quote, brackets in [
                (3, 8, "mixed", (3, 11), "mixed"),
                (5, 8, "quote", (3, 11), "inside"),
                (6, 9, "quote", (3, 11), "mixed"),
                (8, 11, "quote", (3, 11), "outside"),
                (10, 12, "mixed", None, "outside"),
                (11, 12, "outside", None, "outside"),
                (12, 14, "mixed", None, "outside"),
            ]:
                with self.subTest(start=a, end=b):
                    self.assertEqual(patristics.marcellus_structure("1", a, b),
                                     dict(region=region, quote_span=quote, brackets=brackets))
            for a, b in [(-1, 1), (0, 0), (2, 1), (2, 3), (0, 15), (False, 1)]:
                with self.subTest(start=a, end=b), self.assertRaises(ValueError):
                    patristics.marcellus_structure("1", a, b)
            with self.assertRaisesRegex(ValueError, "No section"):
                patristics.marcellus_structure("2", 0, 1)
