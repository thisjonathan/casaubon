"""Eusebius, Against Marcellus, Klostermann (1906), 1.1.13 and 1.1.17.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading whitespace
is collapsed. Only the search key joins the pieces in 1.1.17.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml
"""

import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class MarcellusTokenTests(unittest.TestCase):
    def test_page_candidate_preserves_reading(self):
        self.assertTrue(hasattr(patristics, "marcellus_page_candidates"))
        _, urn, sections = patristics.read_edition("marcellus")
        result = patristics.marcellus_page_candidates("γεννηθῆναι", limit=1)
        self.assertEqual(result, {"hits": [
            dict(edition="marcellus", urn=urn, reference="1.1.17", start=795,
                 end=806, form="γεννη θῆναι", facs="eusebiuswerke04euse_0041", n=None)
        ], "truncated": False})
        hit, = result["hits"]
        self.assertEqual(sections[hit["reference"]][hit["start"]:hit["end"]], hit["form"])
        self.assertEqual(sections["1.1.13"][55:64], "υἱὸν θεοῦ")
        control = patristics.marcellus_locator("1.1.13", 55, 64)
        self.assertEqual(control["facs"][-1], "eusebiuswerke04euse_0040")
        self.assertEqual(patristics.marcellus_page_candidates("ΓΕΝΝΗΘΗΝΑΙ"), result)

    def test_whole_word_baseline(self):
        for query, expected in [("γεννηθῆναι", []), ("γεννη θῆναι", [("1.1.17", 795, 806)])]:
            result = patristics.concordance(query, edition="marcellus", whole_words=True)
            self.assertFalse(result["truncated"])
            self.assertEqual([(h["reference"], h["start"], h["end"]) for h in result["hits"]],
                             expected)

    def test_only_one_marked_space_between_complete_tokens(self):
        self.assertTrue(hasattr(patristics, "marcellus_page_candidates"))
        body = ET.fromstring(
            '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test"><div n="1">'
            '<p>ab cd ab <pb n="1"/><pb n="2"/> cd xab <pb n="3"/> cd</p>'
            '<p>ab <pb n="4"/></p><p>cd</p><p>ab <pb n="5"/> cd</p>'
            '<p>ab <pb facs="image"/> cd</p></div></div>')
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            result = patristics.marcellus_page_candidates("abcd")
            self.assertEqual([(h["n"], h["facs"]) for h in result["hits"]],
                             [("5", None), (None, "image")])
            self.assertEqual(patristics.marcellus_page_candidates("abcd", limit=1),
                             {"hits": result["hits"][:1], "truncated": True})

    def test_bounds(self):
        self.assertTrue(hasattr(patristics, "marcellus_page_candidates"))
        for term, limit in [("", 1), ("ab cd", 1), ("a" * 241, 1), ("ab", 0), ("ab", 1001)]:
            with self.subTest(term=term, limit=limit), self.assertRaises(ValueError):
                patristics.marcellus_page_candidates(term, limit=limit)
