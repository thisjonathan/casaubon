"""Which Ephesus answers still need the letter selected by the reader?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class EphesusSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)
        self.rows = dialogue.examples()

    def test_two_subjects_remains_open_without_the_reply(self):
        self.assertEqual(self.rows[26], (("Nestorius",), (), "count(subjects,two)", "open",
                                         "04-ephesus/dialogue.txt line 7, N"))
        full = certify.session_slice(self.rows, 27)
        self.assertEqual(full, certify.session_slice(self.rows, 27, reduce_grants=False))
        self.assertIn("read-Nestorius : Grants (book d-Nestorius)", full)
        self.assertIn("answer-27 = absent-5 , absent-8", full)
        source = certify.session_slice(iter(self.rows), 27, reduce_grants=True)
        self.assertIn("data Grants : Grant → Set where\n\n", source)
        self.assertNotIn(": Grants (", source)
        for n, sign, count in ((1, "affirm", "two"), (2, "affirm", "one"),
                               (3, "affirm", "three"), (4, "deny", "two")):
            self.assertIn(f"absent-{n} : Derive Grants ({sign} (p-count t-subjects t-{count})) → ⊥",
                          source)
            self.assertIn(f"absent-{n} (given ())", source)
        for clause in ("431-9", "1994-3", "451-7", "553-6", "681-1", "2014-5"):
            self.assertIn(f"absent-2 (from-{clause} ())", source)
        self.assertIn("absent-4 (rule-subjectsOneExcludesTwo h) = absent-2 h", source)
        self.assertIn("absent-4 (rule-subjectsThreeExcludesTwo h) = absent-3 h", source)
        self.assertIn("answer-27 : Status Grants (affirm (p-count t-subjects t-two)) unsettled",
                      source)
        self.assertIn("answer-27 = absent-1 , absent-4", source)

    def test_title_depends_on_the_birth_in_cyrils_letter(self):
        source = certify.session_slice(self.rows, 29, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-431 : Grants (book d-431)", source)
        self.assertIn("proof-1 = from-431-1 read-431", source)
        self.assertIn("proof-2 = from-431-3 read-431", source)
        self.assertIn("proof-3 = rule-birth proof-1 proof-2", source)
        self.assertIn("proof-4 = from-431-2 read-431", source)
        self.assertIn("proof-5 = rule-title proof-3 proof-4", source)
        self.assertIn("absent-6 : Derive Grants (deny (p-theotokos t-mary)) → ⊥", source)
        self.assertIn("answer-29 : Status Grants (affirm (p-theotokos t-mary)) supported", source)
        self.assertIn("answer-29 = proof-5 , absent-6", source)

    def test_title_keeps_the_chosen_local_even_when_the_book_also_supplies_it(self):
        # The hypothetical denial triggers a BOTH judgment on the same turn.
        trial = dialogue.run(["T uses 431 Nestorius", "T + god(word)",
                              "T + !theotokos(mary)"], quiet=True).samples
        self.assertEqual(trial[-1][2:4], ("theotokos(mary)", "both"))
        full = certify.session_slice(trial, len(trial))
        self.assertIn("read-Nestorius : Grants (book d-Nestorius)", full)
        chosen = certify.session_slice(trial, len(trial), reduce_grants=True)
        self.assertEqual(chosen.count(": Grants ("), 3)
        self.assertIn("read-431 : Grants (book d-431)", chosen)
        self.assertIn("input-1 : Grants (local (deny (p-theotokos t-mary)))", chosen)
        self.assertIn("input-2 : Grants (local (affirm (p-god t-word)))", chosen)
        self.assertIn("proof-4 = given input-2", chosen)
        self.assertIn("proof-5 = rule-title proof-3 proof-4", chosen)
        self.assertIn("proof-6 = given input-1", chosen)
        self.assertIn("answer-3 = proof-5 , proof-6", chosen)

        # A smaller context suffices if the proof takes god(word) from Cyril.
        trial = dialogue.run(["T uses 431", "T + !theotokos(mary)"], quiet=True).samples
        self.assertEqual(trial[-1][2:4], ("theotokos(mary)", "both"))
        smaller = certify.session_slice(trial, len(trial), reduce_grants=True)
        self.assertEqual(smaller.count(": Grants ("), 2)
        self.assertIn("proof-4 = from-431-2 read-431", smaller)
        self.assertIn("proof-6 = given input-1", smaller)
        self.assertIn("answer-2 = proof-5 , proof-6", smaller)

    def test_reply_denies_divine_suffering_and_excludes_affirmation(self):
        source = certify.session_slice(self.rows, 33, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("read-Nestorius : Grants (book d-Nestorius)", source)
        self.assertIn("absent-1 : Derive Grants (affirm (p-suffered t-word t-divine)) → ⊥", source)
        self.assertIn("absent-1 (given ())", source)
        self.assertIn("proof-2 : Derive Grants (deny (p-suffered t-word t-divine))", source)
        self.assertIn("proof-2 = from-Nestorius-2 read-Nestorius", source)
        self.assertIn("answer-33 : Status Grants (affirm (p-suffered t-word t-divine)) opposed",
                      source)
        self.assertIn("answer-33 = absent-1 , proof-2", source)

    def test_hypothetical_one_subject_invalidates_open(self):
        trial = dialogue.run(["N uses Nestorius", "N + count(subjects,one)",
                              "N ? count(subjects,two)"], quiet=True).samples
        books, locals_used, query, verdict, note = trial[1]
        self.assertEqual((books, locals_used, query, verdict),
                         (("Nestorius",), ("count(subjects,one)",), "count(subjects,two)", "opposed"))
        source = certify.session_slice(trial, 2, reduce_grants=True)
        self.assertEqual(source.count(": Grants ("), 1)
        self.assertIn("input-1 : Grants (local (affirm (p-count t-subjects t-one)))", source)
        self.assertIn("proof-2 = given input-1", source)
        self.assertIn("proof-3 = rule-subjectsOneExcludesTwo proof-2", source)
        self.assertIn("answer-2 = absent-1 , proof-3", source)

        trial[1] = (books, locals_used, query, "open", note)
        with self.assertRaisesRegex(ValueError, "sample 2: .*expected 'open', derived 'opposed'"):
            certify.session_slice(trial, 2, reduce_grants=True)

    def test_later_answers_still_use_the_reply(self):
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(self.rows).encode(), (AGDA / "Sessions.agda").read_bytes())
        # The stale verdict would pass if answer 33 inherited the empty context of 27.
        self.rows[32] = (*self.rows[32][:3], "open", "stale")
        with self.assertRaisesRegex(ValueError, "sample 33: .*expected 'open', derived 'opposed'"):
            certify.session_slice(iter(self.rows), 27, reduce_grants=True)
