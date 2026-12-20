import unittest
from unittest.mock import MagicMock, Mock

from casaubon.terms import Atom, SignedClaim, SortError, Term, parse_claim, require_canonical


class AtomTests(unittest.TestCase):
    def test_string_mocks_rejected_before_name_lookup(self):
        for name, constructor, args, code in (
            ("word", Term, (), "unknown_term"),
            ("mind", Atom, ((Term("word"),),), "unknown_predicate"),
        ):
            with self.subTest(name=name):
                value = MagicMock(spec=str)
                value.__hash__.return_value = hash(name)
                value.__eq__.return_value = True
                with self.assertRaises(SortError) as caught:
                    constructor(value, *args)
                error = caught.exception
                self.assertEqual((error.code, error.expected, error.actual),
                                 (code, "str", "MagicMock"))
                self.assertIs(error.value, value)
                value.__hash__.assert_not_called()
                value.__eq__.assert_not_called()

    def test_string_subclasses_as_names(self):
        class Name(str):
            pass

        name, head = Name("word"), Name("mind")
        term = Term(name)
        self.assertIs(term.name, name)
        self.assertEqual(term.sort, "Person")
        self.assertIs(Atom(head, (term,)).head, head)

    def test_tuple_mocks_rejected_before_arity_and_iteration(self):
        configured = MagicMock(spec=tuple)
        configured.__len__.return_value = 1
        configured.__iter__.return_value = (Term("word"),)
        for args, actual in ((Mock(spec=tuple), "Mock"), (configured, "MagicMock")):
            with self.subTest(actual=actual):
                with self.assertRaises((SortError, TypeError)) as caught:
                    Atom("mind", args)
                error = caught.exception
                self.assertIsInstance(error, SortError)
                self.assertEqual((error.code, error.head, error.expected, error.actual),
                                 ("not_tuple", "mind", "tuple", actual))
                self.assertIs(error.value, args)
        configured.__len__.assert_not_called()
        configured.__iter__.assert_not_called()

    def test_tuple_subclass_accepted(self):
        class Arguments(tuple):
            pass

        args = Arguments((Term("word"),))
        self.assertIs(Atom("mind", args).args, args)

    def test_mock_term_rejected_before_sort_check(self):
        for configured in (False, True):
            with self.subTest(configured=configured):
                term = Mock(spec=Term)
                if configured:
                    term.sort = "Person"
                with self.assertRaises((SortError, AttributeError)) as caught:
                    Atom("mind", (term,))
                error = caught.exception
                self.assertIsInstance(error, SortError)
                self.assertEqual((error.code, error.head, error.position, error.expected, error.actual),
                                 ("not_term", "mind", 1, "Person", "Mock"))
                self.assertIs(error.value, term)

    def test_term_subclass_keeps_sort_checks(self):
        class Name(Term):
            pass

        word = Name("word")
        self.assertIs(Atom("mind", (word,)).args[0], word)
        icon = Name("icon")
        with self.assertRaises(SortError) as caught:
            Atom("mind", (icon,))
        error = caught.exception
        self.assertEqual((error.code, error.head, error.position, error.expected, error.actual),
                         ("wrong_sort", "mind", 1, "Person", "Image"))
        self.assertIs(error.value, icon)
        self.assertEqual(str(error), "mind argument 1 needs Person, got icon (Image).")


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
