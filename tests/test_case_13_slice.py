"""Selected proof support for the count of principles in case 13."""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


TWO = "(affirm (p-count t-principles t-two))"
AUGUSTINE = "read-Augustine5 : Grants (book d-Augustine5)"
CREED = "read-Quicumque : Grants (book d-Quicumque)"


class ProcessionSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_after_discharge_only_augustine_supplies_the_denial(self):
        full = certify.session_slice(self.rows, 150)
        self.assertEqual(full, certify.session_slice(self.rows, 150, reduce_grants=False))
        self.assertIn(AUGUSTINE, full)
        self.assertIn(CREED, full)
        reduced = certify.session_slice(iter(self.rows), 150, reduce_grants=True)
        self.assertEqual(reduced.count(": Grants ("), 1)
        self.assertIn(AUGUSTINE, reduced)
        self.assertNotIn("read-Quicumque", reduced)
        self.assertIn(f"absent-1 : Derive Grants {TWO} → ⊥", reduced)
        self.assertIn("absent-1 (given ())", reduced)
        self.assertIn("proof-2 = from-Augustine5-1 read-Augustine5", reduced)
        self.assertIn("proof-3 = rule-principlesOneExcludesTwo proof-2", reduced)
        self.assertIn(f"answer-150 : Status Grants {TWO} opposed", reduced)
        self.assertIn("answer-150 = absent-1 , proof-3", reduced)

    def test_trial_affirmation_and_augustine_survive_together(self):
        reduced = certify.session_slice(self.rows, 149, reduce_grants=True)
        self.assertEqual(reduced.count(": Grants ("), 2)
        self.assertIn(AUGUSTINE, reduced)
        self.assertNotIn("read-Quicumque", reduced)
        self.assertIn(f"input-1 : Grants (local {TWO})", reduced)
        self.assertIn("proof-1 = given input-1", reduced)
        self.assertIn("proof-2 = from-Augustine5-1 read-Augustine5", reduced)
        self.assertIn("proof-3 = rule-principlesOneExcludesTwo proof-2", reduced)
        self.assertIn(f"answer-149 : Status Grants {TWO} both", reduced)
        self.assertIn("answer-149 = proof-1 , proof-3", reduced)

    def test_creed_leaves_both_signs_open(self):
        reduced = certify.session_slice(self.rows, 144, reduce_grants=True)
        self.assertIn("data Grants : Grant → Set where\n\n", reduced)
        self.assertNotIn(": Grants (", reduced)
        self.assertIn(f"absent-1 : Derive Grants {TWO} → ⊥", reduced)
        self.assertIn("absent-1 (given ())", reduced)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-principles t-two)) → ⊥", reduced)
        self.assertIn("absent-4 (given ())", reduced)
        self.assertIn("absent-4 (rule-principlesOneExcludesTwo h) = absent-2 h", reduced)
        self.assertIn("absent-4 (rule-principlesThreeExcludesTwo h) = absent-3 h", reduced)
        self.assertIn(f"answer-144 : Status Grants {TWO} unsettled", reduced)
        self.assertIn("answer-144 = absent-1 , absent-4", reduced)

    def test_rebuild_renumbers_sorted_distinct_locals(self):
        books, _, query, verdict, note = self.rows[148]
        trial = (books * 2, (query, "!created(spirit)", query), query, verdict, note)
        full = certify.session_slice([trial], 1)
        self.assertIn("proof-1 = given input-2", full)
        reduced = certify.session_slice([trial], 1, reduce_grants=True)
        expected = certify.sessions([(("Augustine5",), (query,), query, verdict, note)], "Slice")
        self.assertEqual(reduced, expected)
        self.assertIn("proof-1 = given input-1", reduced)

    def test_later_question_still_has_the_creeds_denial_of_creation(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        books, locals_, *_ = self.rows[149]
        stale = (books, locals_, "created(spirit)", "open", "creed omitted")
        with self.assertRaisesRegex(ValueError, "sample 151: .*expected 'open', derived 'opposed'"):
            certify.session_slice(iter([*self.rows, stale]), 150, reduce_grants=True)
