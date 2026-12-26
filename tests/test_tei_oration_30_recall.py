"""Gregory of Nazianzus, Oration 30 §§5, 12–13, 17 (Mason, 1899), oration-30.

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. The reading view collapses
whitespace and omits notes. Short queries simplify accents and punctuation.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml
"""

from inspect import signature
import unittest

from casaubon import catalog, library, patristics


class Oration30RecallTests(unittest.TestCase):
    def setUp(self):
        parameters = signature(patristics.concordance).parameters
        self.assertIn("whole_words", parameters)
        self.assertIs(parameters["whole_words"].default, False)
        self.assertIn("edition", parameters)
        self.assertIn("reference", parameters)
        _, self.urn, self.sections = patristics.read_edition("oration-30")

    def phrase(self, term, reference="13", **options):
        return patristics.concordance(term, edition="oration-30", reference=reference,
                                      whole_words=True, **options)

    def test_john_across_the_comma(self):
        words = library.read_book("wh")["17:3"].split()[8:]
        self.assertEqual(len(words), 10)
        term = " ".join(words)
        text = self.sections["13"]
        self.assertEqual(patristics.concordance(term, edition="oration-30", reference="13")["hits"], [])
        self.assertEqual(self.phrase(term, limit=1), {
            "hits": [dict(edition="oration-30", urn=self.urn, reference="13",
                          start=38, end=98, form=text[38:98], context=text[28:108])],
            "truncated": False,
        })
        self.assertEqual(self.phrase(term, width=60)["hits"][0]["context"], text[38:98])
        with self.assertRaisesRegex(ValueError, "width 60"):
            self.phrase(term, width=59)

    def test_literal_and_consecutive_words(self):
        scope = dict(edition="oration-30", reference="13")
        self.assertEqual(patristics.concordance("θεον και", **scope)["hits"], [])
        result = self.phrase("θεον και")
        self.assertEqual([(h["start"], h["end"], h["form"]) for h in result["hits"]],
                         [(60, 69, "θεόν, καὶ")])
        self.assertEqual(result, patristics.concordance("θεον, και", **scope))
        for term in ("εον και", "θεον κα", "θεον ον"):
            with self.subTest(term=term):
                self.assertEqual(self.phrase(term)["hits"], [])

    def test_folded_query_and_printed_span_have_separate_width_checks(self):
        tail = " ".join(library.read_book("wh")["17:3"].split()[-10:])
        # The combining acute disappears on folding. The printed comma stays.
        for term, folded, start, end in [(tail, 59, 38, 98), ("θεον και", 8, 60, 69),
                                         ("θεο\u0301ν και", 8, 60, 69)]:
            with self.subTest(term=term):
                self.assertEqual(len(patristics.fold(term)), folded)
                with self.assertRaises(ValueError) as query:
                    self.phrase(term, width=folded - 1)
                self.assertEqual(str(query.exception),
                                 "Concordance requires a nonempty folded term within --width.")
                with self.assertRaises(ValueError) as span:
                    self.phrase(term, width=folded)
                self.assertEqual(str(span.exception),
                                 f"The original match at oration-30 [13] [{start}:{end}] "
                                 f"exceeds --width. This occurrence needs at least --width {end - start}.")
                result = self.phrase(term, width=end - start, limit=1)
                self.assertFalse(result["truncated"])
                self.assertEqual([(h["start"], h["end"], h["context"]) for h in result["hits"]],
                                 [(start, end, self.sections["13"][start:end])])

    def test_spirit_clause_and_apparatus(self):
        passage = next(p for p in catalog.load() if p.id == "constantinople-spirit")
        term = " ".join(passage.excerpt.split()[-4:-1])
        self.assertEqual(term, "πατρὶ καὶ υἱῷ")
        result = self.phrase(term, reference="5", width=14)
        self.assertEqual([(h["start"], h["end"], h["form"]) for h in result["hits"]],
                         [(825, 839, self.sections["5"][825:839])])
        notes = patristics.lookup_notes("oration-30", "John xvii 3", reference="13")
        self.assertEqual([h["note"] for h in notes["hits"]], [5])
        self.assertEqual(self.phrase("John xvii 3")["hits"], [])

    def test_scope_order_and_truncation(self):
        self.assertTrue(self.sections["12"].endswith("εὐγνώμονος."))
        self.assertTrue(self.sections["13"].startswith("Ὅγδοόν "))
        self.assertEqual(self.phrase("ευγνωμονος ογδοον", reference=None)["hits"], [])
        result = patristics.concordance("θεον και", whole_words=True, limit=11)
        self.assertTrue(result["truncated"])
        self.assertEqual([h["edition"] for h in result["hits"]],
                         ["marcellus"] * 5 + ["oration-27"] + ["oration-28"] * 2
                         + ["oration-29"] * 2 + ["oration-30"])
        both = self.phrase("θεον και", reference=None, limit=2)
        self.assertFalse(both["truncated"])
        self.assertEqual([(h["reference"], h["start"]) for h in both["hits"]],
                         [("13", 60), ("17", 279)])
        self.assertEqual(result["hits"][-1], both["hits"][0])
        self.assertEqual(self.phrase("θεον και", reference=None, limit=1),
                         {"hits": both["hits"][:1], "truncated": True})

    def test_documented_john_example(self):
        doc = patristics.concordance.__doc__
        self.assertIn('read_book("wh")["17:3"]', doc)
        self.assertIn('edition="oration-30", reference="13"', doc)
        self.assertIn("[(38, 98)]", doc)
