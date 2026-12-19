"""Viewer snapshots preserve the current scope without taking a turn."""
import unittest

from casaubon.dialogue import Session


class SessionSnapshotTests(unittest.TestCase):
    def test_will_readings_and_grounds(self):
        self.assertTrue(callable(getattr(Session, "snapshot", None)))
        session = Session(label="trial")
        control = Session(label="trial")
        for move in ("use 681", "A ? one will", "A read will natural", "A ? one will",
                     "B read will personal", "B ? one will", "B uses 2014", "B ? one will",
                     "B + one will", "A - one will"):
            self.assertEqual(session.turn(move), control.turn(move))
            view = session.snapshot()
            self.assertEqual(session, control)
        self.assertEqual((view.label, view.line, view.depth), ("trial", 10, 0))
        self.assertEqual(view.books, ("681",))
        self.assertEqual(tuple(view.voices), ("A", "B"))
        a, b = view.voices.values()
        self.assertEqual((a.books, b.books), ((), ("2014",)))
        self.assertEqual(a.lexicon, {"will": "natural"})
        self.assertEqual(b.lexicon, {"will": "personal"})
        self.assertEqual(a.claims, {"!count(naturalwills,one)": "A, turn 10"})
        self.assertEqual(b.claims, {"count(personalwills,one)": "B, turn 9"})
        with self.assertRaises(AttributeError):
            view.depth = 1
        with self.assertRaises(AttributeError):
            b.books = ()
        with self.assertRaises(TypeError):
            view.voices["C"] = a
        with self.assertRaises(TypeError):
            b.lexicon["will"] = "natural"
        with self.assertRaises(TypeError):
            a.claims["fusion"] = "trial"

    def test_nested_restoration_and_later_mutation(self):
        self.assertTrue(callable(getattr(Session, "snapshot", None)))
        session = Session()
        session.turn("use 681")
        session.turn("push")
        session.turn("A read will personal")
        outer = session.snapshot()
        session.turn("push")
        session.turn("use none")
        session.turn("A uses 2014")
        session.turn("A + one will")
        inner = session.snapshot()
        session.turn("A read will natural")
        session.turn("A uses none")
        session.turn("A + count(personalwills,one)")
        session.turn("B ~ fusion")
        session.turn("pop")
        self.assertEqual(session.snapshot().voices, outer.voices)
        self.assertEqual(session.snapshot().books, ("681",))
        session.turn("pop")
        self.assertEqual(session.snapshot().voices, {})
        self.assertEqual((outer.depth, inner.depth, session.snapshot().depth), (1, 2, 0))
        self.assertEqual(outer.voices["A"].claims, {})
        self.assertEqual((inner.books, tuple(inner.voices)), ((), ("A",)))
        a = inner.voices["A"]
        self.assertEqual(a.books, ("2014",))
        self.assertEqual(a.lexicon, {"will": "personal"})
        self.assertEqual(a.claims, {"count(personalwills,one)": "A, turn 7"})

    def test_failed_declaration_and_independent_sessions(self):
        self.assertTrue(callable(getattr(Session, "snapshot", None)))
        session, other = Session(), Session()
        empty = session.snapshot()
        self.assertEqual((empty.line, empty.voices), (0, {}))
        with self.assertRaises(ValueError):
            session.turn("B read will missing")
        rejected = session.snapshot()
        self.assertEqual((rejected.line, rejected.voices), (1, {}))
        self.assertEqual(session.voices, {})
        self.assertTrue(session.turn("B ? one will")[0].startswith("AMBIGUOUS"))
        self.assertEqual(session.snapshot().voices["B"].claims, {})
        self.assertEqual(session.samples, [])
        self.assertEqual(other.snapshot(), empty)
        other.turn("B + fusion")
        self.assertEqual(session.snapshot().voices["B"].claims, {})
        self.assertEqual(rejected.voices, {})
        self.assertEqual(session.line, 2)
