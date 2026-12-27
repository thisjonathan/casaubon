"""Athanasius, Against the Arians III §§4, 51 (Bright, 1884), arians-3.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading text omits
notes and deletions and collapses whitespace. Only the queries vary
case and Unicode composition.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml
"""

from inspect import signature
from unicodedata import normalize
import unittest

from casaubon import patristics


class Arians3TokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("spelling_sensitive", signature(patristics.concordance).parameters)
        self.sections = patristics.read_edition("arians-3")[2]

    def search(self, ref, term, **options):
        result = patristics.concordance(term, edition="arians-3", reference=ref, **options)
        rows = []
        for hit in result["hits"]:
            start, end = hit["start"], hit["end"]
            self.assertEqual(hit["form"], self.sections[ref][start:end])
            rows.append((start, end, hit["form"]))
        return rows, result["truncated"]

    def test_subscript_before_limit(self):
        options = dict(whole_words=True, limit=1, width=3)
        early = [(82, 85, "Θεῷ")]
        late = [(747, 750, "Θεῶ")]
        self.assertEqual(self.search("51", "Θεῶ", **options), (early, True))
        for term, expected in (("Θεῶ", late), ("θεῶ", late), ("Θεῷ", early)):
            for query in (term, normalize("NFD", term)):
                with self.subTest(query=query):
                    self.assertEqual(self.search("51", query, spelling_sensitive=True, **options),
                                     (expected, False))

    def test_acute_and_grave_in_section_four(self):
        acute = [(680, 682, "ἕν"), (966, 968, "ἕν")]
        folded = [(4, 6, "Ἒν"), *acute, (1056, 1058, "ἓν"),
                  (1078, 1080, "ἐν"), (1252, 1254, "ἓν")]
        self.assertEqual(self.search("4", "ἕν", whole_words=True, spelling_sensitive=True,
                                     width=2, limit=2), (acute, False))
        self.assertEqual(self.search("4", "ἕν", whole_words=True, width=2, limit=6),
                         (folded, False))
        rows, truncated = self.search("4", "ἕν", width=2, limit=27)
        self.assertEqual((len(rows), truncated), (27, False))
        self.assertEqual(self.search("4", "ἕν", width=2, limit=26), (rows[:26], True))
        for whole_words in (False, True):
            with self.assertRaises(ValueError):
                self.search("4", "ἕν", whole_words=whole_words, width=1)
