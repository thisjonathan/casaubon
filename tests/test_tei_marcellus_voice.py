"""Eusebius, Against Marcellus, Klostermann (1906), 2.2.11 and 1.4.49.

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
