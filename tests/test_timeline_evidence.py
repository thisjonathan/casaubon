"""Evidence across turns, including grounds hidden by the selected proof."""
import json
import subprocess
import sys
import unittest

from casaubon import dialogue, timeline
from casaubon.registry import CASES, ROOT


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(timeline, "evidence_history"))
        self.history = timeline.evidence_history

    def test_pool_deduction_and_later_denial(self):
        lines = CASES["10"].path.read_text(encoding="utf-8").splitlines()
        p = "theotokos(mary)"
        session, record = timeline.trace(lines, "A&B", "!" + p)
        baseline = json.dumps(record)
        events = self.history(record)
        self.assertEqual([(e["line"], e["speaker"], e["sign"], e["change"])
                          for e in events], [
            (8, "A&B", p, "gained"),
            (12, "A", "!" + p, "gained"), (12, "A&B", "!" + p, "gained"),
            (15, "A", "!" + p, "retracted"), (15, "A&B", "!" + p, "retracted"),
            (15, "A&B", p, "retracted")])
        self.assertEqual(self.history(record, kind="deduction", first_only=True), events[:1])
        self.assertEqual(self.history(record, speaker="B"), [])
        self.assertEqual(self.history(record, side="query", speaker="A"), [events[1], events[3]])
        for origin in ("A, turn 3", "B, turn 4", "B, turn 8"):
            self.assertIn(origin, str(events[0]["proof"]))
        self.assertEqual(events[1]["verdict"], "SUPPORTED")
        self.assertEqual(events[2]["verdict"], "BOTH")
        self.assertEqual(json.dumps(record), baseline)
        self.assertEqual(session, dialogue.run(lines, quiet=True))

    def test_hidden_deduction_and_restoration(self):
        lines = ["# trial", "A uses 1994", "", "push", "A uses none",
                 "A ~ theotokos(mary)", "pop # restore", "A - theotokos(mary)"]
        _, record = timeline.trace(lines, "A", "theotokos(mary)")
        events = self.history(record)
        self.assertEqual([(e["line"], e["kind"], e["change"]) for e in events], [
            (2, "direct", "gained"), (2, "deduction", "gained"),
            (5, "direct", "retracted"), (5, "deduction", "retracted"),
            (7, "direct", "restored"), (7, "deduction", "restored"),
            (8, "direct", "gained")])
        self.assertIn("1994 · Union and Marian titles", events[0]["proof"][0])
        self.assertIn("title ·", events[1]["proof"][0])
        self.assertEqual(self.history(record, first_only=True), events[:2] + events[-1:])
        self.assertEqual(events[-1]["sign"], "!theotokos(mary)")
        self.assertEqual(events[-1]["verdict"], "BOTH")
        for filters in (dict(speaker="B"), dict(kind="proof"), dict(side="negative")):
            with self.assertRaises(ValueError):
                self.history(record, **filters)

    def test_shared_premise_replacement_and_pop(self):
        _, record = timeline.trace(["use 681", "push", "use 2014", "pop"],
                                   "A&B", "count(naturalwills,one)")
        events = self.history(record, side="opposite")
        self.assertEqual([e["speaker"] for e in events if e["first"]], ["A", "B", "A&B"])
        rows = self.history(record, speaker="B")
        self.assertEqual([e["change"] for e in rows], ["gained", "replaced", "restored"])
        self.assertEqual(rows[0]["proof"], rows[2]["proof"])
        self.assertIn("2014", str(rows[1]["proof"]))
        self.assertEqual(rows[2]["previous_proof"], rows[1]["proof"])
        self.assertIsNone(rows[0]["previous_proof"])

    def test_tied_first_grants_and_partial_withdrawal(self):
        _, record = timeline.trace(["use 681 2014", "use 681"],
                                   "A", "count(naturalwills,two)")
        events = self.history(record, kind="direct")
        self.assertEqual([(e["line"], e["first"], e["change"]) for e in events],
                         [(1, True, "gained"), (1, True, "gained"), (2, False, "retracted")])
        self.assertEqual(events[2]["proof"], events[1]["proof"])
        self.assertEqual(events[2]["verdict"], "SUPPORTED")

    def test_cli(self):
        cmd = [sys.executable, "-B", "-m", "casaubon.timeline", "07", "A&B",
               "count(personalwills,one)", "--evidence", "--speaker", "B", "--first"]

        def invoke(*flags):
            return subprocess.run([*cmd, *flags], cwd=ROOT, capture_output=True,
                                  encoding="utf-8", check=True).stdout

        rows = json.loads(invoke("--json"))["events"]
        self.assertEqual([(e["line"], e["speaker"]) for e in rows], [(13, "B")])
        self.assertIn("13  B uses 2014", invoke())
