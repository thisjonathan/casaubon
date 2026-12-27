"""Athanasius, Against the Arians II (Bright, 1884), arians-2 §§1–82.

In §3 οὐσία is the subject of a conditional clause. In §11 οὐσίᾳ
specifies the respect in which the Son is called γέννημα. The Python
whole-word option keeps the subscript while folding case, final sigma
and accents. It compares spellings without assigning grammatical roles.

    from casaubon.patristics import concordance
    result = concordance("οὐσίᾳ γέννημα", edition="arians-2", whole_words=True,
                         subscript_sensitive=True)
    print(result["hits"][0]["reference"])  # 11

The usual limits apply (1–1000 hits, width 1–240 code points). The
option excludes caseless and spelling_sensitive. The CLI is unchanged.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading slices omit
notes and deletions and collapse whitespace. Queries vary composition,
case, accents and sigma. Local file sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg131/tlg2035.tlg131.1st1K-grc1.xml
"""

from collections import Counter
from unicodedata import normalize
import unittest

from casaubon.patristics import concordance, read_edition


class AriansTwoTokenTests(unittest.TestCase):
    def search(self, term, **options):
        result = concordance(term, edition="arians-2", whole_words=True, **options)
        rows = [(h["reference"], h["start"], h["end"], h["form"]) for h in result["hits"]]
        return rows, result["truncated"]

    def test_two_constructions(self):
        section = dict(reference="11", width=5)
        expected = [("11", 268, 273, "οὐσίᾳ")]
        self.assertEqual(self.search("οὐσία", **section), (expected, False))
        self.assertEqual(self.search("οὐσία", subscript_sensitive=True, **section), ([], False))
        self.assertEqual(self.search("οὐσίᾳ", subscript_sensitive=True, **section), (expected, False))

        section = dict(reference="3", width=5)
        expected = [("3", 682, 687, "οὐσία"), ("3", 823, 828, "οὐσία")]
        self.assertEqual(self.search("οὐσίᾳ", **section), (expected, False))
        self.assertEqual(self.search("οὐσίᾳ", subscript_sensitive=True, **section), ([], False))
        self.assertEqual(self.search("οὐσία", subscript_sensitive=True, **section), (expected, False))

        plain = ("3", 823, 836, "οὐσία γέννημα")
        dative = ("11", 268, 281, "οὐσίᾳ γέννημα")
        self.assertEqual(self.search(plain[3]), ([plain, dative], False))
        for row in (plain, dative):
            self.assertEqual(self.search(row[3], subscript_sensitive=True, limit=1), ([row], False))

    def test_edition_partition_before_truncation(self):
        sections = read_edition("arians-2")[2]
        combined, truncated = self.search("οὐσία")
        self.assertFalse(truncated)
        self.assertEqual(len(combined), 15)
        for ref, start, end, form in combined:
            self.assertEqual(sections[ref][start:end], form)
        for term, count in (("οὐσία", 4), ("οὐσίᾳ", 11)):
            expected = [row for row in combined if row[3] == term]
            self.assertEqual(len(expected), count)
            for query in (term, normalize("NFD", term)):
                with self.subTest(query=query):
                    self.assertEqual(self.search(query, subscript_sensitive=True, limit=count),
                                     (expected, False))
            self.assertEqual(self.search(term, subscript_sensitive=True, limit=count - 1),
                             (expected[:-1], True))

    def test_accents_case_and_final_sigma_still_fold(self):
        options = dict(subscript_sensitive=True, limit=51)
        rows, truncated = self.search("ποίημα", **options)
        self.assertFalse(truncated)
        self.assertEqual(Counter(row[3] for row in rows), {"ποίημα": 42, "ποίημά": 9})
        self.assertEqual(self.search("ποίημά", **options), (rows, False))
        self.assertEqual(self.search("ΟΥΣΙΑσ", reference="9", **options),
                         ([("9", 539, 545, "οὐσίας")], False))
