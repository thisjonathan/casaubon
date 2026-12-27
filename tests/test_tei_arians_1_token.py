"""Athanasius, Against the Arians I §§6, 14, 20, 36 (Bright, 1884), arians-1.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit notes
and deletions and collapse whitespace. Queries vary Unicode composition,
case, accents, breathing and final sigma.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml
"""

from inspect import Parameter, signature
from unicodedata import normalize
import unittest

from casaubon import patristics


class AriansOneTokenTests(unittest.TestCase):
    def search(self, term, **options):
        result = patristics.concordance(term, edition="arians-1", whole_words=True, **options)
        rows = [(h["reference"], h["start"], h["end"], h["form"]) for h in result["hits"]]
        return rows, result["truncated"]

    def test_subscript_before_limit(self):
        parameters = signature(patristics.concordance).parameters
        self.assertIn("subscript_sensitive", parameters)
        option = parameters["subscript_sensitive"]
        self.assertIs(option.kind, Parameter.KEYWORD_ONLY)
        self.assertIs(option.default, False)

        plain = [("14", 1092, 1097, "οὐσία")]
        dative = [
            ("20", 1817, 1822, "οὐσίᾳ"),
            ("36", 1701, 1706, "οὐσίᾳ"),
            ("36", 1762, 1767, "οὐσίᾳ"),
        ]
        for term in ("οὐσία", "οὐσίᾳ"):
            with self.subTest(default=term):
                self.assertEqual(self.search(term), (plain + dative, False))

        for term, expected in (
            ("οὐσία", plain), ("ΟΥΣΙΑ", plain),
            ("οὐσίᾳ", dative), (normalize("NFD", "οὐσίᾳ"), dative),
            ("οὐσίαι", [("6", 1047, 1053, "οὐσίαι")]),
        ):
            with self.subTest(sensitive=term):
                self.assertEqual(self.search(term, subscript_sensitive=True), (expected, False))

        self.assertEqual(self.search("οὐσίᾳ", subscript_sensitive=True, reference="14"),
                         ([], False))
        self.assertEqual(self.search("οὐσίᾳ", subscript_sensitive=True, limit=1),
                         (dative[:1], True))
        self.assertEqual(self.search("ουσιασ", subscript_sensitive=True, reference="6"),
                         ([("6", 335, 341, "οὐσίας"), ("6", 1246, 1252, "οὐσίας")], False))
