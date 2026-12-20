import unittest
from unittest.mock import Mock

from casaubon.terms import Atom, SignedClaim, SortError, parse_claim, require_canonical


class SignedClaimTests(unittest.TestCase):
    def test_string_boundaries_reject_spec_mocks(self):
        for check in (parse_claim, require_canonical):
            with self.subTest(check=check.__name__):
                text = Mock(spec=str)
                with self.assertRaises((SortError, TypeError)) as caught:
                    check(text)
                error = caught.exception
                self.assertIsInstance(error, SortError)
                self.assertEqual((error.code, error.expected, error.actual),
                                 ("non_string", "str", "Mock"))
                self.assertIs(error.value, text)
                text.strip.assert_not_called()
                text.lower.assert_not_called()

    def test_mock_atom_rejected_before_denial_flag(self):
        for flag in (False, Mock(spec=bool)):
            with self.subTest(flag=flag):
                atom = Mock(spec=Atom)
                with self.assertRaises((SortError, AttributeError)) as caught:
                    SignedClaim(atom, flag)
                error = caught.exception
                self.assertIsInstance(error, SortError)
                self.assertEqual((error.code, error.expected, error.actual),
                                 ("not_atom", "Atom", "Mock"))
                self.assertIs(error.value, atom)

    def test_genuine_subclasses(self):
        class Literal(str):
            pass

        class Predicate(Atom):
            pass

        literal = Literal("!fusion")
        self.assertIsNone(require_canonical(literal))
        self.assertEqual(parse_claim(literal), SignedClaim(Atom("fusion"), True))
        atom = Predicate("fusion")
        claim = SignedClaim(atom, True)
        self.assertIs(claim.atom, atom)
        self.assertEqual(str(claim), literal)

    def test_denied_requires_concrete_bool(self):
        atom = Atom("fusion")
        self.assertEqual(str(SignedClaim(atom, False)), "fusion")
        self.assertEqual(str(SignedClaim(atom, True)), "!fusion")

        flag = Mock(spec=bool)
        with self.assertRaises(SortError) as caught:
            SignedClaim(atom, flag)
        error = caught.exception
        self.assertEqual((error.code, error.head, error.position, error.expected, error.actual),
                         ("not_bool", "fusion", None, "bool", "Mock"))
        self.assertIs(error.value, flag)

    def test_invalid_atom_precedes_invalid_denial_flag(self):
        with self.assertRaises(SortError) as caught:
            SignedClaim("fusion", Mock(spec=bool))
        self.assertEqual(caught.exception.code, "not_atom")
