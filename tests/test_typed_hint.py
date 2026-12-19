import unittest
from unittest.mock import patch

from casaubon import dialogue, terms


class TypedHintTests(unittest.TestCase):
    def error(self, text):
        with self.assertRaises(terms.SortError) as caught:
            terms.parse_claim(text)
        return caught.exception

    def test_suggestions_leave_input_and_diagnostics_intact(self):
        self.assertTrue(hasattr(terms.SortError, "suggestions"))
        error = self.error("!sufferd(word,human)")
        self.assertEqual(error.suggestions().names, ("suffered",))
        self.assertEqual(str(error), "Unknown predicate sufferd. See --language.")
        error = self.error("!suffered( wrod ,human)")
        self.assertEqual(error.suggestions().names, ("word",))
        self.assertEqual((error.code, error.position, error.expected, error.value),
                         ("unknown_term", 1, "Person", "wrod"))
        self.assertEqual(dialogue.typed("!suffered(word,human)"), "!suffered(word,human)")
        session = dialogue.Session()
        self.assertIn("ILL-TYPED", session.turn("A + !suffered(wrod,human)")[0])
        self.assertFalse(session.voices["A"].claims)
        self.assertFalse(session.samples)

    def test_distance_then_spelling_and_truncation(self):
        self.assertTrue(hasattr(terms.SortError, "suggestions"))
        error = self.error("uion")
        self.assertEqual(error.suggestions(), (("union", "fusion"), False))
        self.assertEqual(error.suggestions(limit=1), (("union",), True))
        self.assertEqual(error.suggestions(limit=0), ((), True))
        tied = self.error("usion")
        self.assertEqual(tied.suggestions(limit=2), (("fusion", "union"), False))
        self.assertEqual(tied.suggestions(limit=1), (("fusion",), True))
        for limit in (-1, True, 1.5):
            self.assertRaises(ValueError, error.suggestions, limit=limit)

    def test_only_names_in_the_required_sort(self):
        self.assertTrue(hasattr(terms.SortError, "suggestions"))
        for text, name in (("counnt(naturalwills,one)", "count"), ("count(naturalwills,onee)", "one")):
            self.assertEqual(self.error(text).suggestions(limit=1), ((name,), False))
        for text in ("count(onee,one)", "count(naturalwills,word)", "born(word,,human)",
                     "suffered(wrod)", "!!usion", "f" * 10000, "zzzzzz"):
            with self.subTest(text=text[:30]):
                self.assertEqual(self.error(text).suggestions(), ((), False))
        with self.assertRaises(terms.SortError) as caught:
            terms.Term("wrod")
        self.assertEqual(caught.exception.suggestions(), ((), False))
        with patch.dict(terms.SORTS, Number=("two",)):
            with self.assertRaises(terms.SortError) as caught:
                terms.GroundAtoms("count", bindings={2: "onee"}, limit=1)
            self.assertEqual(caught.exception.suggestions(), ((), False))
