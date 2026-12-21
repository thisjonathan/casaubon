"""Which witnesses carry the two signs of the Florence answer?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


JOINT = "(p-jointorigin t-spirit t-father t-word)"
SOLE = "(p-soleorigin t-spirit t-father)"


class FlorenceSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_default_keeps_the_pool_and_validates_later_rows(self):
        pinned = (AGDA / "Sessions.agda").read_bytes()
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), pinned)
        # The restored pool shares these lemmas, but answer 85 belongs to another turn.
        header = pinned[:pinned.index(b"module Scope-1 where")]
        start = pinned.index(b"module Scope-19 where")
        end = pinned.index(b"\n", pinned.index(b"  answer-82 =", start)) + 1
        expected = header.replace(b"module Sessions where", b"module Slice where") + pinned[start:end]
        full = certify.session_slice(self.rows, 82)
        self.assertEqual(full.encode(), expected)
        self.assertEqual(full, certify.session_slice(self.rows, 82, reduce_grants=False))
        self.assertIn("read-381 : Grants (book d-381)", full)

        # Only the creed supplies shared worship in this pool.
        stale = (*self.rows[81][:2], "coworship(spirit)", "open", "stale")
        for reduce in (False, True):
            with self.subTest(reduce=reduce), self.assertRaisesRegex(
                    ValueError, "sample 2: .*expected 'open', derived 'supported'"):
                certify.session_slice(iter([self.rows[81], stale]), 1, reduce_grants=reduce)

    def test_florence_alone_supports_joint_origin(self):
        source = certify.session_slice(iter(self.rows), 82, "Florence82", reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-1439 : Grants (book d-1439)", source)
        self.assertNotIn("read-381", source)
        self.assertIn("proof-1 = from-1439-1 read-1439", source)
        self.assertIn(f"absent-2 : Derive Grants (affirm {SOLE}) → ⊥", source)
        self.assertIn("absent-2 (given ())", source)
        self.assertIn(f"absent-3 : Derive Grants (deny {JOINT}) → ⊥", source)
        self.assertIn("absent-3 (given ())", source)
        self.assertIn("absent-3 (rule-solejoint h) = absent-2 h", source)
        self.assertIn(f"answer-82 : Status Grants (affirm {JOINT}) supported", source)
        self.assertIn("answer-82 = proof-1 , absent-3", source)

    def test_sole_origin_supplies_a_derivation_of_the_denial(self):
        source = certify.session_slice(self.rows, 84, "Florence84", reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn("read-1439 : Grants (book d-1439)", source)
        self.assertNotIn("read-381", source)
        self.assertIn(f"input-1 : Grants (local (affirm {SOLE}))", source)
        self.assertIn("proof-1 = from-1439-1 read-1439", source)
        self.assertIn("proof-2 = given input-1", source)
        self.assertIn("proof-3 = rule-solejoint proof-2", source)
        self.assertIn(f"answer-84 : Status Grants (affirm {JOINT}) both", source)
        self.assertIn("answer-84 = proof-1 , proof-3", source)

    def test_open_exclusivity_rebuilds_both_absences_without_grants(self):
        full = certify.session_slice(self.rows, 78)
        self.assertIn("read-381 : Grants (book d-381)", full)
        self.assertIn("answer-78 = absent-7 , absent-9", full)
        source = certify.session_slice(self.rows, 78, "Florence78", reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        self.assertIn(f"absent-1 : Derive Grants (affirm {SOLE}) → ⊥", source)
        self.assertIn(f"absent-3 : Derive Grants (deny {SOLE}) → ⊥", source)
        self.assertIn("absent-2 (from-1439-1 ())", source)
        self.assertIn("absent-2 (from-Augustine5-2 ())", source)
        self.assertIn("absent-3 (rule-jointnotsole h) = absent-2 h", source)
        self.assertIn(f"answer-78 : Status Grants (affirm {SOLE}) unsettled", source)
        self.assertIn("answer-78 = absent-1 , absent-3", source)

    def test_pooled_father_survives_removing_the_selected_book(self):
        # The selected leaves suffice, but Florence supplies another proof.
        def pooled(greek_book, expected_books):
            rows = dialogue.run([
                f"GreekText uses {greek_book}",
                "UnionText uses 1439",
                "GreekText&UnionText ? proceeds(spirit,father)",
            ], quiet=True).samples
            self.assertEqual(rows[0][:4], (expected_books, (), "proceeds(spirit,father)", "supported"))
            return certify.session_slice(rows, 1, reduce_grants=True)

        direct = pooled("381", ("381", "1439"))
        self.assertIn("proof-1 = from-381-6 read-381", direct)
        self.assertNotIn("read-1439", direct)
        self.assertIn("answer-1 = proof-1 , absent-2", direct)

        inferred = pooled("none", ("1439",))
        self.assertNotIn("read-381", inferred)
        self.assertIn("proof-1 = from-1439-1 read-1439", inferred)
        self.assertIn("proof-2 = rule-jointfather proof-1", inferred)
        self.assertIn("answer-1 = proof-2 , absent-3", inferred)

    def test_selected_proof_can_prefer_a_local_to_the_same_book_clause(self):
        self.assertIn("minimize_grants", signature(certify.session_slice).parameters)
        joint = "jointorigin(spirit,father,word)"
        rows = dialogue.run(["A uses 1439", f"A + {joint}", f"A ? {joint}"], quiet=True).samples
        chosen = certify.session_slice(rows, 2, reduce_grants=True)
        self.assertIn("proof-1 = given input-1", chosen)
        self.assertNotIn("read-1439", chosen)
        alternative = certify.session_slice(rows, 2, minimize_grants=True)
        self.assertIn("proof-1 = from-1439-1 read-1439", alternative)
        self.assertNotIn("input-1", alternative)
