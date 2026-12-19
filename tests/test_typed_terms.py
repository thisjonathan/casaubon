"""Ground syntax at the dialogue and certificate boundaries."""
from dataclasses import FrozenInstanceError
import unittest
from unittest.mock import patch

from casaubon import certify, dialogue
from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import SortError, typed
from casaubon.terms import Atom, SignedClaim, Term, parse_claim


class TypedTermsTests(unittest.TestCase):
    def test_status_requires_canonical_query(self):
        known = dialogue.close(("431",))
        surface = "suffered(word, human)"
        with self.assertRaisesRegex(SortError, r"Noncanonical.*suffered\(word,human\)"):
            dialogue.status(known, surface)
        self.assertEqual(dialogue.status(known, dialogue.elaborate(surface, {})), "supported")
        self.assertEqual(dialogue.status(known, "!suffered(word,human)"), "opposed")

    def test_status_rejects_invalid_keys_before_lookup(self):
        known = dialogue.close(("787",))
        for key in ("suffered(icon,human)", "!!permitted(latria,icon)", "fusion()"):
            with self.subTest(key=key), self.assertRaises(SortError):
                dialogue.status(known, key)

        # An invalid key should raise a domain error before flip() calls startswith().
        with self.assertRaises((SortError, AttributeError)) as caught:
            dialogue.status(known, None)
        self.assertIsInstance(caught.exception, SortError)

    def test_close_requires_canonical_passion_premise(self):
        local = {"sameperson(child,word)": "A", "suffered(child, human)": "B"}
        query = "suffered(word,human)"
        with self.assertRaisesRegex(SortError, r"Noncanonical.*suffered\(child,human\)"):
            dialogue.close(local=local)

        canonical = {dialogue.elaborate(p, {}): who for p, who in local.items()}
        known = dialogue.close(local=canonical)
        verdict = dialogue.status(known, query)
        self.assertEqual(verdict, "supported")
        self.assertTrue(known[query].origin.startswith("passion "))
        self.assertEqual(known[query].premises[1].origin, "B")
        self.assertIn("rule-passion", certify.sessions([
            ((), tuple(canonical), query, verdict, "local passion")
        ]))

    def test_close_and_dialogue_spellings(self):
        for surface, canonical in [
            ("PERMITTED(veneration,icon)", "permitted(veneration,icon)"),
            ("REPRESENTS(ICON,WORD)", "represents(icon,word)"),
            ("fusion()", "fusion"),
            (" !FUSION() ", "!fusion"),
        ]:
            with self.subTest(surface=surface):
                with self.assertRaisesRegex(SortError, "Noncanonical") as error:
                    dialogue.close(local={surface: "A"})
                self.assertIn(repr(canonical), str(error.exception))
                session = dialogue.Session()
                session.turn("A + " + surface)
                self.assertEqual(session.turn("A ? " + canonical)[0], "SUPPORTED  " + canonical)
                self.assertEqual(session.samples[-1][1], (canonical,))
                self.assertRaises(ValueError, certify._signed, surface)
                self.assertIn(certify._signed(canonical), certify.sessions(session.samples))

    def test_close_rejects_malformed_assumptions(self):
        for key, diagnostic in [
            ("suffered(icon,human)", "argument 1 needs Person.*Image"),
            ("suffered(child,)", "argument 2 needs Nature.*unknown term"),
            ("suffered(child)", "Missing argument 2"),
            ("fusion(word)", "Unexpected argument 1"),
            ("!!fusion", "Expected a predicate"),
            (None, "string"),
        ]:
            with self.subTest(key=key), self.assertRaisesRegex(SortError, diagnostic):
                dialogue.close(local={key: "A"})

    def test_extra_argument_identified(self):
        with self.assertRaisesRegex(SortError, "fusion expects .*argument 1.*word"):
            typed("!fusion(word)")

    def test_construction(self):
        word, human, icon = map(Term, ("word", "human", "icon"))
        self.assertEqual((word.sort, human.sort, icon.sort), ("Person", "Nature", "Image"))
        atom = Atom("suffered", (word, human))
        denial = SignedClaim(atom, denied=True)
        self.assertEqual(denial, parse_claim(" !suffered(word, human) "))
        self.assertEqual(str(denial), "!suffered(word,human)")
        self.assertEqual(len({denial, SignedClaim(atom)}), 2)
        for obj, field, value in [(word, "sort", "Image"), (atom, "args", ()),
                                  (denial, "denied", False)]:
            with self.assertRaises(FrozenInstanceError):
                setattr(obj, field, value)
        self.assertRaisesRegex(SortError, "imaginary", Term, "imaginary")
        self.assertRaisesRegex(SortError, "unknown", Atom, "unknown")
        self.assertRaisesRegex(SortError, "argument 1 needs Person.*icon", Atom,
                               "suffered", (icon, human))
        self.assertRaisesRegex(SortError, "argument 2 needs Nature.*word", Atom,
                               "suffered", (word, word))
        self.assertRaisesRegex(SortError, "argument 2.*Nature", Atom, "suffered", (word,))
        self.assertRaisesRegex(SortError, "argument 1.*word", Atom, "fusion", (word,))
        self.assertRaises(SortError, Atom, "god", [word])
        self.assertRaises(SortError, Atom, "god", ("word",))
        self.assertRaises(SortError, SignedClaim, "fusion")
        self.assertRaises(SortError, SignedClaim, atom, 1)

    def test_parser_errors_and_nullaries(self):
        for sign in ("", "!"):
            self.assertEqual(typed(sign + "fusion()"), sign + "fusion")
            self.assertEqual(parse_claim(sign + "fusion"), SignedClaim(Atom("fusion"), bool(sign)))
            for text, diagnostic in [
                ("missing(word)", "Unknown predicate missing"),
                ("suffered(word)", "argument 2.*Nature"),
                ("suffered(icon,human)", "argument 1 needs Person.*icon.*Image"),
                ("suffered(word,icon)", "argument 2 needs Nature.*icon.*Image"),
                ("suffered(word,mystery)", "argument 2 needs Nature.*mystery.*unknown term"),
                ("god(word)extra", "Expected a predicate"),
                ("!!fusion", "Expected a predicate"),
            ]:
                with self.subTest(text=sign + text), self.assertRaisesRegex(SortError, diagnostic):
                    typed(sign + text)

    def test_all_grants_and_rules_in_both_polarities(self):
        literals = [p for doc in DOCS.values() for p in doc.claims]
        literals.extend(p for rule in RULES.values() for p in (*rule.premises, rule.conclusion))
        for literal in literals:
            for text in (literal, dialogue.flip(literal)):
                with self.subTest(text=text):
                    claim = parse_claim(text)
                    self.assertEqual(claim.denied, text.startswith("!"))
                    self.assertEqual(str(claim), text)
                    self.assertEqual(parse_claim(str(claim)), claim)
                    self.assertIsInstance(typed(text), str)
                    self.assertEqual(typed(text), text)
                    self.assertTrue(certify._signed(text).startswith(
                        "(deny " if claim.denied else "(affirm "))

    def test_dialogue_validation_uses_parser_and_certificates_are_independent(self):
        with patch.object(dialogue, "parse_claim", side_effect=SortError("sentinel")):
            self.assertRaisesRegex(SortError, "sentinel", dialogue.validate)
            self.assertRaisesRegex(SortError, "sentinel", typed, "fusion")
            self.assertEqual(certify._signed("!fusion"), "(deny p-fusion)")
            self.assertRaises(ValueError, certify._signed, "suffered(icon,human)")
        self.assertRaises(ValueError, certify._signed, "fusion()")

    def test_suffering(self):
        s = dialogue.Session()
        s.turn("C uses 431")
        self.assertIn("AMBIGUOUS", s.turn("C + God suffered")[0])
        self.assertIn("ILL-TYPED", s.turn("C + suffered(icon,human)")[0])
        self.assertFalse(s.voices["C"].claims)
        self.assertFalse(s.samples)
        s.turn("C read suffering flesh")
        flesh = s.turn("C ? God suffered")
        self.assertEqual(flesh[0], "SUPPORTED  suffered(word,human)")
        self.assertIn("passion", flesh[1])
        s.turn("C read suffering divinity")
        self.assertEqual(s.turn("C ? God suffered")[0], "OPPOSED  suffered(word,divine)")
        s.turn("C uses Nestorius")
        self.assertEqual(s.turn("C ? suffered(word,human)"), ["OPEN  suffered(word,human)"])
