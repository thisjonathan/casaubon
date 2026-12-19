import unittest

from casaubon.dialogue import Session


class PooledJudgmentTests(unittest.TestCase):
    def test_iterator_matches_pooled_turn(self):
        session = Session()
        query = "count(personalwills,one)"
        session.turn("B uses 2014")
        session.turn(f"A - {query}")
        report = session.turn(f"A&B ? {query}")
        sample = session.samples[-1]
        self.assertEqual(sample, (("2014",), ("!" + query,), query, "both",
                                  "session line 3, A & B"))

        self.assertEqual(session.judge(iter(("A", "B")), query), report)
        self.assertEqual(session.samples[-1], sample)

    def test_first_origin_follows_participant_order(self):
        session = Session()
        session.turn("A uses 681")
        session.turn("B uses 2014")
        session.turn("A + fusion")
        session.turn("B + fusion")
        for people, books, origin in (
            (("A", "B"), ("681", "2014"), "A, turn 3"),
            (("B", "A"), ("2014", "681"), "B, turn 4"),
        ):
            with self.subTest(people=people):
                report = session.judge(people, "fusion")
                self.assertIn(f"  fusion  ←  {origin}", report)
                sample = session.samples[-1]
                self.assertEqual(sample, (books, ("fusion",), "fusion", "both",
                                          "session line 4, " + " & ".join(people)))
                self.assertEqual(session.judge(iter(people), "fusion"), report)
                self.assertEqual(session.samples[-1], sample)
