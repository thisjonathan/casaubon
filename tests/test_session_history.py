"""Stream accepted dialogue moves without changing the recorded judgments."""
import unittest

from casaubon import dialogue


class SessionHistoryTests(unittest.TestCase):
    def test_case_07_questions_and_replay(self):
        self.assertTrue(callable(getattr(dialogue, "iter_history", None)))
        path = dialogue.CASES["07"].path
        label = path.parent.name + "/dialogue.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        moves = list(dialogue.iter_history(iter(lines), label))
        self.assertEqual([s for move in moves for s in move.samples],
                         dialogue.replay(path, quiet=True).samples)
        self.assertEqual([move.line for move in moves], [*range(2, 12), *range(13, 18)])
        questions = {m.line: m for m in moves if m.op == "?"}
        self.assertEqual([questions[i].reply[0].split()[0] for i in (3, 5, 11, 14)],
                         ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
        self.assertEqual(questions[3].samples, ())
        self.assertEqual(questions[3].after.voices["A"].lexicon, {})
        pool = questions[16]
        self.assertEqual(pool.actors, ("A", "B"))
        self.assertEqual([pool.after.voices[n].lexicon["will"] for n in pool.actors],
                         ["natural", "personal"])
        claim = "count(personalwills,one)"
        self.assertEqual(pool.post_status(claim), "supported")
        self.assertEqual(pool.post_status(claim, ("A",)), "open")
        self.assertEqual(questions[11].post_status(claim), "open")

    def test_post_commitment_clash_and_restoration(self):
        self.assertTrue(callable(getattr(dialogue, "iter_history", None)))
        lines = ["", "# trial", "push", "  Reader1 + fusion # trial\n",
                 "Reader1 - fusion", "pop"]
        push, add, deny, pop = dialogue.iter_history(lines)
        self.assertEqual((push.actors, pop.actors), ((), ()))
        self.assertEqual((add.line, add.text, add.op), (4, lines[3], "+"))
        self.assertEqual(add.samples[0][3], "open")
        self.assertEqual(add.post_status("fusion"), "supported")
        self.assertEqual([s[2:4] for s in deny.samples],
                         [("!fusion", "opposed"), ("fusion", "both")])
        self.assertEqual(deny.post_status("!fusion"), "both")
        self.assertEqual(pop.post_status("fusion", ("Reader1",)), "open")
        self.assertEqual(pop.after.voices, {})
        with self.assertRaises(TypeError):
            add.after.voices["Reader1"].claims["fusion"] = "changed"

    def test_lazy_errors_and_nonjudgments(self):
        self.assertTrue(callable(getattr(dialogue, "iter_history", None)))
        stream = dialogue.iter_history(["A ~ fusion", "A by title", "A ? god(icon)",
                                        "", "A read will missing"], "trial")
        for tag in ("REPORTED", "BLOCKED", "ILL-TYPED"):
            move = next(stream)
            self.assertTrue(move.reply[0].startswith(tag))
            self.assertEqual(move.samples, ())
        with self.assertRaisesRegex(ValueError, r"^trial:5 Unknown reading"):
            next(stream)
        stream = dialogue.iter_history(["push"], "trial")
        self.assertEqual(next(stream).after.depth, 1)
        with self.assertRaisesRegex(ValueError, "^trial has unclosed suppositions$"):
            next(stream)
