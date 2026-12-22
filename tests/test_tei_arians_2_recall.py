"""Athanasius, Against the Arians II, arians-2 §§38, 54–55 (Bright, 1884).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading view omits
notes and collapses whitespace. Short queries simplify accents and punctuation.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg131/tlg2035.tlg131.1st1K-grc1.xml
"""

from inspect import signature
import unittest

from casaubon import library, patristics


class AriansTwoRecallTests(unittest.TestCase):
    def setUp(self):
        parameters = signature(patristics.concordance).parameters
        for option in ("whole_words", "edition", "reference"):
            self.assertIn(option, parameters)
        self.assertIs(parameters["whole_words"].default, False)
        _, self.urn, self.sections = patristics.read_edition("arians-2")

    def test_john_6_40_and_the_comma(self):
        verse = library.read_book("wh")["6:40"].split()
        phrase = " ".join(verse[3:22])
        text = self.sections["54"]
        self.assertEqual(text[1336:1344], "μου, ἵνα")
        for term, start, end in ((phrase, 1315, 1411), ("μου ινα", 1336, 1344)):
            with self.subTest(term=term):
                scope = dict(edition="arians-2", reference="54", width=end - start)
                self.assertEqual(patristics.concordance(term, **scope),
                                 {"hits": [], "truncated": False})
                form = text[start:end]
                self.assertEqual(patristics.concordance(term, whole_words=True, **scope), {
                    "hits": [dict(edition="arians-2", urn=self.urn, reference="54",
                                  start=start, end=end, form=form, context=form)],
                    "truncated": False,
                })
                with self.assertRaisesRegex(ValueError, f"--width {end - start}"):
                    patristics.concordance(term, whole_words=True, edition="arians-2",
                                           reference="54", width=end - start - 1)

    def test_literal_suffix_and_whole_word(self):
        self.assertEqual(self.sections["38"][1679:1690], "κόσμου, ἵνα")
        literal = patristics.concordance("μου, ινα", edition="arians-2", width=8)
        self.assertFalse(literal["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in literal["hits"]],
                         [("38", 1682, 1690), ("54", 1336, 1344)])
        self.assertEqual(patristics.concordance("μου ινα", edition="arians-2",
                                                whole_words=True, width=8),
                         {"hits": literal["hits"][1:], "truncated": False})

    def test_marginal_reference_and_section_break(self):
        note = "John vi. 38—40."
        apparatus = patristics.search_apparatus("arians-2", note)
        self.assertEqual([(h["reference"], h["region"]) for h in apparatus["hits"]],
                         [("54", "marginal")])
        self.assertTrue(self.sections["54"].endswith("διαβόλου.’"))
        self.assertTrue(self.sections["55"].startswith("55. Διὰ "))
        for term in (note, "διαβολου δια", "μου ιν", "μου πας"):
            with self.subTest(term=term):
                self.assertEqual(patristics.concordance(term, edition="arians-2",
                                                        whole_words=True),
                                 {"hits": [], "truncated": False})

    def test_reading_order_and_first_extra_hit(self):
        options = dict(edition="arians-2", whole_words=True, width=9)
        result = patristics.concordance("το θελημα", limit=5, **options)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["start"]) for h in result["hits"]],
                         [("9", 1671), ("54", 1123), ("54", 1147), ("54", 1189), ("54", 1315)])
        self.assertEqual(patristics.concordance("το θελημα", limit=4, **options),
                         {"hits": result["hits"][:4], "truncated": True})
