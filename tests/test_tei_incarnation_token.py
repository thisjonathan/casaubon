"""Athanasius, On the Incarnation §§32.6 and 37.7 (Robertson, 1893), incarnation.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit
notes and deletions and collapse whitespace. Queries vary case, accents,
sigma, Unicode composition and the writing of iota.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml
"""

from inspect import Parameter, signature
from unicodedata import normalize
import unittest

from casaubon import patristics


class IncarnationTokenTests(unittest.TestCase):
    def search(self, term, **options):
        result = patristics.concordance(term, edition="incarnation", whole_words=True,
                                        limit=1, **options)
        rows = [(h["reference"], h["start"], h["end"], h["form"]) for h in result["hits"]]
        return rows, result["truncated"]

    def test_subscript_before_limit(self):
        subscript = [("32.6", 290, 297, "σωτηρίᾳ")]
        plain = [("37.7", 122, 129, "σωτηρία")]
        self.assertEqual(self.search("σωτηρία"), (subscript, True))
        parameters = signature(patristics.concordance).parameters
        self.assertIn("subscript_sensitive", parameters)
        option = parameters["subscript_sensitive"]
        self.assertIs(option.kind, Parameter.KEYWORD_ONLY)
        self.assertIs(option.default, False)

        for term, expected in (
            ("σωτηρία", plain), ("ΣΩΤΗΡΙΑ", plain),
            ("σωτηρίᾳ", subscript), (normalize("NFD", "σωτηρίᾳ"), subscript),
            ("ΣΩΤΗΡΙᾼ", subscript), ("σωτηριαι", []),
        ):
            with self.subTest(term=term):
                self.assertEqual(self.search(term, subscript_sensitive=True), (expected, False))
        self.assertEqual(self.search("σωτηριασ", reference="37.7", subscript_sensitive=True),
                         ([("37.7", 233, 241, "σωτηρίας")], False))

    def test_subscript_mode_requires_whole_words_and_excludes_other_modes(self):
        self.assertIn("subscript_sensitive", signature(patristics.concordance).parameters)
        with self.assertRaisesRegex(ValueError, "whole_words"):
            patristics.concordance("σωτηρία", subscript_sensitive=True)
        for mode in ("caseless", "spelling_sensitive"):
            with self.assertRaisesRegex(ValueError, mode):
                self.search("σωτηρία", subscript_sensitive=True, **{mode: True})
