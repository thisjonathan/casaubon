"""De decretis, decrees-lat §§1.1, 1.3, 1.8–9, 1.14–15 (Loeschke and Heinemann, 1918).

Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Reading text collapses
whitespace and omits notes. Queries vary punctuation, case and word edges.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import unittest

from casaubon import patristics


KEY = "decrees-lat"


class DecreesLatinRecallTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(patristics, "lookup_phrase", None)))
        self.title, self.urn, self.sections = patristics.read_edition(KEY)

    def test_comma_and_substring_search(self):
        term = "sunt sicut"
        self.assertEqual(self.sections["1.14"][530:541], "sunt, sicut")
        self.assertEqual(patristics.lookup_phrase(KEY, term, limit=1), {
            "hits": [dict(edition=KEY, urn=self.urn, reference="1.14",
                          start=530, end=541, form="sunt, sicut")],
            "truncated": False,
        })
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            patristics.main([KEY, "--search", term])
        self.assertEqual(out.getvalue(), f"{self.title}\n{self.urn}\nNo matching sections.\n")
        self.assertEqual(err.getvalue(),
                         "Reading text includes quotations and may include editorial prose.\n")
        self.assertEqual(patristics.concordance(term, edition=KEY)["hits"], [])

    def test_order_and_one_more_occurrence(self):
        both = patristics.lookup_phrase(KEY, "quis est qui", limit=2)
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in both["hits"]],
                         [("1.3", 221, 233), ("1.9", 237, 249)])
        self.assertFalse(both["truncated"])
        self.assertEqual(patristics.lookup_phrase(KEY, "quis est qui", limit=1),
                         {"hits": both["hits"][:1], "truncated": True})
        hits = patristics.lookup_phrase(KEY, "factus est")["hits"]
        self.assertEqual([(h["reference"], h["form"]) for h in hits], [("1.9", "factus est")])

    def test_word_and_section_edges(self):
        self.assertTrue(self.sections["1.14"].endswith("abscondens."))
        self.assertTrue(self.sections["1.15"].startswith("Sed "))
        for term in ("unt sicut", "sunt sic", "abscondens Sed", "quis qui"):
            with self.subTest(term=term):
                self.assertEqual(patristics.lookup_phrase(KEY, term),
                                 {"hits": [], "truncated": False})

    def test_notes_and_inline_credit(self):
        notes = patristics.lookup_notes(KEY, "Klosterm")["hits"]
        self.assertEqual([n["reference"] for n in notes], ["1.8", "1.15"])
        self.assertEqual(patristics.lookup_phrase(KEY, "Klosterm")["hits"], [])
        hits = patristics.lookup_phrase(KEY, "Schwartz")["hits"]
        self.assertEqual([(h["reference"], h["form"]) for h in hits], [("1.1", "Schwartz")])

    def test_punctuation_can_extend_beyond_the_largest_context_window(self):
        form = self.sections["1.14"][:244]
        query = form.translate(str.maketrans("", "", "(),.")).lower()
        self.assertEqual(len(query), 239)
        with self.assertRaisesRegex(ValueError, "244 code points"):
            patristics.concordance(query, edition=KEY, whole_words=True, width=240)
        hit, = patristics.lookup_phrase(KEY, query)["hits"]
        self.assertEqual((hit["reference"], hit["start"], hit["end"], hit["form"]),
                         ("1.14", 0, 244, form))

    def test_bounds(self):
        for limit in (True, 0, 1001, 1.5):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                patristics.lookup_phrase(KEY, "sunt sicut", limit=limit)
        for term in ("", "...", "a" * 241):
            with self.subTest(term=term), self.assertRaises(ValueError):
                patristics.lookup_phrase(KEY, term)
        self.assertEqual(patristics.lookup_phrase(KEY, "a" * 240, limit=1000),
                         {"hits": [], "truncated": False})
