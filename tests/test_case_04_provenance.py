"""Inspect the grounds for the Marian title even when no judgment was made."""
from dataclasses import replace
import unittest

from casaubon.dialogue import HistoryMove, iter_history


class EphesusProvenanceTests(unittest.TestCase):
    def test_title_attempts_preserve_history_and_samples(self):
        self.assertTrue(hasattr(HistoryMove, "missing_premises"))
        birth = "born(word,mary,human)"
        supported = (("431",), (), "theotokos(mary)", "supported", "session line 2, C")
        for lines, missing, samples in (
            (["N uses Nestorius", "N by title"], (birth,), ()),
            (["N ~ !suffered(word,divine)", "N by title"], (birth, "god(word)"), ()),
            (["C uses 431", "C by title"], (), (supported,)),
        ):
            with self.subTest(lines=lines):
                first, attempt = iter_history(lines)
                self.assertIsNone(first.missing_premises)
                self.assertEqual(first.samples, ())
                self.assertEqual(attempt.missing_premises, missing)
                self.assertEqual(replace(attempt, reply=()).missing_premises, missing)
                self.assertEqual(attempt.samples, samples)
                if missing:
                    self.assertEqual(attempt.reply, ("BLOCKED  title needs " + ", ".join(missing),))
                else:
                    self.assertEqual(attempt.reply[0], "APPLIES  title")
                    self.assertEqual(attempt.reply[-1], "SUPPORTED  theotokos(mary)")
                self.assertEqual((first, attempt), tuple(iter_history(lines)))

    def test_direct_commitment_supports_title_without_licensing_rule(self):
        self.assertTrue(hasattr(HistoryMove, "missing_premises"))
        commitment, attempt = iter_history(["N + theotokos(mary)", "N by title"])
        self.assertIsNone(commitment.missing_premises)
        self.assertEqual(attempt.post_status("theotokos(mary)"), "supported")
        self.assertEqual(attempt.missing_premises, ("born(word,mary,human)", "god(word)"))
        self.assertEqual(attempt.reply, ("BLOCKED  title needs born(word,mary,human), god(word)",))
        self.assertEqual(attempt.samples, ())

    def test_birth_uses_recorded_scope_and_rule_order(self):
        self.assertTrue(hasattr(HistoryMove, "missing_premises"))
        moves = tuple(iter_history([
            "C by birth # no grants", "push", "C + sameperson(child,word)",
            "C by birth", "pop", "C by birth",
        ]))
        both = ("sameperson(child,word)", "born(child,mary,human)")
        self.assertEqual(moves[0].missing_premises, both)
        self.assertIsNone(moves[2].missing_premises)
        self.assertEqual(moves[3].missing_premises, ("born(child,mary,human)",))
        self.assertEqual(moves[5].missing_premises, both)
