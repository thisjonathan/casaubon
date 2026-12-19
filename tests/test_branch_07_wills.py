"""Inspect hypothetical local grants even when Cairo supplies the displayed proof."""
import unittest
from unittest.mock import patch

from casaubon import dialogue


class WillsBranchTests(unittest.TestCase):
    def test_ordered_post_context_across_pop(self):
        self.assertTrue(callable(getattr(dialogue.HistoryMove, "post_context", None)))
        claim = "count(personalwills,one)"
        lines = [
            "use 681", "B read will personal", "B uses 2014",
            f"A + {claim}", "B + one will", "push", f"A + {claim}", "pop",
            f"A&B ? {claim}", f"B&A ? {claim}",
        ]
        moves = list(dialogue.iter_history(lines))
        repeat, pop, ab, ba = moves[-4:]
        docs = ("681", "2014")
        with patch.object(dialogue.Session, "judge") as judge:
            for move, first in ((repeat, "A, turn 7"), (pop, "A, turn 4")):
                for people, origin in ((("A", "B"), first), (("B", "A"), "B, turn 5")):
                    books, local = move.post_context(people)
                    self.assertEqual((books, local), (docs, {claim: origin}))
                    self.assertEqual(move.post_status(claim, people), "supported")
                    with self.assertRaises(TypeError):
                        local[claim] = "changed"
                    self.assertEqual(move.after.voices[people[0]].claims[claim], origin)

            self.assertEqual(repeat.post_context(), (("681",), {claim: "A, turn 7"}))
            self.assertEqual(pop.post_context(), (("681",), {}))
            self.assertEqual(pop.post_status(claim), "open")
            for move, origin in ((ab, "A, turn 4"), (ba, "B, turn 5")):
                self.assertEqual(move.post_context(), (docs, {claim: origin}))
                self.assertEqual(move.post_context(()), (("681",), {}))
                self.assertEqual(move.post_status(claim), "supported")
                self.assertIn("2014 · §8", move.reply[1])
            with self.assertRaises(TypeError):
                ab.post_context("AB")
            judge.assert_not_called()

        self.assertEqual([sample for move in moves for sample in move.samples],
                         dialogue.run(lines, quiet=True).samples)
