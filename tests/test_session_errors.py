"""Rejected commands consume a line but leave the dialogue unchanged."""
from copy import deepcopy
import unittest

from casaubon.dialogue import Session, Speaker, run


class SessionErrorTests(unittest.TestCase):
    def assert_rejected(self, session, command, diagnostic):
        expected = deepcopy(session)
        expected.line += 1
        with self.assertRaisesRegex(ValueError, diagnostic):
            session.turn(command)
        self.assertEqual(session, expected)

    def test_rejected_first_move_does_not_declare_a_speaker(self):
        for command, diagnostic in [
            ("B uses missing", "Unknown source"),
            ("B read will missing", "Unknown reading"),
            ("B by missing", "Unknown rule"),
        ]:
            with self.subTest(command=command):
                session = Session()
                session.turn("A ~ fusion")
                self.assert_rejected(session, command, diagnostic)
                self.assert_rejected(session, "A&B ? fusion", "Pool declared speakers")
                self.assertEqual(session.turn("B ? fusion"), ["OPEN  fusion"])
                self.assertEqual(session.samples, [((), (), "fusion", "open", "session line 4, B")])

    def test_nested_rejections_preserve_existing_state(self):
        session = Session()
        for command in ("use 681", "A read will natural", "A + fusion", "push",
                        "A uses 2014", "A read will personal", "push", "B - fusion"):
            session.turn(command)
        for command, diagnostic in [
            ("use 431 missing", "Unknown source"),
            ("A uses 431 missing", "Unknown source"),
            ("A read will natural extra", "Unknown reading"),
            ("A by missing", "Unknown rule"),
            ("C read will missing", "Unknown reading"),
            ("A&B + fusion", "Pool declared speakers"),
            ("A&B ? one will", "Use an explicit typed formula"),
            ("A&B ? god(icon)", "god argument 1 needs Person"),
            ("push extra", "Expected use"),
        ]:
            with self.subTest(command=command):
                self.assert_rejected(session, command, diagnostic)
        self.assertEqual(session.turn("A&B ? fusion")[0], "BOTH  fusion")
        session.turn("pop")
        self.assertNotIn("B", session.voices)
        self.assertEqual(session.turn("A ? one will")[0], "SUPPORTED  count(personalwills,one)")
        session.turn("pop")
        self.assertEqual(session.turn("A ? one will")[0], "OPPOSED  count(naturalwills,one)")
        self.assert_rejected(session, "pop", "No open supposition")

    def test_displayed_answers_declare_without_granting(self):
        session = Session()
        for command, answer in [
            ("A + one will", "AMBIGUOUS"),
            ("B - god(icon)", "ILL-TYPED"),
            ("C by title", "BLOCKED"),
            ("D ~ fusion", "REPORTED"),
        ]:
            with self.subTest(command=command):
                self.assertTrue(session.turn(command)[0].startswith(answer + "  "))
                self.assertEqual(session.voices[command[0]], Speaker())
                self.assertEqual(session.samples, [])
        self.assertEqual(session.turn("A&B&C&D ? fusion"), ["OPEN  fusion"])

    def test_batch_error_counts_comments_and_blank_lines(self):
        with self.assertRaisesRegex(ValueError, r"^trial:3 Unknown reading\. See --language\.$"):
            run(["# header", "", "A read will missing"], label="trial", quiet=True)
