"""Grant reduction for the Alexandrian exchange and hypothetical controls."""
from inspect import signature
import unittest

from casaubon import certify, dialogue


class ReducedSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)

    def test_reduction_requires_a_boolean_before_consuming_rows(self):
        row = dialogue.examples()[12]
        for flag in ("False", "True", 0, 1, None):
            with self.subTest(flag=flag):
                rows = iter([row])
                with self.assertRaisesRegex(ValueError, "reduce_grants"):
                    certify.session_slice(rows, 1, reduce_grants=flag)
                self.assertIs(next(rows, None), row)

    def test_opposition_uses_only_the_book(self):
        rows = dialogue.examples()
        full = certify.session_slice(rows, 13)
        self.assertEqual(full, certify.session_slice(rows, 13, reduce_grants=False))
        self.assertIn("read-362 : Grants", full)
        self.assertIn("input-1 : Grants", full)
        source = certify.session_slice(iter(rows), 13, "Reduced", reduce_grants=True)
        self.assertIn("module Reduced where", source)
        self.assertIn("read-362 : Grants", source)
        self.assertNotIn("input-", source)
        self.assertIn("absent-1 : Derive Grants (affirm (p-count t-hypostases t-one)) → ⊥", source)
        self.assertIn("absent-1 (given ())", source)
        self.assertIn("proof-3 = from-362-2 read-362", source)
        self.assertIn("proof-4 = rule-hypostasesThreeExcludesOne proof-3", source)
        self.assertIn("answer-13 : Status Grants (affirm (p-count t-hypostases t-one)) opposed", source)
        self.assertIn("answer-13 = absent-1 , proof-4", source)

    def test_pooled_essence_local_is_chosen_over_available_book(self):
        rows = dialogue.examples()
        full = certify.session_slice(rows, 11)
        self.assertIn("read-362 : Grants", full)
        self.assertIn("proof-1 = given input-1", full)
        source = certify.session_slice(rows, 11, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("input-1 : Grants (local (affirm (p-count t-essences t-one)))", source)
        self.assertIn("proof-1 = given input-1", source)
        self.assertIn("answer-11 = proof-1 , absent-4", source)
        # The same answer also has a book-only witness.
        books, _, query, verdict, note = rows[10]
        alternative = certify.session_slice([(books, (), query, verdict, note)], 1,
                                            reduce_grants=True)
        self.assertIn("from-362-1 read-362", alternative)

    def test_pooled_local_is_renumbered(self):
        rows = dialogue.examples()
        self.assertIn("given input-2", certify.session_slice(rows, 12))
        source = certify.session_slice(rows, 12, reduce_grants=True)
        self.assertNotIn("read-", source)
        self.assertNotIn("input-2", source)
        self.assertIn("input-1 : Grants (local (affirm (p-count t-hypostases t-three)))", source)
        self.assertIn("proof-1 = given input-1", source)
        self.assertIn("answer-12 = proof-1 , absent-4", source)

    def test_open_rechecks_the_first_missing_premise(self):
        rows = [([], ["sameperson(child,word)"], "born(word,mary,human)", "open", "trial")]
        self.assertIn("(rule-birth _ h)", certify.session_slice(rows, 1))
        source = certify.session_slice(rows, 1, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        self.assertIn("(rule-birth h _) = absent-1 h", source)
        self.assertIn("answer-1 = absent-2 , absent-3", source)

    def test_both_keeps_both_signs(self):
        query = "count(hypostases,one)"
        rows = [(["362"], ["count(essences,one)", query], query, "both", "trial")]
        source = certify.session_slice(rows, 1, reduce_grants=True)
        self.assertNotIn("t-essences", source)
        self.assertIn("given input-1", source)
        self.assertIn("from-362-2 read-362", source)
        self.assertIn("rule-hypostasesThreeExcludesOne", source)
        self.assertIn("answer-1 = proof-1 , proof-4", source)

    def test_later_mismatch_is_rejected(self):
        rows = dialogue.examples()[:13]
        rows.append((*rows[-1][:3], "open", "wrong"))
        with self.assertRaisesRegex(ValueError, "sample 14.*derived .*opposed"):
            certify.session_slice(iter(rows), 13, reduce_grants=True)
