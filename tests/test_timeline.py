"""Observe actual replay without adding judgments."""
import importlib.util
import json
import subprocess
import sys
import unittest

from casaubon import dialogue
from casaubon.registry import CASES, ROOT


class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.timeline"),
                             "missing transcript debugger")
        from casaubon import timeline
        self.timeline = timeline

    def case(self, number, who, question):
        case = CASES[number]
        lines = case.path.read_text(encoding="utf-8").splitlines()
        session, trace = self.timeline.trace(lines, who, question, case.name + "/dialogue.txt")
        self.assertEqual(session, dialogue.replay(case.path, quiet=True))
        return {turn["line"]: turn for turn in trace["turns"]}

    def test_pooled_restoration(self):
        p = "count(principles,two)"
        turns = self.case("13", "Q&A", p)
        self.assertEqual(turns[19]["before"], turns[22]["after"])
        self.assertEqual(turns[20]["after"]["local"][p], "Q, turn 20")
        self.assertEqual(turns[20]["evidence_changes"], {p: "gained"})
        self.assertEqual(turns[22]["evidence_changes"], {p: "lost"})
        self.assertEqual(turns[22]["before"]["verdict"], "BOTH")
        self.assertEqual(turns[22]["after"]["verdict"], "OPPOSED")
        self.assertIn("Augustine5", str(turns[22]["after"]["proofs"]["!" + p]))

    def test_replay_parity(self):
        for key in CASES:
            with self.subTest(case=key):
                turns = self.case(key, "A", "concord")
                replay = dialogue.Session()
                for line in CASES[key].path.read_text(encoding="utf-8").splitlines():
                    docs, local = replay.context(["A"])
                    reply = replay.turn(line)
                    if not reply:
                        self.assertNotIn(replay.line, turns)
                        continue
                    turn = turns[replay.line]
                    self.assertEqual(turn["reply"], reply)
                    self.assertEqual(turn["before"]["documents"], list(docs))
                    self.assertEqual(turn["before"]["local"], local)
                    docs, local = replay.context(["A"])
                    self.assertEqual(turn["after"]["documents"], list(docs))
                    self.assertEqual(turn["after"]["local"], local)
                    self.assertEqual(turn["after"]["depth"], len(replay.stack))
                    known = dialogue.close(docs, local)
                    self.assertEqual(turn["after"]["verdict"],
                                     dialogue.status(known, "concord").upper())

    def test_readings_keep_watch_fixed(self):
        turns = self.case("07", "A&B", "count(personalwills,one)")
        self.assertEqual([turns[n]["reply"][0].split()[0] for n in (3, 5, 11, 14)],
                         ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
        self.assertEqual(turns[4]["before"]["speakers"]["A"]["readings"], {})
        speakers = turns[10]["after"]["speakers"]
        self.assertEqual([speakers[n]["readings"]["will"] for n in "AB"],
                         ["natural", "personal"])
        self.assertEqual(turns[10]["after"]["verdict"], "OPEN")
        self.assertEqual(turns[13]["after"]["documents"], ["681", "2014"])
        self.assertEqual(turns[13]["after"]["verdict"], "SUPPORTED")

    def test_negative_watch_and_cross_speaker_proof(self):
        p = "!theotokos(mary)"
        turns = self.case("10", "A&B", p)
        self.assertEqual([turns[n]["after"]["verdict"] for n in (7, 8, 12, 15)],
                         ["OPEN", "OPPOSED", "BOTH", "OPEN"])
        proof = turns[8]["after"]["proofs"][p[1:]]
        for origin in ("A, turn 3", "B, turn 4", "B, turn 8"):
            self.assertIn(origin, str(proof))
        self.assertEqual(turns[15]["evidence_changes"], {p: "lost", p[1:]: "lost"})

    def test_nested_scopes_report_and_replaced_subproof(self):
        lines = ["use 681", "A ~ concord", "push", "A read will natural",
                 "push", "use 2014", "A + concord", "pop", "pop"]
        p = "!count(naturalwills,one)"
        session, trace = self.timeline.trace(lines, "A", p)
        self.assertEqual(session, dialogue.run(lines, quiet=True))
        self.assertEqual(len(session.samples), 1)
        turns = trace["turns"]
        self.assertEqual(turns[1]["before"], turns[1]["after"])
        self.assertEqual(turns[1]["evidence_changes"], {})
        self.assertEqual(turns[5]["after"]["depth"], 2)
        self.assertEqual(turns[5]["evidence_changes"], {p: "replaced"})
        self.assertFalse(turns[5]["verdict_changed"])
        self.assertEqual(turns[4]["before"], turns[7]["after"])
        self.assertEqual(turns[2]["before"], turns[8]["after"])
        self.assertIn("replaced", self.timeline.render(trace))

    def test_duplicate_commitments_keep_both_origins(self):
        _, trace = self.timeline.trace(["B + concord", "A + concord"], "A&B", "concord")
        change = trace["turns"][1]
        self.assertEqual(change["after"]["local"]["concord"], "A, turn 2")
        self.assertEqual(change["after"]["speakers"]["B"]["claims"]["concord"], "B, turn 1")
        self.assertEqual(change["evidence_changes"], {"concord": "replaced"})

    def test_diagnostics(self):
        for line in ("pop", "push", "bad move", "A&B ? concord", "use unknown"):
            with self.subTest(line=line), self.assertRaisesRegex(ValueError, "trial:3"):
                self.timeline.trace(["", "# note", line], "A&B", "concord", "trial")
        for who, question in (("A&", "concord"), ("A", "one will"), ("A", "god(human)")):
            with self.assertRaises(ValueError):
                self.timeline.trace([], who, question)

    def test_cli(self):
        def invoke(*args):
            return subprocess.run([sys.executable, "-B", "-m", "casaubon.timeline", *args],
                                  cwd=ROOT, capture_output=True, encoding="utf-8")

        args = ("13", "Q&A", "count(principles,two)")
        for flags in ((), ("--json",)):
            result = invoke(*args, *flags)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, invoke(*args, *flags).stdout)
            if flags:
                self.assertEqual(json.loads(result.stdout)["turns"][-1]["line"], 23)
            else:
                self.assertIn("22  pop", result.stdout)
                self.assertIn("BOTH → OPPOSED", result.stdout)
        for args in [("99", "A", "concord"), ("07", "A", "one will")]:
            result = invoke(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
