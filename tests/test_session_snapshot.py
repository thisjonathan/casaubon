"""Viewer snapshots preserve the current scope without taking a turn."""
from collections import defaultdict
from copy import deepcopy
import unittest

from casaubon.dialogue import Session, Speaker, close, status


class SessionSnapshotTests(unittest.TestCase):
    def test_live_speaker_selection_rejects_strings_before_judgment(self):
        session = Session()
        session.turn("A uses 2014")
        session.turn("AB read will personal")
        claim = "count(personalwills,one)"
        before = deepcopy(session)
        for method, args in ((session.context, ("AB",)),
                             (session.judge, ("AB", claim)),
                             (session.judge, ("AB", "god(icon)"))):
            with self.subTest(method=method.__name__, args=args):
                with self.assertRaises((TypeError, ValueError)) as error:
                    method(*args)
                self.assertIsInstance(error.exception, TypeError)
                self.assertEqual(str(error.exception),
                                 "Pass a sequence of speaker names, e.g. ('Alice',).")
                self.assertEqual(session, before)

        self.assertEqual(session.context(("AB",)), ((), {}))
        self.assertEqual(session.judge(("AB",), claim)[0], f"OPEN  {claim}")
        self.assertEqual(session.judge(("A", "B"), claim)[0], f"SUPPORTED  {claim}")
        self.assertEqual(session.samples, [
            ((), (), claim, "open", "session line 2, AB"),
            (("2014",), (), claim, "supported", "session line 2, A & B"),
        ])
        self.assertEqual(session.context(iter(("AB",))), session.context(("AB",)))
        self.assertEqual(session.judge(iter(("AB",)), claim), [f"OPEN  {claim}"])
        self.assertEqual(session.samples[-1], session.samples[0])

    def test_live_speaker_selection_rejects_strings_before_iteration(self):
        class Name(str):
            def __iter__(self):
                raise AssertionError("A bare speaker name was iterated")

        session = Session()
        with self.assertRaises(TypeError):
            session.context(Name("AB"))
        with self.assertRaises(TypeError):
            session.judge(Name("AB"), "count(personalwills,one)")

    def test_live_speaker_selection_preserves_names_and_iterator_order(self):
        session = Session()
        session.turn("AB uses 2014")
        claim = "count(personalwills,one)"
        self.assertEqual(session.judge(("AB",), claim)[0], f"SUPPORTED  {claim}")
        before = deepcopy(session)
        with self.subTest(people="AB"):
            with self.assertRaises(TypeError):
                session.judge("AB", claim)
            self.assertEqual(session, before)
        self.assertEqual(session.context(("A", "B")), ((), {}))
        self.assertEqual(session.judge(("A", "B"), claim), [f"OPEN  {claim}"])
        self.assertEqual(session.samples[-1], ((), (), claim, "open", "session line 1, A & B"))
        session.turn("A uses 681")
        saved = session.snapshot()
        self.assertEqual(session.context(iter(("A", "AB"))), (("681", "2014"), {}))
        self.assertEqual(session.judge(iter(("A", "AB")), claim)[0], f"SUPPORTED  {claim}")
        self.assertEqual(session.samples[-1],
                         (("681", "2014"), (), claim, "supported", "session line 2, A & AB"))
        self.assertEqual(session.snapshot(), saved)

    def test_missing_lookups_do_not_create_grants_or_readings(self):
        self.assertTrue(callable(getattr(Session, "snapshot", None)))
        speaker = Speaker(lexicon=defaultdict(str), claims=defaultdict(str))
        session = Session(voices={"A": speaker})
        view = session.snapshot()
        a = view.voices["A"]
        for mapping, key in ((a.claims, "fusion"), (a.lexicon, "will")):
            with self.subTest(key=key), self.assertRaises(KeyError):
                mapping[key]
        self.assertEqual(a.claims, {})
        self.assertEqual(a.lexicon, {})
        self.assertEqual(view, session.snapshot())
        self.assertEqual(status(close(view.books + a.books, a.claims), "fusion"), "open")

    def test_snapshot_detaches_mappings_even_when_copy_returns_self(self):
        self.assertTrue(callable(getattr(Session, "snapshot", None)))

        class AliasingDict(dict):
            def copy(self):
                return self

        for move, claims, lexicon in (
            ("A + fusion", {"fusion": "A, turn 1"}, {}),
            ("A read will natural", {}, {"will": "natural"}),
        ):
            with self.subTest(move=move):
                speaker = Speaker(lexicon=AliasingDict(), claims=AliasingDict())
                session = Session(voices={"A": speaker})
                saved = session.snapshot().voices["A"]
                session.turn(move)
                fresh = session.snapshot().voices["A"]
                self.assertEqual(fresh.claims, claims)
                self.assertEqual(fresh.lexicon, lexicon)
                self.assertEqual(saved.claims, {})
                self.assertEqual(saved.lexicon, {})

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
