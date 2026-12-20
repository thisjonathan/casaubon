import unittest
from unittest.mock import Mock

from casaubon.terms import Atom, SignedClaim, SortError


class SignedClaimTests(unittest.TestCase):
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
