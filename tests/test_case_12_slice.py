"""Which grants suffice for the selected proofs after Reader's objection?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


HEALED = "(affirm (p-healed t-intellect))"
REQUIRES = "(affirm (p-requires t-intellect))"
OBJECTION = "(deny (p-mind t-word))"


class GregorySliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def assertGrants(self, source, *expected):
        grants = [line.split(" : Grants ")[1] for line in source.splitlines()
                  if " : Grants " in line]
        self.assertCountEqual(grants, expected)

    def test_reduction_after_discharge_changes_the_blocking_premise(self):
        full = certify.session_slice(self.rows, 133)
        self.assertEqual(full, certify.session_slice(self.rows, 133, reduce_grants=False))
        self.assertGrants(full, f"(local {HEALED})", f"(local {REQUIRES})")
        self.assertIn(f"absent-2 : Derive Grants {OBJECTION} → ⊥", full)
        self.assertIn("absent-5 (rule-healing _ h) = absent-2 h", full)
        self.assertIn("answer-133 = proof-3 , absent-5", full)

        reduced = certify.session_slice(iter(self.rows), 133, "Reduced", reduce_grants=True)
        self.assertGrants(reduced, f"(local {HEALED})")
        self.assertIn("proof-1 = given input-1", reduced)
        self.assertIn(f"absent-2 : Derive Grants {REQUIRES} → ⊥", reduced)
        self.assertIn("absent-2 (from-Gregory101-2 ())", reduced)
        self.assertIn("absent-3 (rule-healing h _) = absent-2 h", reduced)
        self.assertNotIn("(rule-healing _ h)", reduced)
        self.assertIn("answer-133 = proof-1 , absent-3", reduced)
        for source in (full, reduced):
            self.assertIn(f"answer-133 : Status Grants {HEALED} supported", source)

    def test_clash_retains_the_grants_for_both_signs_of_healing(self):
        source = certify.session_slice(self.rows, 131, reduce_grants=True)
        self.assertGrants(source, f"(local {OBJECTION})", f"(local {HEALED})",
                          f"(local {REQUIRES})")
        self.assertIn("proof-4 = rule-healing proof-2 proof-3", source)
        self.assertIn(f"answer-131 : Status Grants {HEALED} both", source)
        self.assertIn("answer-131 = proof-1 , proof-4", source)

    def test_letter_is_needed_for_mind_but_healing_stays_open_without_it(self):
        healing = certify.session_slice(self.rows, 135, reduce_grants=True)
        self.assertGrants(healing)
        self.assertIn(f"answer-135 : Status Grants {HEALED} unsettled", healing)
        self.assertIn("answer-135 = absent-1 , absent-3", healing)

        pooled = certify.session_slice(self.rows, 137, reduce_grants=True)
        self.assertGrants(pooled, "(book d-Gregory101)")
        self.assertIn("proof-1 = from-Gregory101-1 read-Gregory101", pooled)
        self.assertIn("answer-137 : Status Grants (affirm (p-mind t-word)) supported", pooled)

    def test_later_rows_still_use_the_full_scope(self):
        docs, assumptions, *_ = self.rows[132]
        later = (docs, assumptions, "requires(intellect)", "supported", "maxim")
        rows = [self.rows[132], later]
        self.assertEqual(certify.session_slice(rows[:1], 1, reduce_grants=True),
                         certify.session_slice(iter(rows), 1, reduce_grants=True))
        rows[1] = (*later[:3], "open", "stale")
        with self.assertRaisesRegex(ValueError, "sample 2.*derived 'supported'"):
            certify.session_slice(iter(rows), 1, reduce_grants=True)

    def test_registered_modules_are_unchanged(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
