import unittest

from casaubon.dialogue import Session
from casaubon.terms import SortError, parse_claim


class SortErrorTests(unittest.TestCase):
    def test_opt_in_diagnostic(self):
        self.assertTrue(hasattr(SortError, "diagnostic"))
        for text, code, position, value, message, visible in (
            ("god(wor\u200bd)", "unknown_term", 1, "wor\u200bd",
             "god argument 1 needs Person, got wor\u200bd (unknown term).", r"wor\u200bd"),
            (r"god(wor\u200bd)", "unknown_term", 1, r"wor\u200bd",
             r"god argument 1 needs Person, got wor\u200bd (unknown term).", r"wor\\u200bd"),
            ("fusion(\u200b)", "arity", 1, "\u200b",
             "fusion expects (), got 1 arguments. Unexpected argument 1: \u200b.", r"\u200b"),
            ("god(wor\nd)", "unknown_term", 1, "wor\nd",
             "god argument 1 needs Person, got wor\nd (unknown term).", r"wor\nd"),
            ("god(wor\u202ed)", "unknown_term", 1, "wor\u202ed",
             "god argument 1 needs Person, got wor\u202ed (unknown term).", r"wor\u202ed"),
            ("born(word,,icon)", "unknown_term", 2, "",
             "born argument 2 needs Person, got  (unknown term).", "''"),
            ("fusion( )", "arity", 1, "",
             "fusion expects (), got 1 arguments. Unexpected argument 1: .", "''"),
            ("god(icon)", "wrong_sort", 1, "icon",
             "god argument 1 needs Person, got icon (Image).", "icon"),
        ):
            with self.subTest(text=text):
                with self.assertRaises(SortError) as caught:
                    parse_claim(text)
                error = caught.exception
                self.assertEqual(str(error), message)
                diagnostic = error.diagnostic()
                self.assertIn(visible, diagnostic)
                self.assertTrue(diagnostic.isprintable())
                self.assertEqual(diagnostic.splitlines(), [diagnostic])
                if code == "wrong_sort":
                    self.assertEqual(diagnostic, message)
                self.assertEqual((error.code, error.position, error.value), (code, position, value))
                self.assertEqual(str(error), message)
                if "\n" not in text:
                    self.assertEqual(Session().turn("A ? " + text), ["ILL-TYPED  " + message])
