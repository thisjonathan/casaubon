"""Which half of the pooled dispute needs the one-will assumption?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


BOOK = "    read-681 : Grants (book d-681)"
ONE_WILL = "    input-1 : Grants (local (affirm (p-count t-naturalwills t-one)))"
ONE_OPERATION = "    input-1 : Grants (local (affirm (p-count t-operations t-one)))"


def stale_context(rows):
    """Agda negative control, keeping the old elimination of given ()."""
    source = certify.session_slice(rows, 118, "Stale", reduce_grants=True)
    return source.replace(BOOK, BOOK + "\n" + ONE_OPERATION, 1)


class CounterpositionSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_label_records_the_selection_and_original_grant_count(self):
        self.assertIn("label_context", signature(certify.session_slice).parameters)
        for options, label in (
                ({}, "Full context (2 of 2 grants)"),
                ({"reduce_grants": True}, "Reduced context by proof leaves (1 of 2 grants)"),
                ({"minimize_grants": True}, "Inclusion-minimal context (1 of 2 grants)")):
            with self.subTest(label=label):
                plain = certify.session_slice(self.rows, 118, **options)
                labeled = certify.session_slice(iter(self.rows), 118, label_context=True, **options)
                comment = f"-- {label}\n"
                self.assertIn(comment + "module Scope-37 where", labeled)
                self.assertEqual(labeled.replace(comment, "", 1), plain)
        with self.assertRaisesRegex(ValueError, "label_context"):
            certify.session_slice(self.rows, 118, label_context=1)

    def test_two_operations_without_the_one_will(self):
        full = certify.session_slice(self.rows, 118)
        self.assertEqual(full, certify.session_slice(self.rows, 118, reduce_grants=False))
        self.assertIn(BOOK, full)
        self.assertIn(ONE_WILL, full)
        self.assertIn("answer-118 = proof-4 , absent-7", full)
        source = certify.session_slice(iter(self.rows), 118, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn(BOOK, source)
        self.assertNotIn(ONE_WILL, source)
        self.assertIn("proof-1 = from-681-8 read-681", source)
        for n, count in ((2, "One"), (3, "Three")):
            self.assertIn(f"absent-{n} : Derive Grants (affirm (p-count t-operations "
                          f"t-{count.lower()})) → ⊥", source)
            self.assertIn(f"absent-4 (rule-operations{count}ExcludesTwo h) = absent-{n} h", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-operations t-two)) → ⊥", source)
        self.assertIn("answer-118 : Status Grants (affirm (p-count t-operations t-two)) supported",
                      source)
        self.assertIn("answer-118 = proof-1 , absent-4", source)

    def test_one_operation_supplies_the_denial_of_two(self):
        self.assertEqual(self.rows[117][2], self.rows[119][2])
        source = certify.session_slice(iter(self.rows), 120, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn(BOOK, source)
        self.assertIn(ONE_OPERATION, source)
        self.assertIn("proof-1 = from-681-8 read-681", source)
        self.assertIn("proof-2 = given input-1", source)
        self.assertIn("proof-3 = rule-operationsOneExcludesTwo proof-2", source)
        self.assertIn("answer-120 : Status Grants (affirm (p-count t-operations t-two)) both",
                      source)
        self.assertIn("answer-120 = proof-1 , proof-3", source)

    def test_two_wills_still_needs_both_grants(self):
        self.assertEqual(self.rows[116][:2], self.rows[117][:2])
        source = certify.session_slice(self.rows, 117, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn(BOOK, source)
        self.assertIn(ONE_WILL, source)
        self.assertIn("proof-1 = from-681-7 read-681", source)
        self.assertIn("proof-2 = given input-1", source)
        self.assertIn("proof-3 = rule-naturalwillsOneExcludesTwo proof-2", source)
        self.assertIn("answer-117 = proof-1 , proof-3", source)

    def test_prior_before_and_after_commitment(self):
        empty = certify.session_slice(self.rows, 99, reduce_grants=True)
        self.assertNotIn(": Grants (", empty)
        for n, sign in ((1, "affirm"), (2, "deny")):
            self.assertIn(f"absent-{n} : Derive Grants ({sign} (p-beforeages t-word)) → ⊥", empty)
            self.assertIn(f"absent-{n} (given ())", empty)
        self.assertIn("answer-99 : Status Grants (affirm (p-beforeages t-word)) unsettled", empty)
        self.assertIn("answer-99 = absent-1 , absent-2", empty)
        full = certify.session_slice(self.rows, 100)
        self.assertIn("input-1 : Grants (local (affirm (p-beforeages t-word)))", full)
        self.assertIn("proof-1 = given input-2", full)
        source = certify.session_slice(self.rows, 100, reduce_grants=True)
        self.assertNotIn("t-beforeages", source)
        self.assertNotIn("p-beforeages", source)
        self.assertNotIn("input-2", source)
        self.assertEqual(source.count(": Grants ("), 2)
        self.assertIn("input-1 : Grants (local (affirm (p-priorabsence t-word)))", source)
        self.assertIn("proof-1 = given input-1", source)
        self.assertIn("proof-2 = from-325-5 read-325", source)
        self.assertIn("answer-100 = proof-1 , proof-2", source)

    def test_later_row_still_checks_the_original_scope(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        stale = (*self.rows[116][:3], "supported", "missing objection")
        with self.assertRaisesRegex(ValueError, "sample 2: .*expected 'supported', derived 'both'"):
            certify.session_slice(iter([self.rows[117], stale]), 1, reduce_grants=True)
        with self.assertRaisesRegex(ValueError, "sample 1: .*expected 'supported', derived 'both'"):
            certify.session_slice(iter([stale, self.rows[117]]), 2, reduce_grants=True)

    def test_one_operation_invalidates_the_old_absence(self):
        stale = stale_context(self.rows)
        self.assertIn(ONE_OPERATION, stale)
        self.assertIn("absent-2 (given ())", stale)
        books, _, query, verdict, note = self.rows[117]
        trial = (books, ("count(operations,one)",), query, verdict, note)
        with self.assertRaisesRegex(ValueError, "expected 'supported', derived 'both'"):
            certify.session_slice([trial], 1, reduce_grants=True)
        rebuilt = certify.session_slice([(*trial[:3], "both", note)], 1, reduce_grants=True)
        self.assertIn("proof-2 = given input-1", rebuilt)
        self.assertIn("proof-3 = rule-operationsOneExcludesTwo proof-2", rebuilt)
        self.assertIn("answer-1 = proof-1 , proof-3", rebuilt)
