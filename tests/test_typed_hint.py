from pathlib import Path
import re
import unittest
from unittest.mock import patch

from casaubon import dialogue, terms


class TypedHintTests(unittest.TestCase):
    def error(self, text):
        with self.assertRaises(terms.SortError) as caught:
            terms.parse_claim(text)
        return caught.exception

    def test_mixed_case_example_in_terms_guide(self):
        guide = Path(__file__).resolve().parents[1] / "docs/terms/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        examples = [block for block in re.findall(r"```python\n(.*?)```", text, re.S)
                    if "parse_claim('god(WOrd)')" in block]
        self.assertTrue(examples, "Missing god(WOrd) parser example")
        self.assertIn("unknown_term ('word',)", examples[0])
        self.assertIn("session.turn('A + god(WOrd)')", examples[0])
        self.assertIn("A commits to god(word).", examples[0])

    def test_single_speaker_lowercases_before_parsing(self):
        error = self.error("god(WOrd)")
        self.assertEqual((error.code, error.value), ("unknown_term", "WOrd"))
        self.assertEqual(error.suggestions().names, ("word",))

        session = dialogue.Session()
        reply = session.turn("A + god(WOrd)")
        self.assertIn("A commits to god(word).", reply)
        self.assertEqual(list(session.voices["A"].claims), ["god(word)"])
        self.assertEqual([sample[:4] for sample in session.samples],
                         [((), (), "god(word)", "open")])

    def test_pool_preserves_case_and_single_speaker_keeps_typos(self):
        session = dialogue.Session()
        session.turn("A ~ fusion")
        session.turn("B ~ fusion")
        self.assertFalse(session.samples)
        with self.assertRaises(terms.SortError) as caught:
            session.turn("A&B ? god(WOrd)")
        self.assertEqual((caught.exception.code, caught.exception.value),
                         ("unknown_term", "WOrd"))
        self.assertFalse(session.samples)

        self.assertEqual(self.error("god(wrod)").suggestions().names, ("word",))
        self.assertIn("ILL-TYPED", session.turn("A + god(wrod)")[0])
        self.assertFalse(session.voices["A"].claims)
        self.assertFalse(session.samples)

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
