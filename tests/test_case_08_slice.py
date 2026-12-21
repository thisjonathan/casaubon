"""Which grants does the verdict about honour still need?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class ImageSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("minimize_grants", signature(certify.session_slice).parameters)

    def test_book_replaces_the_chosen_local_representation(self):
        rows = dialogue.run(["use 787", "A + represents(icon,word)", "A by honour"],
                            quiet=True).samples
        self.assertEqual(rows[-1][2:4], ("honourreaches(icon,word)", "supported"))
        full = certify.session_slice(rows, 2)
        self.assertEqual(full, certify.session_slice(rows, 2, minimize_grants=False))
        self.assertEqual(full, certify.session_slice(rows, 2, reduce_grants=True))
        self.assertIn("read-787 : Grants (book d-787)", full)
        self.assertIn("input-1 : Grants (local (affirm (p-represents t-icon t-word)))", full)
        self.assertIn("proof-1 = given input-1", full)

        source = certify.session_slice(iter(rows), 2, minimize_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-787 : Grants (book d-787)", source)
        self.assertNotIn("input-1", source)
        self.assertIn("proof-1 = from-787-1 read-787", source)
        self.assertIn("proof-2 = from-787-2 read-787", source)
        self.assertIn("proof-3 = rule-honour proof-1 proof-2", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-honourreaches t-icon t-word)) → ⊥", source)
        self.assertIn("absent-4 (given ())", source)
        self.assertIn("answer-2 = proof-3 , absent-4", source)

    def test_four_locals_leave_only_the_two_premises(self):
        rows = dialogue.run(["use none", "A + represents(icon,word)",
                             "A + permitted(veneration,icon)", "A + !permitted(latria,icon)",
                             "A + depictable(word,human)", "A by honour"], quiet=True).samples
        source = certify.session_slice(rows, 5, minimize_grants=True)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn("input-1 : Grants (local (affirm (p-permitted t-veneration t-icon)))", source)
        self.assertIn("input-2 : Grants (local (affirm (p-represents t-icon t-word)))", source)
        self.assertIn("proof-1 = given input-2", source)
        self.assertIn("proof-2 = given input-1", source)
        self.assertIn("proof-3 = rule-honour proof-1 proof-2", source)
        self.assertIn("answer-5 = proof-3 , absent-4", source)

        # Both locals together also suffice, so the deletion order matters.
        trial = [(("787",), *rows[-1][1:])]
        self.assertIn("read-787 : Grants", certify.session_slice(trial, 1, minimize_grants=True))

    def test_father_needs_no_grants_and_later_rows_still_use_the_book(self):
        rows = dialogue.examples()
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        source = certify.session_slice(rows, 75, minimize_grants=True)
        self.assertNotIn(": Grants (", source)
        for i, sign in enumerate(("affirm", "deny"), 1):
            self.assertIn(f"absent-{i} : Derive Grants ({sign} (p-honourreaches t-icon t-father)) → ⊥",
                          source)
            self.assertIn(f"absent-{i} (given ())", source)
        self.assertIn("answer-75 = absent-1 , absent-2", source)
        stale = (*rows[73][:3], "open", "stale")
        with self.assertRaisesRegex(ValueError, "sample 2: .*expected 'open', derived 'supported'"):
            certify.session_slice(iter([rows[74], stale]), 1, minimize_grants=True)

    def test_both_keeps_the_book_and_the_local_denial(self):
        rows = dialogue.run(["use 787", "A + represents(icon,word)",
                             "A + !honourreaches(icon,word)"], quiet=True).samples
        self.assertEqual(rows[-1][2:4], ("honourreaches(icon,word)", "both"))
        source = certify.session_slice(rows, 3, minimize_grants=True)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn("read-787 : Grants (book d-787)", source)
        self.assertIn("input-1 : Grants (local (deny (p-honourreaches t-icon t-word)))", source)
        self.assertIn("proof-3 = rule-honour proof-1 proof-2", source)
        self.assertIn("proof-4 = given input-1", source)
        self.assertIn("answer-3 = proof-3 , proof-4", source)

    def test_minimization_is_a_separate_boolean_option(self):
        with self.assertRaisesRegex(ValueError, "minimize_grants"):
            certify.session_slice([], 1, minimize_grants=1)
        with self.assertRaisesRegex(ValueError, "reduce_grants.*minimize_grants"):
            certify.session_slice([], 1, reduce_grants=True, minimize_grants=True)
