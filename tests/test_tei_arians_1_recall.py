"""Athanasius, Against the Arians I, arians-1 §§11, 41, 50, 63 (Bright, 1884).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading text omits notes
and deletions and collapses whitespace. The marginal reference is unchanged.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml
"""

from inspect import signature
import unittest

from casaubon import library, matching, patristics


KEY = "arians-1"


class AriansOneRecallTests(unittest.TestCase):
    def setUp(self):
        for name in ("concordance", "search_apparatus"):
            self.assertTrue(hasattr(patristics, name), name)
        parameters = signature(patristics.concordance).parameters
        for option in ("edition", "reference", "whole_words", "width", "limit"):
            self.assertIn(option, parameters)
        self.assertIs(parameters["whole_words"].default, False)

    def test_john_1_1_original_span_and_width(self):
        verse = library.read_book("wh")["1:1"]
        form = patristics.read_edition(KEY)[2]["41"][364:433]
        self.assertEqual(patristics.concordance(verse, edition=KEY),
                         {"hits": [], "truncated": False})
        self.assertEqual(patristics.concordance(verse, edition=KEY, whole_words=True, width=69), {
            "hits": [dict(edition=KEY, urn="urn:cts:greekLit:tlg2035.tlg130.1st1K-grc1",
                          reference="41", start=364, end=433, form=form, context=form)],
            "truncated": False,
        })
        with self.assertRaisesRegex(ValueError, r"arians-1 \[41\] \[364:433\].*--width 69"):
            patristics.concordance(verse, edition=KEY, whole_words=True, width=68)

    def test_john_1_1_interruption_in_section_11(self):
        words = library.read_book("wh")["1:1"].split()
        for length, expected in (
            (15, [("11", 1180, 1241), ("41", 372, 433)]),
            (16, [("41", 367, 433)]),
        ):
            with self.subTest(length=length):
                phrase = " ".join(words[-length:])
                result = patristics.concordance(phrase, edition=KEY, whole_words=True)
                self.assertFalse(result["truncated"])
                self.assertEqual([(h["reference"], h["start"], h["end"])
                                  for h in result["hits"]], expected)

    def test_john_6_3_partial_word_in_section_63(self):
        phrase = " ".join(library.read_book("wh")["6:3"].split()[1:4])
        literal = patristics.concordance(phrase, edition=KEY)
        self.assertFalse(literal["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in literal["hits"]],
                         [("50", 952, 961), ("63", 7, 16)])
        sections = patristics.read_edition(KEY)[2]
        self.assertEqual(sections["50"][961], " ")
        self.assertEqual(sections["63"][16], "ν")
        self.assertEqual(patristics.concordance(phrase, edition=KEY, whole_words=True),
                         {"hits": literal["hits"][:1], "truncated": False})

    def test_john_6_3_folded_stopwords(self):
        self.assertTrue(hasattr(matching, "fold"))
        # Experimental comparison only. The concordance keeps every word.
        stopwords = set("ο η το του της τω τη τον την οι αι τα των τοις ταις "
                        "τους τας και δε εν εις εκ προς".split())
        words = library.read_book("wh")["6:3"].split()[1:4]
        query = [matching.fold(word) for word in words]
        self.assertEqual(query, ["δε", "εισ", "το"])
        self.assertEqual([word for word in query if word not in stopwords], ["εισ"])
        folded = {matching.fold(word) for word in stopwords}
        self.assertEqual(len(folded), 23)
        self.assertEqual(stopwords - folded, {"της", "τοις", "ταις", "τους", "τας", "εις", "προς"})
        self.assertEqual([word for word in query if word not in folded], [])

    def test_john_reference_in_section_41_margin(self):
        note = "John.i. 1, 14."
        self.assertEqual(patristics.search_apparatus(KEY, note), {
            "hits": [dict(edition=KEY, reference="41", region="marginal",
                          form=note, context=note)],
            "truncated": False,
        })
        self.assertEqual(patristics.concordance(note, edition=KEY),
                         {"hits": [], "truncated": False})
