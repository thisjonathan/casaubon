"""Stream accepted dialogue moves without changing the recorded judgments."""
import unittest
from unittest.mock import MagicMock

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

    def test_post_speaker_selectors(self):
        move, = dialogue.iter_history(["B uses 2014"])
        claim = "count(personalwills,one)"
        for people in ("B", b"B", b"", (b"B",), (None,), ("B", None), 42,
                       ([],), (MagicMock(spec=str),)):
            with self.subTest(people=people, method="post_context"):
                with self.assertRaisesRegex(TypeError, "speaker names"):
                    move.post_context(people)
            with self.subTest(people=people, method="post_status"):
                with self.assertRaisesRegex(TypeError, "speaker names"):
                    move.post_status(claim, people)

        self.assertEqual(move.post_context(), (("2014",), {}))
        self.assertEqual(move.post_status(claim), "supported")
        names = MagicMock()
        names.__iter__.side_effect = lambda: names
        names.__next__.side_effect = ["B"]
        self.assertEqual(move.post_context(names), (("2014",), {}))
        names.__iter__.assert_called_once_with()
        self.assertEqual(move.post_status(claim, iter(["B"])), "supported")
        for people in ((), ("Unknown",)):
            self.assertEqual(move.post_context(people), ((), {}))
            self.assertEqual(move.post_status(claim, people), "open")

    def test_live_selector_validation_precedes_judgment(self):
        session = dialogue.Session()
        session.turn("B uses 2014")
        for bad in (b"B", ("B", None), (b"B",), (None,)):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "speaker names"):
                    session.context(bad)
                with self.assertRaisesRegex(TypeError, "speaker names"):
                    session.judge(bad, "mind(icon)")
                self.assertEqual(session.samples, [])
        self.assertEqual(session.context(iter(["B"])), (("2014",), {}))
        session.judge(iter(["B"]), "count(personalwills,one)")
        self.assertEqual(session.samples[0][3], "supported")

    def test_post_selector_precedes_claim_validation(self):
        move, = dialogue.iter_history(["B uses 2014"])
        with self.assertRaises(TypeError):
            move.post_status("mind(icon)", ("B", None))
        with self.assertRaises(dialogue.SortError):
            move.post_status("mind(icon)", ("B",))
        self.assertEqual(move.post_status("count(personalwills,one)", ("B",)), "supported")
        self.assertEqual(move.samples, ())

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
