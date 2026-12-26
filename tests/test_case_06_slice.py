"""Which grants does a proof use when two rules can establish suffering?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class OneNatureSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(certify, "session_slice"))
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_fathers_suffering_stays_open_without_the_book(self):
        full = certify.session_slice(self.rows, 59)
        self.assertEqual(full, certify.session_slice(self.rows, 59, reduce_grants=False))
        self.assertIn("read-553 : Grants (book d-553)", full)
        self.assertIn("answer-59 = absent-21 , absent-22", full)

        source = certify.session_slice(iter(self.rows), 59, reduce_grants=True)
        self.assertNotIn(": Grants (", source)
        self.assertNotIn("read-553", source)
        for n, sign in enumerate(("affirm", "deny"), 1):
            self.assertIn(f"absent-{n} : Derive Grants ({sign} (p-suffered t-father t-human)) → ⊥",
                          source)
            self.assertIn(f"absent-{n} (given ())", source)
        self.assertIn("answer-59 : Status Grants (affirm (p-suffered t-father t-human)) unsettled",
                      source)
        self.assertIn("answer-59 = absent-1 , absent-2", source)

    def test_two_natures_keeps_the_book_and_blocks_both_rival_counts(self):
        source = certify.session_slice(self.rows, 55, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-553 : Grants (book d-553)", source)
        self.assertIn("proof-1 = from-553-10 read-553", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-natures t-two)) → ⊥", source)
        self.assertIn("absent-4 (given ())", source)
        for n, count in ((2, "one"), (3, "three")):
            self.assertIn(f"absent-{n} : Derive Grants (affirm (p-count t-natures t-{count})) → ⊥",
                          source)
            self.assertIn(f"absent-{n} (given ())", source)
            self.assertIn(f"absent-4 (rule-natures{count.title()}ExcludesTwo h) = absent-{n} h",
                          source)
        self.assertIn("answer-55 : Status Grants (affirm (p-count t-natures t-two)) supported",
                      source)
        self.assertIn("answer-55 = proof-1 , absent-4", source)

    def test_local_count_rebuilds_both_exclusions_after_dropping_fusion(self):
        # Asking about one first makes the full slice reuse its absence proof.
        rows = dialogue.run(["T - fusion", "T + count(natures,two)",
                             "T ? count(natures,one)", "T ? count(natures,two)"],
                            quiet=True).samples
        self.assertEqual(rows[-1][:4], ((), ("!fusion", "count(natures,two)"),
                                        "count(natures,two)", "supported"))
        full = certify.session_slice(rows, 4)
        self.assertIn("input-1 : Grants (local (deny p-fusion))", full)
        self.assertIn("proof-2 = given input-2", full)
        self.assertIn("absent-5 (rule-naturesOneExcludesTwo h) = absent-1 h", full)

        source = certify.session_slice(iter(rows), 4, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertNotIn("p-fusion", source)
        self.assertNotIn("input-2", source)
        self.assertIn("input-1 : Grants (local (affirm (p-count t-natures t-two)))", source)
        self.assertIn("proof-1 = given input-1", source)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-natures t-two)) → ⊥", source)
        self.assertIn("absent-4 (given ())", source)
        self.assertIn("absent-4 (rule-naturesOneExcludesTwo h) = absent-2 h", source)
        self.assertIn("absent-4 (rule-naturesThreeExcludesTwo h) = absent-3 h", source)
        self.assertIn("answer-4 : Status Grants (affirm (p-count t-natures t-two)) supported",
                      source)
        self.assertIn("answer-4 = proof-1 , absent-4", source)

    def test_open_passion_changes_blocking_premise_after_dropping_identity(self):
        rows = dialogue.run(["T + sameperson(child,word)", "T ? suffered(word,human)"],
                            quiet=True).samples
        self.assertEqual(rows[1][:4], ((), ("sameperson(child,word)",),
                                       "suffered(word,human)", "open"))
        full = certify.session_slice(rows, 2)
        self.assertIn("input-1 : Grants (local (affirm (p-sameperson t-child t-word)))", full)
        self.assertIn("absent-2 : Derive Grants (affirm (p-suffered t-child t-human)) → ⊥", full)
        self.assertIn("absent-4 (rule-passion _ h) = absent-2 h", full)

        reduced = certify.session_slice(rows, 2, reduce_grants=True)
        self.assertNotIn(": Grants (", reduced)
        self.assertIn("absent-1 : Derive Grants (affirm (p-sameperson t-child t-word)) → ⊥",
                      reduced)
        self.assertIn("absent-3 (rule-passion h _) = absent-1 h", reduced)

        for source, yes, no in ((full, 4, 5), (reduced, 3, 4)):
            self.assertIn(f"absent-{yes} : Derive Grants (affirm (p-suffered t-word t-human)) → ⊥",
                          source)
            self.assertIn(f"absent-{no} : Derive Grants (deny (p-suffered t-word t-human)) → ⊥",
                          source)
            self.assertIn("answer-2 : Status Grants (affirm (p-suffered t-word t-human)) unsettled",
                          source)
            self.assertIn(f"answer-2 = absent-{yes} , absent-{no}", source)

    def test_cross_drops_the_unused_identity_and_rebuilds_local_references(self):
        # Crucifixion sorts before identity. A third grant forces actual renumbering.
        moves = ["T + sameperson(child,word)", "T + crucified(word,human)",
                 "T ? suffered(word,human)"]
        for prefix, old in (([], 1), (["T - fusion"], 2)):
            with self.subTest(prefix=prefix):
                rows = dialogue.run(prefix + moves, quiet=True).samples
                n = len(rows)
                full = certify.session_slice(rows, n)
                self.assertIn("p-sameperson t-child t-word", full)
                self.assertIn(f"proof-3 = given input-{old}", full)
                source = certify.session_slice(rows, n, reduce_grants=True)
                self.assertEqual(source.count(": Grants ("), 1)
                self.assertNotIn("input-2", source)
                self.assertNotIn("p-sameperson", source)
                self.assertIn("input-1 : Grants (local (affirm (p-crucified t-word t-human)))",
                              source)
                self.assertIn("proof-2 = given input-1", source)
                self.assertIn("proof-3 = rule-cross proof-2", source)
                self.assertIn("absent-4 : Derive Grants (deny (p-suffered t-word t-human)) → ⊥",
                              source)
                self.assertIn("absent-4 (given ())", source)
                self.assertIn(f"answer-{n} : Status Grants (affirm (p-suffered t-word t-human)) supported",
                              source)
                self.assertIn(f"answer-{n} = proof-3 , absent-4", source)

    def test_selected_passion_proof_need_not_be_globally_minimal(self):
        # The first successful rule uses two grants. The book alone suffices by cross.
        trial = dialogue.run(["use 553", "T + suffered(child,human)",
                              "T ? suffered(word,human)"], quiet=True).samples
        self.assertEqual(trial[-1][2:4], self.rows[57][2:4])
        chosen = certify.session_slice(trial, 2, reduce_grants=True)
        self.assertEqual(chosen.count(": Grants ("), 2)
        self.assertIn("proof-1 = from-553-4 read-553", chosen)
        self.assertIn("proof-2 = given input-1", chosen)
        self.assertIn("proof-3 = rule-passion proof-1 proof-2", chosen)
        alternative = certify.session_slice(self.rows, 58, reduce_grants=True)
        self.assertEqual(alternative.count(": Grants ("), 1)
        self.assertIn("proof-3 = from-553-14 read-553", alternative)
        self.assertIn("proof-4 = rule-cross proof-3", alternative)

    def test_later_title_still_uses_the_original_book(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        # OPEN would pass if the empty scope of answer 59 leaked into answer 60.
        self.rows[59] = (*self.rows[59][:3], "open", "wrong")
        for reduce in (False, True):
            with self.subTest(reduce=reduce):
                with self.assertRaisesRegex(ValueError, "sample 60.*derived 'supported'"):
                    certify.session_slice(iter(self.rows), 59, reduce_grants=reduce)
