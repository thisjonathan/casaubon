"""Eusebius, Letter to Flacillus, flacillus 1, Klostermann (1906).

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Markup omitted and paragraph spacing normalized. Lookup folds accents.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg008/tlg2018.tlg008.1st1K-grc1.xml
"""

import inspect
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class FlacillusVoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "concordance"))
        parameters = inspect.signature(patristics.concordance).parameters
        self.assertIn("include_region", parameters)
        self.assertIs(parameters["include_region"].default, False)

    def test_match_boundaries_in_letter(self):
        xml = ET.parse(patristics.ROOT / "tlg2018.tlg008.1st1K-grc1.xml")
        letter = xml.find(".//{*}body/{*}div/{*}div[@n='1']")
        first, last = letter.findall("{*}p")
        text = "\n".join(" ".join("".join(p.itertext()).split()) for p in (first, last))
        self.assertEqual(patristics.read_edition("flacillus")[2], {"1": text})
        self.assertIn("Φλακίλλῳ", letter.findtext("{*}head"))
        self.assertNotIn("Φλακίλλῳ", text)
        quote = first.find("{*}quote")
        label = quote.find("{*}label")
        self.assertEqual(text[523:532], label.text)
        self.assertEqual(text[532:559], label.tail)
        self.assertEqual(text.splitlines()[0][559:], quote.tail)
        self.assertEqual(text[554:562], label.tail[-5:] + quote.tail[:3])

        for term, expected in [
            ("(Nr. 115)", [(523, 532, "label")]),
            ("115) διὰ", [(528, 536, "mixed")]),
            ("γνωρίζειν", [(544, 553, "quote")]),
            ("θεόν, μή", [(554, 562, "mixed")]),
            ("ὑποστάσεως", [(600, 610, "outside")]),
            ("〈ἂν〉", [(919, 923, "outside")]),
            ("[ἃ δὴ]", [(946, 952, "outside")]),
            ("Φλακίλλῳ", []),
        ]:
            with self.subTest(term=term):
                result = patristics.concordance(term, width=len(term), include_region=True)
                self.assertFalse(result["truncated"])
                self.assertEqual([(h["reference"], h["start"], h["end"], h["region"],
                                   h["form"], h["context"])
                                  for h in result["hits"] if h["edition"] == "flacillus"],
                                 [("1", a, b, region, term, term) for a, b, region in expected])

    def test_folded_matches_use_the_occurrence_not_the_window(self):
        # The first match falls inside a verb. Both windows include the label.
        plain = patristics.concordance("ἕνα", limit=1000)
        annotated = patristics.concordance("ἕνα", limit=1000, include_region=True)
        self.assertFalse(annotated["truncated"])
        hits = [h for h in annotated["hits"] if h["edition"] == "flacillus"]
        self.assertEqual([(h["reference"], h["start"], h["end"], h["form"], h["region"])
                          for h in hits],
                         [("1", 518, 521, "ένα", "outside"), ("1", 540, 543, "ἕνα", "quote")])
        for hit in hits:
            self.assertIn("πεποιηκέναι (Nr. 115)", hit["context"])
        self.assertEqual(patristics.concordance("ἕνα", limit=100, include_region=True),
                         {"hits": annotated["hits"][:100], "truncated": True})
        for hit in annotated["hits"]:
            hit.pop("region")
        self.assertEqual(annotated, plain)
        self.assertEqual(patristics.concordance("ἕνα", limit=100, include_region=False),
                         {"hits": plain["hits"][:100], "truncated": True})

    def test_ordered_region_spans_clip_to_the_match(self):
        parameters = inspect.signature(patristics.concordance).parameters
        self.assertIn("include_region_spans", parameters)
        self.assertIs(parameters["include_region_spans"].default, False)
        for term, expected in [
            ("ν, μ", [(557, 561, ((557, 559, "quote"), (559, 561, "outside")))]),
            ("(Nr. 115)", [(523, 532, ((523, 532, "label"),))]),
            ("115) διὰ", [(528, 536, ((528, 532, "label"), (532, 536, "quote")))]),
            ("γνωρίζειν", [(544, 553, ((544, 553, "quote"),))]),
            ("ὑποστάσεως", [(600, 610, ((600, 610, "outside"),))]),
            ("ἕνα", [(518, 521, ((518, 521, "outside"),)),
                     (540, 543, ((540, 543, "quote"),))]),
        ]:
            with self.subTest(term=term):
                result = patristics.concordance(term, limit=1000, width=len(term),
                                                include_region_spans=True)
                self.assertFalse(result["truncated"])
                hits = [h for h in result["hits"] if h["edition"] == "flacillus"]
                self.assertEqual([(h["reference"], h["start"], h["end"], h["region_spans"])
                                  for h in hits], [("1", *row) for row in expected])
                for hit in hits:
                    self.assertEqual(hit["form"], hit["context"])
                    self.assertNotIn("region", hit)

    def test_region_spans_preserve_summary_and_truncation(self):
        self.assertIn("include_region_spans", inspect.signature(patristics.concordance).parameters)
        options = dict(limit=100, width=4, include_region=True)
        original = patristics.concordance("ν, μ", **options)
        result = patristics.concordance("ν, μ", include_region_spans=True, **options)
        self.assertTrue(result["truncated"])
        for hit in result["hits"]:
            spans = hit.pop("region_spans")
            self.assertEqual(spans[0][0], hit["start"])
            self.assertEqual(spans[-1][1], hit["end"])
            self.assertEqual([b for _, b, _ in spans[:-1]], [a for a, _, _ in spans[1:]])
        self.assertEqual(result, original)
        plain = patristics.concordance("ν, μ", limit=100, width=4)
        for hit in result["hits"]:
            hit.pop("region")
        self.assertEqual(result, plain)
        for bounds in (dict(limit=0), dict(limit=1001), dict(width=3), dict(width=241)):
            with self.assertRaises(ValueError):
                patristics.concordance("ν, μ", include_region_spans=True, **bounds)

    def test_distinct_quotes_and_shared_separators(self):
        self.assertIn("include_region_spans", inspect.signature(patristics.concordance).parameters)
        body = ET.fromstring(
            '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test"><div n="1">'
            '<p>before a  <quote><label>b</label>  c<pb/>d</quote><q>e</q></p>'
            '<p>f after</p></div></div>')
        with patch.object(patristics, "editions", return_value={"test": {}}), \
             patch.object(patristics, "_load_edition", return_value=("Test", body)):
            result = patristics.concordance("a b cde\nf", include_region_spans=True)
        hit, = result["hits"]
        self.assertEqual(hit["context"], "before a b cde\nf after")
        self.assertEqual(hit["region_spans"], (
            (7, 9, "outside"), (9, 10, "label"), (10, 13, "quote"),
            (13, 14, "quote"), (14, 16, "outside"),
        ))
