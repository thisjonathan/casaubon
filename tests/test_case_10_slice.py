"""Which grants does the chosen proof of the Marian title use?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA, ROOT


TITLE = "(p-theotokos t-mary)"
ORIGIN = "(p-originates t-mary t-divine)"


class PremisesSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_default_and_later_validation_keep_the_original_context(self):
        pinned = (AGDA / "Sessions.agda").read_bytes()
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), pinned)
        full = certify.session_slice(self.rows, 91)
        self.assertEqual(full, certify.session_slice(self.rows, 91, reduce_grants=False))
        self.assertEqual(full.count(": Grants (local "), 2)
        self.assertIn("absent-3 (rule-birth _ h) = absent-2 h", full)
        self.assertIn("answer-91 = absent-4 , absent-5", full)

        # A later row in B's scope still has the divinity grant.
        row = self.rows[90]
        stale = (*row[:2], "god(word)", "open", "trial")
        for reduce in (False, True):
            with self.subTest(reduce=reduce), self.assertRaisesRegex(
                    ValueError, "sample 2: .*expected 'open', derived 'supported'"):
                certify.session_slice(iter([row, stale]), 1, reduce_grants=reduce)

    def test_divinity_alone_can_be_dropped_from_the_open_title(self):
        full = certify.session_slice(self.rows, 88)
        self.assertEqual(full.count(": Grants ("), 1)
        self.assertIn("input-1 : Grants (local (affirm (p-god t-word)))", full)

        source = certify.session_slice(iter(self.rows), 88, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        self.assertIn(f"absent-3 : Derive Grants (affirm {TITLE}) → ⊥", source)
        self.assertIn(f"absent-4 : Derive Grants (deny {TITLE}) → ⊥", source)
        self.assertIn(f"answer-88 : Status Grants (affirm {TITLE}) unsettled", source)
        self.assertIn("answer-88 = absent-3 , absent-4", source)

    def test_empty_context_blocks_birth_at_identity(self):
        source = certify.session_slice(iter(self.rows), 91, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        self.assertIn("absent-1 : Derive Grants (affirm (p-sameperson t-child t-word)) → ⊥", source)
        self.assertIn("absent-2 (rule-birth h _) = absent-1 h", source)
        self.assertIn("absent-3 (rule-title h _) = absent-2 h", source)
        self.assertIn(f"absent-4 : Derive Grants (deny {TITLE}) → ⊥", source)
        self.assertIn(f"answer-91 : Status Grants (affirm {TITLE}) unsettled", source)
        self.assertIn("answer-91 = absent-3 , absent-4", source)

    def test_origin_needs_neither_the_title_proof_nor_its_denial(self):
        self.assertEqual(self.rows[94][:2], self.rows[95][:2])
        self.assertEqual(certify.session_slice(self.rows, 96).count(": Grants ("), 4)
        source = certify.session_slice(self.rows, 96, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        self.assertIn(f"absent-1 : Derive Grants (affirm {ORIGIN}) → ⊥", source)
        self.assertIn(f"absent-2 : Derive Grants (deny {ORIGIN}) → ⊥", source)
        self.assertIn("absent-2 (from-431-5 ())", source)
        self.assertIn(f"answer-96 : Status Grants (affirm {ORIGIN}) unsettled", source)
        self.assertIn("answer-96 = absent-1 , absent-2", source)

    def test_opposition_keeps_only_the_signed_denial(self):
        lines = (ROOT / "sources/10-premises/dialogue.txt").read_text(encoding="utf-8").splitlines()
        # Line 5 keeps B in the pool even when line 4 is deleted.
        # With identity alone from B, reduction must also change the birth blocker.
        for moves, grants in (((2, 4, 5, 12, 13), ("!theotokos(mary)", "god(word)")),
                              ((2, 5, 12, 13), ("!theotokos(mary)",)),
                              ((2, 8, 12, 13), ("!theotokos(mary)", "sameperson(child,word)"))):
            with self.subTest(moves=moves):
                rows = dialogue.run([lines[i - 1] for i in moves], quiet=True).samples
                self.assertEqual(rows[-1][:4], ((), grants, "theotokos(mary)", "opposed"))
                n = len(rows)
                if 8 in moves:
                    full = certify.session_slice(rows, n)
                    self.assertIn("absent-3 (rule-birth _ h) = absent-2 h", full)
                    self.assertIn("proof-5 = given input-1", full)
                source = certify.session_slice(rows, n, reduce_grants=True)
                self.assertEqual(source.count(": Grants ("), 1)
                self.assertIn(f"input-1 : Grants (local (deny {TITLE}))", source)
                self.assertIn("absent-2 (rule-birth h _) = absent-1 h", source)
                self.assertIn(f"absent-3 : Derive Grants (affirm {TITLE}) → ⊥", source)
                self.assertIn("absent-3 (rule-title h _) = absent-2 h", source)
                self.assertIn(f"proof-4 : Derive Grants (deny {TITLE})", source)
                self.assertIn("proof-4 = given input-1", source)
                self.assertIn(f"answer-{n} : Status Grants (affirm {TITLE}) opposed", source)
                self.assertIn(f"answer-{n} = absent-3 , proof-4", source)

    def test_pool_keeps_every_premise_of_both_roots(self):
        for n, count, verdict, right in ((93, 3, "supported", "absent-6"),
                                         (95, 4, "both", "proof-6")):
            with self.subTest(answer=n):
                self.assertEqual(certify.session_slice(self.rows, n).count(": Grants ("), count)
                source = certify.session_slice(self.rows, n, reduce_grants=True)
                self.assertEqual(source.count(": Grants (local "), count)
                self.assertIn("(local (affirm (p-born t-child t-mary t-human)))", source)
                self.assertIn("(local (affirm (p-god t-word)))", source)
                self.assertIn("(local (affirm (p-sameperson t-child t-word)))", source)
                if n == 95:
                    self.assertIn(f"input-1 : Grants (local (deny {TITLE}))", source)
                    self.assertIn("proof-6 = given input-1", source)
                self.assertIn("proof-3 = rule-birth proof-1 proof-2", source)
                self.assertIn("proof-5 = rule-title proof-3 proof-4", source)
                self.assertIn(f"answer-{n} : Status Grants (affirm {TITLE}) {verdict}", source)
                self.assertIn(f"answer-{n} = proof-5 , {right}", source)

    def test_whole_book_can_also_supply_the_chosen_local_premise(self):
        # Reduction follows the chosen proof. Even inclusion minimality can fail
        # when a retained book supplies the same claim as a preferred local.
        rows = dialogue.run(["A uses 431", "A + god(word)", "A ? theotokos(mary)"],
                            quiet=True).samples
        chosen = certify.session_slice(rows, 2, reduce_grants=True)
        self.assertEqual(chosen.count(": Grants ("), 2)
        self.assertIn("read-431 : Grants (book d-431)", chosen)
        self.assertIn("proof-1 = from-431-1 read-431", chosen)
        self.assertIn("proof-2 = from-431-3 read-431", chosen)
        self.assertIn("input-1 : Grants (local (affirm (p-god t-word)))", chosen)
        self.assertIn("proof-4 = given input-1", chosen)
        self.assertIn(f"answer-2 : Status Grants (affirm {TITLE}) supported", chosen)

        rows = dialogue.run(["A uses 431", "A ? theotokos(mary)"], quiet=True).samples
        alone = certify.session_slice(rows, 1, reduce_grants=True)
        self.assertEqual(alone.count(": Grants ("), 1)
        self.assertIn("read-431 : Grants (book d-431)", alone)
        self.assertIn("proof-4 = from-431-2 read-431", alone)
        self.assertIn(f"answer-1 : Status Grants (affirm {TITLE}) supported", alone)
