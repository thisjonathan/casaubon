"""Which grants survive when the two Nicaea readers pool their evidence?"""
from inspect import signature
import unittest

from casaubon import certify, dialogue
from casaubon.registry import AGDA


class NicaeaSliceTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("reduce_grants", signature(certify.session_slice).parameters)

    def test_line_11_needs_both_books_for_opposite_signs(self):
        rows = dialogue.examples()
        reduced = certify.session_slice(rows, 7, reduce_grants=True)
        self.assertEqual(reduced, certify.session_slice(rows, 7))
        self.assertIn("read-Arius : Grants (book d-Arius)", reduced)
        self.assertIn("read-325 : Grants (book d-325)", reduced)
        self.assertIn("proof-1 = from-Arius-2 read-Arius", reduced)
        self.assertIn("proof-2 = from-325-5 read-325", reduced)
        self.assertIn("answer-7 : Status Grants (affirm (p-priorabsence t-word)) both", reduced)
        self.assertIn("answer-7 = proof-1 , proof-2", reduced)

    def test_line_13_rebuilds_both_absences_without_books(self):
        rows = dialogue.examples()
        self.assertEqual(rows[7][2:], ("count(naturalwills,two)", "open",
                                      "01-nicaea/dialogue.txt line 13, Reader & Defender"))
        full = certify.session_slice(rows, 8)
        self.assertEqual(full, certify.session_slice(rows, 8, reduce_grants=False))
        self.assertIn("read-Arius : Grants (book d-Arius)", full)
        self.assertIn("read-325 : Grants (book d-325)", full)
        self.assertIn("answer-8 = absent-3 , absent-6", full)

        reduced = certify.session_slice(iter(rows), 8, reduce_grants=True)
        self.assertNotIn(": Grants (", reduced)
        self.assertIn("answer-8 : Status Grants (affirm (p-count t-naturalwills t-two)) unsettled",
                      reduced)
        for n in range(1, 5):
            self.assertIn(f"absent-{n} (given ())", reduced)
        self.assertIn("absent-1 : Derive Grants (affirm (p-count t-naturalwills t-two)) → ⊥", reduced)
        self.assertIn("absent-1 (from-681-7 ())", reduced)
        self.assertIn("absent-1 (from-2014-6 ())", reduced)
        self.assertIn("absent-4 : Derive Grants (deny (p-count t-naturalwills t-two)) → ⊥", reduced)
        for n, count in ((2, "one"), (3, "three")):
            self.assertIn(f"absent-{n} : Derive Grants (affirm (p-count t-naturalwills t-{count})) → ⊥",
                          reduced)
            self.assertIn(f"absent-4 (rule-naturalwills{count.title()}ExcludesTwo h) = absent-{n} h",
                          reduced)
        self.assertIn("answer-8 = absent-1 , absent-4", reduced)
        self.assertEqual(certify.kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(certify.sessions(rows).encode(), (AGDA / "Sessions.agda").read_bytes())

    def test_trial_begetting_has_two_independent_suppliers(self):
        def trial(reader, defender):
            return dialogue.run([f"Reader uses {reader}", f"Defender uses {defender}",
                                 "Reader&Defender ? begotten(word,father)"], quiet=True).samples

        pool = trial("Arius", "325")
        self.assertEqual(pool[0][:4], (("Arius", "325"), (), "begotten(word,father)", "supported"))
        reduced = certify.session_slice(pool, 1, reduce_grants=True)
        self.assertEqual(reduced, certify.session_slice(trial("none", "325"), 1))
        self.assertEqual(reduced.count(": Grants ("), 1)
        self.assertIn("read-325 : Grants (book d-325)", reduced)
        self.assertIn("proof-1 = from-325-1 read-325", reduced)
        self.assertIn("absent-2 : Derive Grants (deny (p-begotten t-word t-father)) → ⊥", reduced)
        self.assertIn("absent-2 (given ())", reduced)
        self.assertIn("answer-1 : Status Grants (affirm (p-begotten t-word t-father)) supported",
                      reduced)
        self.assertIn("answer-1 = proof-1 , absent-2", reduced)
        letter = trial("Arius", "none")
        self.assertEqual(letter[0][3], "supported")
        alternative = certify.session_slice(letter, 1)
        self.assertEqual(alternative.count(": Grants ("), 1)
        self.assertIn("read-Arius : Grants (book d-Arius)", alternative)
        self.assertIn("proof-1 = from-Arius-3 read-Arius", alternative)
        self.assertIn("absent-2 : Derive Grants (deny (p-begotten t-word t-father)) → ⊥",
                      alternative)
        self.assertIn("answer-1 : Status Grants (affirm (p-begotten t-word t-father)) supported",
                      alternative)
        self.assertIn("answer-1 = proof-1 , absent-2", alternative)
        empty = trial("none", "none")
        self.assertEqual(empty[0][3], "open")
        self.assertIn("answer-1 = absent-1 , absent-2", certify.session_slice(empty, 1))

    def test_later_row_still_uses_original_local_numbering(self):
        rows = dialogue.run(["Reader + beforeages(word)", "Reader + priorabsence(word)",
                             "Defender uses 325", "Reader&Defender ? priorabsence(word)",
                             "Reader&Defender ? beforeages(word)"], quiet=True).samples
        self.assertIn("given input-2", certify.session_slice(rows, 3))
        reduced = certify.session_slice(iter(rows), 3, reduce_grants=True)
        self.assertNotIn("t-beforeages", reduced)
        self.assertIn("input-1 : Grants (local (affirm (p-priorabsence t-word)))", reduced)
        self.assertIn("proof-1 = given input-1", reduced)
        self.assertIn("proof-2 = from-325-5 read-325", reduced)
        self.assertIn("answer-3 = proof-1 , proof-2", reduced)

        # OPEN would pass if the later row inherited the reduced scope.
        rows[-1] = (*rows[-1][:3], "open", "wrong")
        with self.assertRaisesRegex(ValueError, "sample 4.*derived 'supported'"):
            certify.session_slice(iter(rows), 3, reduce_grants=True)
