"""Eusebius, Letter to Flacillus, flacillus §1, Klostermann (1906).

Short forms from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Markup omitted and whitespace normalized. Lookup folds accents.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg008/tlg2018.tlg008.1st1K-grc1.xml
"""

from inspect import Parameter, signature
import unittest

from casaubon import patristics


class FlacillusRecallTests(unittest.TestCase):
    def setUp(self):
        parameters = signature(patristics.concordance).parameters
        self.assertIn("edition", parameters)
        self.assertIs(parameters["edition"].kind, Parameter.KEYWORD_ONLY)
        self.assertIsNone(parameters["edition"].default)

    def test_edition_precedes_hit_limit(self):
        global_result = patristics.concordance("τοῦ", limit=1000, include_region=True)
        self.assertTrue(global_result["truncated"])
        self.assertEqual([h["edition"] for h in global_result["hits"]], ["marcellus"] * 1000)

        options = dict(edition="flacillus", include_region=True)
        result = patristics.concordance("τοῦ", limit=1000, **options)
        self.assertFalse(result["truncated"])
        # The middle substring begins a longer word before the marked quotation.
        self.assertEqual([(h["edition"], h["reference"], h["start"], h["end"], h["region"])
                          for h in result["hits"]], [
            ("flacillus", "1", 241, 244, "outside"),
            ("flacillus", "1", 499, 502, "outside"),
            ("flacillus", "1", 578, 581, "outside"),
        ])
        self.assertEqual(patristics.concordance("τοῦ", limit=3, **options), result)
        self.assertEqual(patristics.concordance("τοῦ", limit=2, **options),
                         {"hits": result["hits"][:2], "truncated": True})

    def test_phrase_and_heading(self):
        term = "τοῦ θεοῦ"
        result = patristics.concordance(term, edition="flacillus", width=len(term))
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"], h["form"], h["context"])
                          for h in result["hits"]], [("1", 578, 586, term, term)])
        self.assertEqual(patristics.concordance("Φλακίλλῳ", edition="flacillus"),
                         {"hits": [], "truncated": False})

    def test_reader_key_and_bounds(self):
        for key in ("", "unknown"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "Unknown edition"):
                patristics.concordance("τοῦ", edition=key)
        for options in (dict(limit=0), dict(limit=1001), dict(width=2), dict(width=241)):
            with self.subTest(options=options), self.assertRaises(ValueError):
                patristics.concordance("τοῦ", edition="flacillus", **options)
