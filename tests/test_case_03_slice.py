"""A selected proof gives a sufficient context for one Constantinople answer."""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class ConstantinopleSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_letter_denies_creation_and_affirmation_is_impossible(self):
        full = certify.session_slice(self.rows, 20)
        self.assertEqual(full, certify.session_slice(self.rows, 20, reduce_grants=False))
        self.assertIn("read-381 : Grants (book d-381)", full)
        self.assertIn("read-382 : Grants (book d-382)", full)

        source = certify.session_slice(iter(self.rows), 20, reduce_grants=True)
        self.assertNotIn("read-381", source)
        self.assertIn("read-382 : Grants (book d-382)", source)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("absent-1 : Derive Grants (affirm (p-created t-spirit)) → ⊥", source)
        self.assertIn("absent-1 (given ())", source)
        self.assertIn("proof-2 : Derive Grants (deny (p-created t-spirit))", source)
        self.assertIn("proof-2 = from-382-3 read-382", source)
        self.assertIn("answer-20 : Status Grants (affirm (p-created t-spirit)) opposed", source)
        self.assertIn("answer-20 = absent-1 , proof-2", source)

    def test_open_rebuilds_both_absences_without_the_creed(self):
        full = certify.session_slice(self.rows, 16)
        self.assertIn("read-381 : Grants", full)
        self.assertIn("answer-16 = absent-3 , absent-4", full)
        source = certify.session_slice(self.rows, 16, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        for n, sign in enumerate(("affirm", "deny"), 1):
            self.assertIn(f"absent-{n} : Derive Grants ({sign} (p-created t-spirit)) → ⊥", source)
            self.assertIn(f"absent-{n} (given ())", source)
        self.assertIn("absent-2 (from-382-3 ())", source)
        self.assertIn("absent-2 (from-Quicumque-3 ())", source)
        self.assertIn("answer-16 : Status Grants (affirm (p-created t-spirit)) unsettled", source)
        self.assertIn("answer-16 = absent-1 , absent-2", source)

    def test_same_essence_selects_the_creed_but_the_letter_also_suffices(self):
        full = certify.session_slice(self.rows, 22)
        self.assertIn("read-382 : Grants", full)
        self.assertIn("proof-5 = from-381-3 read-381", full)
        source = certify.session_slice(self.rows, 22, reduce_grants=True)
        self.assertIn("read-381 : Grants (book d-381)", source)
        self.assertNotIn("read-382", source)
        self.assertIn("proof-1 = from-381-3 read-381", source)
        self.assertIn("answer-22 = proof-1 , absent-2", source)

        trial = dialogue.run(["A uses 382", "A ? sameessence(word,father)"], quiet=True).samples
        self.assertEqual(trial[0][:4], (("382",), (), "sameessence(word,father)", "supported"))
        other = certify.session_slice(trial, 1, reduce_grants=True)
        self.assertIn("proof-1 = from-382-4 read-382", other)
        self.assertIn("answer-1 = proof-1 , absent-2", other)
        for certificate in (source, other):
            self.assertIn("absent-2 : Derive Grants (deny (p-sameessence t-word t-father)) → ⊥",
                          certificate)

    def test_negative_query_is_opposed_by_the_letters_affirmation(self):
        self.assertEqual(self.rows[22][:4], (("381", "382"), (), "!mind(word)", "opposed"))
        source = certify.session_slice(self.rows, 23, reduce_grants=True)
        self.assertNotIn("read-381", source)
        self.assertIn("read-382 : Grants (book d-382)", source)
        self.assertIn("absent-1 : Derive Grants (deny (p-mind t-word)) → ⊥", source)
        self.assertIn("absent-1 (given ())", source)
        self.assertIn("proof-2 : Derive Grants (affirm (p-mind t-word))", source)
        self.assertIn("proof-2 = from-382-6 read-382", source)
        self.assertIn("answer-23 : Status Grants (deny (p-mind t-word)) opposed", source)
        self.assertIn("answer-23 = absent-1 , proof-2", source)

    def test_local_affirmation_and_letter_denial_survive_together(self):
        trial = dialogue.run(["use 381", "A uses 382", "A + created(spirit)"], quiet=True).samples
        self.assertEqual([row[3] for row in trial], ["opposed", "both"])
        source = certify.session_slice(trial, 2, reduce_grants=True)
        self.assertNotIn("read-381", source)
        self.assertIn("read-382 : Grants (book d-382)", source)
        self.assertIn("input-1 : Grants (local (affirm (p-created t-spirit)))", source)
        self.assertIn("proof-1 = given input-1", source)
        self.assertIn("proof-2 = from-382-3 read-382", source)
        self.assertIn("answer-2 : Status Grants (affirm (p-created t-spirit)) both", source)
        self.assertIn("answer-2 = proof-1 , proof-2", source)

    def test_later_validation_still_has_the_creed_in_the_shared_scope(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        # Only 381 grants worship. The false verdict would pass in the reduced scope.
        books, locals_, *_ = self.rows[19]
        self.rows.append((books, locals_, "coworship(spirit)", "open", "trial"))
        with self.assertRaisesRegex(ValueError, f"sample {len(self.rows)}: .*derived 'supported'"):
            certify.session_slice(iter(self.rows), 20, reduce_grants=True)
