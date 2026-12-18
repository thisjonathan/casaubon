"""Case 07 restores both speakers at each nested discharge."""
from copy import deepcopy
import unittest

from casaubon.dialogue import replay
from casaubon.registry import CASES


class NestedWillsTests(unittest.TestCase):
    def test_alternating_local_changes(self):
        session = replay(CASES["07"].path, quiet=True)

        def answers():
            return [session.turn(f"{speaker} ? one will")[0].split()[0]
                    for speaker in ("A", "B")]

        def change(move, other):
            before = deepcopy(session.voices[other])
            session.turn(move)
            self.assertEqual(session.voices[other], before, move)

        original = deepcopy((session.books, session.voices))
        session.turn("push")
        change("A read will personal", "B")
        change("B uses none", "A")
        outer = deepcopy((session.books, session.voices))
        session.turn("push")
        change("A + one will", "B")
        change("B - one will", "A")
        self.assertEqual(answers(), ["SUPPORTED", "OPPOSED"])

        session.turn("pop")
        self.assertEqual((session.books, session.voices), outer)
        self.assertEqual(answers(), ["OPEN", "OPEN"])
        session.turn("pop")
        self.assertEqual((session.books, session.voices), original)
        self.assertEqual(answers(), ["OPPOSED", "SUPPORTED"])
        self.assertFalse(session.stack)

        for people, expected in (("A", "OPEN"), ("A&B", "SUPPORTED"), ("A", "OPEN")):
            report = session.turn(f"{people} ? count(personalwills,one)")
            self.assertEqual(report[0].split()[0], expected, people)
