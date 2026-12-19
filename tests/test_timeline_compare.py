"""Compare separate and pooled watches."""
import json
import subprocess
import sys
import unittest

from casaubon import dialogue, timeline
from casaubon.registry import CASES, ROOT


class ComparisonTests(unittest.TestCase):
    def test_trial_against_separate_watches(self):
        self.assertTrue(hasattr(timeline, "compare"))
        lines = CASES["10"].path.read_text(encoding="utf-8").splitlines()
        title = "theotokos(mary)"
        session, record = timeline.trace(lines, "A&B", "!" + title)
        original = json.dumps(record)
        rows = timeline.compare(record)
        self.assertEqual(json.dumps(record), original)
        self.assertEqual(session, dialogue.run(lines, quiet=True))
        for name in ("A", "B", "A&B"):
            _, single = timeline.trace(lines, name, "!" + title)
            self.assertEqual([(r["line"], r["verdicts"][name]) for r in rows],
                             [(t["line"], t["after"]["verdict"]) for t in single["turns"]])
        by_line = {r["line"]: r for r in rows}
        self.assertEqual([r["line"] for r in rows if r["distributed"]], list(range(8, 15)))
        proof = by_line[8]["distributed"][title]
        self.assertEqual(proof["first_line"], 8)
        self.assertTrue(proof["gained"])
        self.assertEqual(proof["additions"], {
            "A": ["god(word)", "sameperson(child,word)"], "B": ["born(child,mary,human)"]})
        self.assertEqual([(g["claim"], g["origin"]) for g in proof["grants"] if g["new"]],
                         [("sameperson(child,word)", "B, turn 8")])
        self.assertEqual(by_line[12]["verdicts"], {"A": "SUPPORTED", "B": "OPEN", "A&B": "BOTH"})
        self.assertFalse(by_line[12]["distributed"][title]["gained"])
        self.assertEqual(by_line[15]["verdicts"]["A&B"], "OPEN")

    def test_reduced_trial_by_deletion(self):
        self.assertTrue(hasattr(timeline, "compare"))
        lines = ["A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)"]
        title = "theotokos(mary)"
        _, record = timeline.trace(lines, "A&B", title)
        detail = timeline.compare(record)[-1]["distributed"][title]
        self.assertEqual(detail["first_line"], 3)
        for i in range(len(lines)):
            trial = dialogue.run(lines[:i] + lines[i+1:], quiet=True)
            self.assertNotIn(title, dialogue.close(*trial.context(["A", "B"])))
        for name, additions in detail["additions"].items():
            own = [line for line in lines if line.startswith(name + " ")]
            trial = dialogue.run(own + [f"{name} + {p}" for p in additions], quiet=True)
            self.assertIn(title, dialogue.close(*trial.context([name])))

    def test_shared_grant_and_restoration(self):
        self.assertTrue(hasattr(timeline, "compare"))
        lines = ["use Nestorius", "A + born(child,mary,human)", "B + sameperson(child,word)",
                 "push", "A uses 431", "pop"]
        title = "theotokos(mary)"
        _, record = timeline.trace(lines, "A&B", title)
        rows = timeline.compare(record)
        first = rows[2]["distributed"][title]
        self.assertEqual(first["additions"], {"A": ["sameperson(child,word)"],
                                              "B": ["born(child,mary,human)"]})
        self.assertIn("Nestorius · Reply", str(first["grants"]))
        self.assertEqual(next(g["providers"] for g in first["grants"] if g["claim"] == "god(word)"),
                         ["A", "B"])
        self.assertEqual(rows[4]["distributed"], {})
        restored = rows[5]["distributed"][title]
        self.assertEqual(restored["first_line"], 3)
        self.assertFalse(restored["gained"])
        self.assertFalse(any(g["new"] for g in restored["grants"]))

    def test_cli_supplement_is_not_distributed(self):
        self.assertTrue(hasattr(timeline, "compare"))
        cmd = [sys.executable, "-B", "-m", "casaubon.timeline", "07", "A&B",
               "count(personalwills,one)", "--compare"]

        def invoke(*flags):
            return subprocess.run([*cmd, *flags], cwd=ROOT, capture_output=True, encoding="utf-8")

        rows = json.loads(invoke("--json").stdout)["turns"]
        self.assertFalse(any(r["distributed"] for r in rows))
        self.assertIn("A OPEN  B SUPPORTED  A&B SUPPORTED", invoke().stdout)
        self.assertNotEqual(invoke("--evidence").returncode, 0)
