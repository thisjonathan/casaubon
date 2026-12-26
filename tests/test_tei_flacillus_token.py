"""Eusebius, Letter to Flacillus, flacillus §1, Klostermann (1906).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Markup omitted,
whitespace normalized. Queries vary case and iota spelling.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg008/tlg2018.tlg008.1st1K-grc1.xml
"""

from inspect import signature
import unittest

from casaubon import patristics


class FlacillusTokenTests(unittest.TestCase):
    def search(self, query, **options):
        if "caseless" in options:
            self.assertIn("caseless", signature(patristics.concordance).parameters)
        return patristics.concordance(query, edition="flacillus", reference="1",
                                      whole_words=True, include_region=True,
                                      include_tokens=True, **options)

    def test_uppercase_preserves_reading(self):
        for form, start, end in (("υἱῷ", 574, 577), ("τῷ υἱῷ", 571, 577),
                                 ("κυρίῳ", 1076, 1081)):
            with self.subTest(form=form):
                self.assertEqual(self.search(form.upper()), {"hits": [], "truncated": False})
                result = self.search(form.upper(), caseless=True, limit=1)
                self.assertEqual(result, self.search(form))
                self.assertFalse(result["truncated"])
                hit, = result["hits"]
                self.assertEqual((hit["start"], hit["end"], hit["form"], hit["region"]),
                                 (start, end, form, "outside"))

    def test_each_word_compares_independently(self):
        hit, = self.search("τω " + "υἱῷ".upper(), caseless=True)["hits"]
        self.assertEqual(hit["tokens"], [
            dict(start=571, end=573, form="τῷ"), dict(start=574, end=577, form="υἱῷ")])
        # Removing the written medial iota would conflate these with υἱῷ.
        for query in ("υω", "υωι"):
            self.assertEqual(self.search(query, caseless=True), {"hits": [], "truncated": False})

    def test_limit_requires_another_hit(self):
        expected = self.search("τῷ")
        self.assertEqual([h["start"] for h in expected["hits"]], [571, 1073])
        self.assertFalse(expected["truncated"])
        for query, options in (("τῷ", {}), ("τῷ".upper(), {"caseless": True})):
            self.assertEqual(self.search(query, limit=2, **options), expected)
            self.assertEqual(self.search(query, limit=1, **options),
                             {"hits": expected["hits"][:1], "truncated": True})

    def test_expansion_requires_whole_words(self):
        self.assertIn("caseless", signature(patristics.concordance).parameters)
        with self.assertRaisesRegex(ValueError, "whole_words"):
            patristics.concordance("υἱῷ", caseless=True)
