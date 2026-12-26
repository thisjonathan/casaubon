"""Distinguish the requested inference from the witness of its verdict."""
import unittest

from casaubon import certify, dialogue
from casaubon.corpus import DOCS, RULES
from casaubon.registry import SOURCES


REPRESENTS = "represents(icon,word)"
VENERATION = "permitted(veneration,icon)"
LATRIA = "permitted(latria,icon)"
DEPICTABLE = "depictable(word,human)"
WORD = "honourreaches(icon,word)"
FATHER = "honourreaches(icon,father)"
BOOK = "read-787 : Grants (book d-787)"
LOCAL = "input-1 : Grants (local (affirm (p-honourreaches t-icon t-word)))"


class ImageOracleTests(unittest.TestCase):
    def test_registered_answers(self):
        path = SOURCES / "08-images" / "dialogue.txt"
        moves = list(dialogue.iter_history(path.read_text(encoding="utf-8").splitlines()))
        rows = [row for move in moves for row in move.samples]
        self.assertEqual([(m.text, m.reply[0]) for m in moves if m.line == 6],
                         [("A by honour", "APPLIES  honour")])
        self.assertEqual([(m.line, q, v) for m in moves for _, _, q, v, _ in m.samples], [
            (3, "!" + DEPICTABLE, "opposed"),
            (4, VENERATION, "supported"),
            (5, LATRIA, "opposed"),
            (6, WORD, "supported"),
            (9, FATHER, "open"),
        ])
        self.assertEqual([(m.line, m.text, m.reply) for m in moves if m.line in (7, 8)], [
            (7, "A ? sameperson(icon,word)",
             ("ILL-TYPED  sameperson argument 1 needs Person, got icon (Image).",)),
            (8, "A ? suffered(icon,human)",
             ("ILL-TYPED  suffered argument 1 needs Person, got icon (Image).",)),
        ])

        # Check every matching head, including alternatives search could skip.
        direct = (REPRESENTS, VENERATION, "!" + LATRIA, DEPICTABLE)
        absent = ("!" + DEPICTABLE, "!" + VENERATION, LATRIA, "!" + WORD,
                  FATHER, "!" + FATHER)
        goals = {*direct, *absent, WORD}
        self.assertEqual(tuple(DOCS["787"].claims), direct)
        self.assertEqual([(key, p) for key, doc in DOCS.items()
                          for p in doc.claims if p in goals], [("787", p) for p in direct])
        self.assertEqual([(key, r.conclusion, r.premises) for key, r in RULES.items()
                          if r.conclusion in goals], [("honour", WORD, (REPRESENTS, VENERATION))])

        source, answers = certify.session_trace(rows)
        lines = source.splitlines()
        self.assertEqual([s.strip() for s in lines if " : Grants " in s], [BOOK])
        steps = {}
        for answer, row in zip(answers, rows, strict=True):
            self.assertEqual(row[:2], (("787",), ()))
            self.assertEqual((answer.documents, answer.assumptions, answer.query, answer.verdict),
                             row[:4])
            pair = {step.name: step for step in answer.lemmas}
            opposite = row[2][1:] if row[2].startswith("!") else "!" + row[2]
            self.assertEqual((pair[answer.left].literal, pair[answer.right].literal),
                             (row[2], opposite))
            self.assertIn(f"  {answer.name} = {answer.left} , {answer.right}", lines)
            for step in answer.lemmas:
                self.assertEqual(steps.setdefault(step.literal, step), step)

        self.assertEqual(set(steps), goals)
        for i, literal in enumerate(direct, 1):
            step = steps[literal]
            self.assertEqual((step.constructor, step.grant, step.premises),
                             (f"from-787-{i}", "read-787", ()))
            self.assertIn(f"  {step.name} = from-787-{i} read-787", lines)
        # Line 6 shares the permission proof already used for line 4.
        honour = steps[WORD]
        premises = (steps[REPRESENTS].name, answers[1].left)
        self.assertEqual((honour.constructor, honour.premises), ("rule-honour", premises))
        self.assertIn(f"  {honour.name} = rule-honour {' '.join(premises)}", lines)
        for literal in absent:
            step = steps[literal]
            self.assertEqual((step.constructor, step.excluded, step.blocked),
                             (None, ("given",), ()))
            self.assertEqual([s for s in lines if s.startswith(f"  {step.name} (")],
                             [f"  {step.name} (given ())"])

    def test_hypothetical_commitment_keeps_honour_applicable(self):
        _, add, final = dialogue.iter_history(["use 787", "A + " + WORD, "A by honour"])
        self.assertEqual(add.reply[0], "BEFORE COMMITMENT  SUPPORTED  " + WORD)
        self.assertEqual(final.reply[0], "APPLIES  honour")
        self.assertEqual(final.reply[-1], "SUPPORTED  " + WORD)
        self.assertEqual([s.split("  ←")[0].strip() for s in final.reply[1:-1]],
                         [WORD, REPRESENTS, VENERATION])

        self.assertEqual([row[:4] for row in add.samples], [(("787",), (), WORD, "supported")])
        self.assertEqual([row[:4] for row in final.samples],
                         [(("787",), (WORD,), WORD, "supported")])
        source, (before, after) = certify.session_trace(add.samples + final.samples)
        self.assertNotEqual(before.scope, after.scope)
        for answer, locals_, grants, constructor in (
            (before, (), [BOOK], "rule-honour"),
            (after, (WORD,), [BOOK, LOCAL], "given"),
        ):
            self.assertEqual((answer.documents, answer.assumptions, answer.query, answer.verdict),
                             (("787",), locals_, WORD, "supported"))
            scope = source.split(f"module {answer.scope} where\n")[1].split("\nmodule ")[0]
            lines = scope.splitlines()
            self.assertEqual([s.strip() for s in lines if " : Grants " in s], grants)
            root = next(step for step in answer.lemmas if step.name == answer.left)
            self.assertEqual((root.literal, root.constructor), (WORD, constructor))
            self.assertIn(f"  {answer.name} = {answer.left} , {answer.right}", lines)
            if answer is after:
                self.assertEqual((root.grant, root.premises), ("input-1", ()))
                self.assertIn(f"  {answer.left} = given input-1", lines)
