"""Gregory of Nazianzus, Oration 31 §§3–4 and 8 (Mason, 1899), oration-31.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading text omits notes
and collapses whitespace. Short queries simplify accents and punctuation.
The quoted slices retain the edition's spelling.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml
"""

from inspect import signature
import unittest

from casaubon import catalog, library, patristics


KEY = "oration-31"


class Oration31RecallTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "concordance"))
        parameters = signature(patristics.concordance).parameters
        for option in ("whole_words", "edition", "reference"):
            self.assertIn(option, parameters)
        self.sections = patristics.read_edition(KEY)[2]

    def spans(self, term, **options):
        result = patristics.concordance(term, edition=KEY, whole_words=True, **options)
        self.assertFalse(result["truncated"])
        spans = []
        for hit in result["hits"]:
            ref, start, end = hit["reference"], hit["start"], hit["end"]
            self.assertEqual(hit["edition"], KEY)
            self.assertEqual(hit["form"], self.sections[ref][start:end])
            spans.append((ref, start, end))
        return spans

    def test_comma_counts_toward_width_and_only_a_further_hit_truncates(self):
        term = "αληθινον ο"
        expected = [("3", 549, 560), ("3", 632, 643), ("3", 714, 725)]
        self.assertEqual(self.spans(term, limit=3, width=11), expected)
        for ref, start, end in expected:
            self.assertEqual(self.sections[ref][start:end], "ἀληθινόν, ὃ")
        result = patristics.concordance(term, edition=KEY, whole_words=True, limit=2)
        self.assertTrue(result["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in result["hits"]],
                         expected[:2])
        with self.assertRaises(ValueError):
            self.spans(term, width=len(term))
        self.assertEqual(self.spans("ληθινον ο"), [])
        self.assertEqual(patristics.concordance(term, edition=KEY),
                         {"hits": [], "truncated": False})

    def test_john_1_9_third_application_lacks_one_word(self):
        verse = library.read_book("wh")["1:9"]
        words = verse.split()
        self.assertEqual(len(words), 13)
        self.assertEqual(words[7], "παντα")
        self.assertEqual(self.spans(verse), [("3", 536, 608), ("3", 619, 691)])
        shorter = " ".join(words[:7] + words[8:])
        self.assertEqual(self.spans(shorter), [("3", 701, 767)])
        self.assertNotIn("πάντα", self.sections["3"][701:767])
        self.assertEqual(patristics.concordance(verse, edition=KEY)["hits"], [])
        literal = patristics.concordance("φωτιζει παντα", edition=KEY)
        self.assertEqual([(h["start"], h["end"]) for h in literal["hits"]],
                         [(561, 574), (644, 657)])

    def test_john_15_26_relative_clause_and_apparatus(self):
        card = next(p for p in catalog.load() if p.id == "john-spirit-grc")
        tail = " ".join(card.excerpt.split()[-5:])
        self.assertEqual(self.spans(tail), [("8", 528, 557)])
        self.assertEqual(self.spans(card.excerpt, reference="8"), [])
        notes = patristics.lookup_notes(KEY, "John xv", reference="8")
        self.assertEqual([hit["note"] for hit in notes["hits"]], [10])
        self.assertEqual(self.spans("John xv"), [])

    def test_phrase_stops_at_chapter_boundary(self):
        self.assertTrue(self.sections["3"].endswith("κηρύσσοντες·"))
        self.assertTrue(self.sections["4"].startswith("Εἰ "))
        self.assertEqual(self.spans("κηρυσσοντες ει"), [])
