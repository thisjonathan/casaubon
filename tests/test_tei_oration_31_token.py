"""Gregory of Nazianzus, Oration 31 §§5, 8–9, 13, 19, 28 (Mason, 1899), oration-31.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit
notes and deletions and collapse whitespace. Only queries vary case,
breathing or Unicode composition. The spelling in §19 is retained as transmitted here.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml
"""

from inspect import signature
from unicodedata import normalize
import unittest

from casaubon import patristics


class Oration31TokenTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("spelling_sensitive", signature(patristics.concordance).parameters)
        self.sections = patristics.read_edition("oration-31")[2]

    def search(self, term, **options):
        result = patristics.concordance(term, edition="oration-31", whole_words=True,
                                        **options)
        rows = []
        for hit in result["hits"]:
            ref, start, end = hit["reference"], hit["start"], hit["end"]
            self.assertEqual(hit["form"], self.sections[ref][start:end])
            rows.append((ref, start, end, hit["form"]))
        return rows, result["truncated"]

    def test_accent_before_limit(self):
        options = dict(limit=1, width=80)
        self.assertEqual(self.search("θεοῖ", **options), ([("13", 294, 298, "θεοί")], True))
        for term in ("θεοῖ", normalize("NFD", "θεοῖ"), "Θεοῖ"):
            with self.subTest(term=term):
                self.assertEqual(self.search(term, spelling_sensitive=True, **options),
                                 ([("28", 501, 505, "θεοῖ")], False))

    def test_subscript_and_final_sigma(self):
        for ref, rows in (
            ("5", [("5", 1000, 1005, "οὐσία"), ("5", 1058, 1063, "οὐσίᾳ")]),
            ("19", [("19", 63, 69, "οὐσίας"), ("19", 801, 807, "οὐσίασ")]),
        ):
            for row in rows:
                term = row[-1]
                with self.subTest(term=term):
                    self.assertEqual(self.search(term, reference=ref), (rows, False))
                    self.assertEqual(self.search(term, reference=ref, spelling_sensitive=True),
                                     ([row], False))
        # Lowercasing the whole string would turn the last capital into ς.
        self.assertEqual(self.search("ΟὐσίαΣ", reference="19", spelling_sensitive=True),
                         ([("19", 801, 807, "οὐσίασ")], False))

    def test_procession_verb_in_citation_and_inference(self):
        verb = "ἐκπορεύεται"
        rows = [("8", 546, 557, verb), ("8", 583, 594, verb)]
        for sensitive in (False, True):
            with self.subTest(spelling_sensitive=sensitive):
                options = dict(spelling_sensitive=sensitive, limit=2)
                self.assertEqual(self.search(verb, reference="8", **options), (rows, False))
                self.assertEqual(self.search(verb, reference="9", **options), ([], False))

        rough = "ἑ" + verb[1:]
        self.assertEqual(self.search(rough, reference="8"), (rows, False))
        self.assertEqual(self.search(rough, reference="8", spelling_sensitive=True),
                         ([], False))

    def test_requires_whole_words_without_iota_expansion(self):
        with self.assertRaisesRegex(ValueError, "whole_words"):
            patristics.concordance("θεοῖ", spelling_sensitive=True)
        with self.assertRaisesRegex(ValueError, "caseless"):
            self.search("οὐσίᾳ", spelling_sensitive=True, caseless=True)
