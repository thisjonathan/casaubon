"""Case 13 can still report OPEN if a blocked count rule goes missing."""
import unittest

from casaubon import dialogue
from casaubon.registry import SOURCES


SON = "proceeds(spirit,word)"
JOINT = "jointorigin(spirit,father,word)"
ONE = "count(principles,one)"
TWO = "count(principles,two)"
THREE = "count(principles,three)"


class ProcessionOracleTests(unittest.TestCase):
    def setUp(self):
        path = SOURCES / "13-procession" / "dialogue.txt"
        self.assertTrue(path.is_file())
        self.assertTrue(callable(getattr(dialogue, "trace_judgments", None)))
        with path.open(encoding="utf-8") as lines:
            self.rows = dialogue.trace_judgments(lines)
        self.answers = {row.move.line: row.answer for row in self.rows}

    def test_judgments_from_empty_session(self):
        john, creed, augustine = ("John1526",), ("Quicumque",), ("Augustine5",)
        pool = creed + augustine
        expected = [
            (3, john, (), "proceeds(spirit,father)", "supported"),
            (4, john, (), "soleorigin(spirit,father)", "open"),
            (5, john, (), SON, "open"),
            (9, creed, (), SON, "supported"),
            (10, creed, (), JOINT, "open"),
            (11, creed, (), ONE, "open"),
            (12, creed, (), TWO, "open"),
            (16, augustine, (), SON, "supported"),
            (17, augustine, (), ONE, "supported"),
            (18, augustine, (), TWO, "opposed"),
            (20, creed, (), TWO, "open"),
            (21, pool, (TWO,), TWO, "both"),
            (23, pool, (), TWO, "opposed"),
        ]
        self.assertEqual([(r.move.line, *r.sample[:4]) for r in self.rows], expected)
        for line, docs, local, query, verdict in expected:
            answer = self.answers[line]
            self.assertEqual((answer.documents, answer.assumptions, answer.query, answer.verdict),
                             (tuple(sorted(docs)), local, query, verdict), line)

        # The + move judges Q before installing the local grant.
        self.assertEqual([r.move.op for r in self.rows if r.move.line == 20], ["+"])
        first, before = self.answers[12], self.answers[20]
        self.assertEqual((first.scope, first.left, first.right),
                         (before.scope, before.left, before.right))

    def assert_absent(self, step, literal, *documents, blocked=()):
        self.assertEqual((step.literal, step.constructor, step.grant, step.premises),
                         (literal, None, None, ()))
        self.assertCountEqual(step.excluded, ("given", *documents))
        self.assertCountEqual([rule for rule, _ in step.blocked], blocked)

    def test_quicumque_count_alternatives(self):
        for line in (12, 20):
            with self.subTest(line=line):
                answer = self.answers[line]
                steps = {s.name: s for s in answer.lemmas}
                self.assert_absent(steps[answer.left], TWO)
                denial = steps[answer.right]
                # Pin each rule to its own affirmative premise, independently
                # of the rule registry and the order of lemma emission.
                expected = {
                    "rule-principlesOneExcludesTwo": (ONE, "from-1439-2", "from-Augustine5-1"),
                    "rule-principlesThreeExcludesTwo": (THREE,),
                }
                self.assert_absent(denial, "!" + TWO, blocked=expected.keys())
                for rule, name in denial.blocked:
                    self.assertIn(name, steps)
                    self.assert_absent(steps[name], *expected[rule])

    def assert_direct(self, step, literal, constructor, grant):
        self.assertEqual((step.literal, step.constructor, step.grant, step.premises),
                         (literal, constructor, grant, ()))

    def unary_premise(self, steps, root, literal, rule):
        step = steps[root]
        self.assertEqual((step.literal, step.constructor, step.grant), (literal, rule, None))
        self.assertEqual(len(step.premises), 1)
        self.assertIn(step.premises[0], steps)
        return steps[step.premises[0]]

    def test_son_and_pooled_count_witnesses(self):
        creed = self.answers[9]
        steps = {s.name: s for s in creed.lemmas}
        self.assert_direct(steps[creed.left], SON, "from-Quicumque-2", "read-Quicumque")

        augustine = self.answers[16]
        steps = {s.name: s for s in augustine.lemmas}
        joint = self.unary_premise(steps, augustine.left, SON, "rule-jointson")
        self.assert_direct(joint, JOINT, "from-Augustine5-2", "read-Augustine5")

        for line in (18, 21, 23):
            with self.subTest(line=line):
                answer = self.answers[line]
                steps = {s.name: s for s in answer.lemmas}
                if line == 21:
                    self.assert_direct(steps[answer.left], TWO, "given", "input-1")
                else:
                    self.assert_absent(steps[answer.left], TWO)
                one = self.unary_premise(steps, answer.right, "!" + TWO,
                                         "rule-principlesOneExcludesTwo")
                self.assert_direct(one, ONE, "from-Augustine5-1", "read-Augustine5")
