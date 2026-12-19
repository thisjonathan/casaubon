"""Displayed and certified witnesses in hypothetical case 13 dialogues."""
import unittest

from casaubon import certify, dialogue


FATHER = "proceeds(spirit,father)"
QUESTIONS = (f"Q&A ? {FATHER}", f"A&Q ? {FATHER}")
REDUCED = ("Q uses Quicumque", "A uses John1526", *QUESTIONS)
BOOKS = ("John1526", "Quicumque")


class ProcessionBranchTests(unittest.TestCase):
    def test_pooled_witnesses(self):
        self.assertTrue(callable(getattr(dialogue, "trace_judgments", None)))
        rows = dialogue.trace_judgments(iter(REDUCED), "reduced")
        self.assertIsInstance(rows, tuple)
        first, second = rows
        for row, books, line, actors in ((first, BOOKS[::-1], 3, "Q & A"),
                                         (second, BOOKS, 4, "A & Q")):
            note = f"reduced line {line}, {actors}"
            self.assertEqual(row.sample, (books, (), FATHER, "supported", note))
            self.assertEqual(row.move.line, line)
            origin = books[0]
            anchor = dialogue.DOCS[origin].claims[FATHER]
            self.assertEqual(row.move.reply, (f"SUPPORTED  {FATHER}",
                                              f"  {FATHER}  ←  {origin} · {anchor}"))
            answer = row.answer
            self.assertEqual((answer.documents, answer.assumptions, answer.note),
                             (BOOKS, (), note))
            root = next(s for s in answer.lemmas if s.name == answer.left)
            self.assertEqual((root.constructor, root.grant),
                             ("from-John1526-1", "read-John1526"))
        self.assertEqual(first.answer.scope, second.answer.scope)
        with self.assertRaises(AttributeError):
            first.answer = second.answer

    def test_nested_scopes(self):
        self.assertTrue(callable(getattr(dialogue, "trace_judgments", None)))
        lines = ("use none", *REDUCED,
                 "push", "Q uses John1526", "A uses Quicumque", *QUESTIONS,
                 "push", "use John1526", *QUESTIONS, "A uses none", *QUESTIONS,
                 "use none", "Q uses none", "A uses Quicumque", *QUESTIONS,
                 "A uses none", *QUESTIONS, "pop", *QUESTIONS, "pop", *QUESTIONS)
        rows = dialogue.trace_judgments(iter(lines), "nested")
        self.assertEqual([r.move.line for r in rows],
                         [4, 5, 9, 10, 13, 14, 16, 17, 21, 22, 24, 25, 27, 28, 30, 31])
        self.assertEqual([r.answer.scope for r in rows],
                         [f"Scope-{n}" for n in (1, 1, 1, 2, 3, 4, 1, 1) for _ in range(2)])
        q, j = rows[0].move.reply, rows[1].move.reply
        empty = (f"OPEN  {FATHER}",)
        self.assertEqual([r.move.reply for r in rows],
                         [q, j, j, q, j, j, j, j, q, q, empty, empty, j, q, q, j])
        for row in rows[10:12]:
            answer = row.answer
            self.assertEqual((answer.documents, answer.assumptions, answer.verdict),
                             ((), (), "open"))
            roots = {s.name: s.constructor for s in answer.lemmas}
            self.assertEqual((roots[answer.left], roots[answer.right]), (None, None))
        self.check_replay(lines, "nested", rows)

    def test_multiple_samples_on_one_line(self):
        self.assertTrue(callable(getattr(dialogue, "trace_judgments", None)))
        lines = ("# trial", "", "Q uses Quicumque", "Q ~ one will",
                 "Q + soleorigin(spirit,father)")
        rows = dialogue.trace_judgments(lines, "trial")
        before, clash = rows
        self.assertIs(before.move, clash.move)
        self.assertEqual(before.move.line, 5)
        self.assertEqual(before.answer.assumptions, ())
        self.assertEqual(clash.answer.assumptions, ("soleorigin(spirit,father)",))
        self.check_replay(lines, "trial", rows)

    def check_replay(self, lines, label, rows):
        samples = dialogue.run(lines, label, quiet=True).samples
        self.assertEqual([r.sample for r in rows], samples)
        self.assertEqual([r.move for r in rows],
                         [m for m in dialogue.iter_history(lines, label) for _ in m.samples])
        self.assertEqual(tuple(r.answer for r in rows), certify.session_trace(samples)[1])
