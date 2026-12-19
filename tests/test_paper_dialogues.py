"""Replay the guide's pooled title trial and its two counterfactuals."""
import re
import unittest

from casaubon.dialogue import Session
from casaubon.registry import ROOT


class DialogueGuideTests(unittest.TestCase):
    def test_title_after_discharge(self):
        guide = ROOT / "docs/dialogues/README.md"
        self.assertTrue(guide.is_file(), guide)
        blocks = re.findall(r"^```text\n(.*?)^```$", guide.read_text(encoding="utf-8"),
                            re.MULTILINE | re.DOTALL)
        query = "A&B ? theotokos(mary)"
        trials = [block for block in blocks if query in block]
        self.assertEqual(len(trials), 1, "Expected a pooled title trial in the guide")
        moves = [line.partition("#")[0].strip() for line in trials[0].splitlines()]

        identity = "sameperson(child,word)"
        boundary = moves.index("push")
        self.assertEqual(moves[boundary + 1], "B + " + identity)
        earlier = moves.copy()
        earlier[boundary:boundary + 2] = ["B + " + identity, "push"]

        for trial, books, first, last, retained in (
            (moves, (), "open", "open", {"god(word)"}),
            (moves, ("681",), "supported", "supported", {"god(word)"}),
            (earlier, (), "open", "supported", {"god(word)", identity}),
        ):
            with self.subTest(books=books, retained=retained):
                session = Session(books=books)
                answers = []
                for move in trial:
                    session.turn(move)
                    if move == query:
                        answers.append(session.samples[-1][3])
                self.assertEqual(answers, [first, "supported", "both", last])
                self.assertFalse(session.stack)
                self.assertEqual(session.books, books)
                self.assertEqual(set(session.voices["A"].claims), {"born(child,mary,human)"})
                self.assertEqual(set(session.voices["B"].claims), retained)
