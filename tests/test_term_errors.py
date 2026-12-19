"""Diagnostic precedence and the complete finite ground signature."""
from itertools import product
import unittest
from unittest.mock import patch

from casaubon import certify, dialogue, terms
from casaubon.corpus import PREDS, SORTS
from casaubon.terms import Atom, SignedClaim, SortError, Term, parse_claim, require_canonical


class Unprintable:
    def __repr__(self):
        raise RuntimeError("cannot render")

    __str__ = __repr__


class TermErrors(unittest.TestCase):
    def error(self, function, *args):
        with self.assertRaises(Exception) as caught:
            function(*args)
        error = caught.exception
        self.assertIsInstance(error, SortError)
        self.assertTrue(hasattr(error, "code"), str(error))
        return error

    def test_first_wrong_sort_precedes_later_unknown(self):
        for sign, body in product(("", "!"), ("suffered(icon,mystery)", "born(icon,mary,mystery)")):
            with self.subTest(text=sign + body):
                error = self.error(parse_claim, sign + body)
                self.assertIn("argument 1 needs Person, got icon (Image)", str(error))
                self.assertEqual((error.code, error.head, error.position, error.expected,
                                  error.actual, error.value),
                                 ("wrong_sort", body.split("(")[0], 1, "Person", "Image", "icon"))

    def test_parser_precedence(self):
        for sign in ("", "!"):
            for body, code, position, expected, actual, value in [
                ("missing(icon,mystery)extra", "syntax", None, None, None, sign + "missing(icon,mystery)extra"),
                ("missing(icon,mystery)", "unknown_predicate", None, None, None, "missing"),
                ("suffered(icon)", "arity", 2, 2, 1, None),
                ("born(mystery,icon,word,extra)", "arity", 4, 3, 4, "extra"),
                ("born(word,icon,mystery)", "wrong_sort", 2, "Person", "Image", "icon"),
                ("suffered(mystery,icon)", "unknown_term", 1, "Person", None, "mystery"),
                ("born(word,,icon)", "unknown_term", 2, "Person", None, ""),
            ]:
                with self.subTest(text=sign + body):
                    error = self.error(parse_claim, sign + body)
                    self.assertEqual((error.code, error.position, error.expected, error.actual,
                                      error.value), (code, position, expected, actual, value))
                    self.assertEqual(error.head, None if code == "syntax" else body.split("(")[0])
        self.assertEqual(self.error(parse_claim, "!!fusion").code, "syntax")
        error = self.error(require_canonical, "!FUSION()")
        self.assertEqual((error.code, error.expected, error.value), ("noncanonical", "!fusion", "!FUSION()"))

    def test_non_strings_and_unprintable_values(self):
        for value in (10**4300, Unprintable(), None, 42, b"fusion", []):
            for function, args, code, expected, position in [
                (parse_claim, (value,), "non_string", "str", None),
                (require_canonical, (value,), "non_string", "str", None),
                (Term, (value,), "unknown_term", "str", None),
                (Atom, (value,), "unknown_predicate", "str", None),
                (Atom, ("god", (value,)), "not_term", "Person", 1),
            ]:
                with self.subTest(function=function.__name__, kind=type(value).__name__, code=code):
                    error = self.error(function, *args)
                    self.assertIs(error.value, value)
                    self.assertEqual((error.code, error.expected, error.actual, error.position),
                                     (code, expected, type(value).__name__, position))
                    if isinstance(value, Unprintable):
                        self.assertIn("<unprintable>", str(error))
            with self.subTest(extra=type(value).__name__):
                error = self.error(Atom, "fusion", (value,))
                self.assertIs(error.value, value)
                self.assertEqual((error.code, error.head, error.position, error.expected, error.actual),
                                 ("arity", "fusion", 1, 0, 1))
                self.assertIn("Unexpected argument 1", str(error))
                if isinstance(value, Unprintable):
                    self.assertIn("<unprintable>", str(error))
        self.assertEqual(str(self.error(require_canonical, 42)), "Expected a signed literal string, got 42.")

    def test_constructor_precedence(self):
        icon, word = Term("icon"), Term("word")
        for later in ("mystery", None, 10**4300, Unprintable()):
            for head, args in (("suffered", (icon, later)), ("born", (icon, word, later))):
                error = self.error(Atom, head, args)
                self.assertEqual((error.code, error.head, error.position, error.expected, error.actual),
                                 ("wrong_sort", head, 1, "Person", "Image"))
                self.assertIs(error.value, icon)
        for function, args, code, position in [
            (Term, ("mystery",), "unknown_term", None),
            (Atom, ("missing", (icon,)), "unknown_predicate", None),
            (Atom, ("god", [word]), "not_tuple", None),
            (Atom, ("suffered", (icon,)), "arity", 2),
            (Atom, ("born", (word, "mary", None)), "not_term", 2),
            (SignedClaim, ("fusion",), "not_atom", None),
            (SignedClaim, (Atom("fusion"), 1), "not_bool", None),
        ]:
            error = self.error(function, *args)
            self.assertEqual(error.code, code)
            self.assertEqual(error.position, position)

    def test_finite_signature(self):
        counts = [0] * 4
        for head, domain in PREDS.items():
            for names in product(*(SORTS[sort] for sort in domain)):
                atom = Atom(head, tuple(map(Term, names)))
                body = head + ("(" + ",".join(names) + ")" if names else "")
                agda = "p-" + head
                if names:
                    agda = "(" + agda + "".join(" t-" + name for name in names) + ")"
                for sign, constructor in (("", "affirm"), ("!", "deny")):
                    text = sign + body
                    claim = SignedClaim(atom, bool(sign))
                    self.assertEqual(str(claim), text)
                    self.assertEqual(parse_claim(text), claim)
                    self.assertEqual(dialogue.typed(text), text)
                    require_canonical(text)
                    with patch.object(terms, "parse_claim", side_effect=AssertionError), \
                            patch.object(dialogue, "parse_claim", side_effect=AssertionError):
                        self.assertEqual(certify._signed(text), f"({constructor} {agda})")
                    if not names:
                        surface = text + "()"
                        self.assertEqual(parse_claim(surface), claim)
                        self.assertEqual(dialogue.typed(surface), text)
                        self.assertRaises(SortError, require_canonical, surface)
                        self.assertRaises(ValueError, certify._signed, surface)
                    counts[len(domain)] += 1
        self.assertEqual(counts, [16, 84, 422, 350])
