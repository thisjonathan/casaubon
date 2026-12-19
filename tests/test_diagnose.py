"""Opt-in dialogue binding histories, from accepted turns only."""
import json
import subprocess
import sys
import unittest

from casaubon.registry import ROOT


class BindingTests(unittest.TestCase):
    def cli(self, *args, data="", status=0):
        result = subprocess.run([sys.executable, "-B", "-m", "casaubon.lint", *args],
                                cwd=ROOT, input=data.encode(), capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout.decode()

    def bindings(self, *paths, data=""):
        rows = json.loads(self.cli("--bindings", "--json", *paths, data=data))
        return {row["line"]: row for row in rows if row["code"] == "BINDING"}

    def test_shipped_readings_and_pooled_derivations(self):
        wills = self.bindings("sources/07-wills/dialogue.txt")
        self.assertEqual({n: r["queries"] for n, r in wills.items()}, {4: [5, 6], 10: [11, 14]})
        trial = self.bindings("sources/10-premises/dialogue.txt")
        self.assertEqual({n: r["queries"] for n, r in trial.items()},
                         {3: [11, 13], 4: [11, 13], 8: [11, 13], 12: [13]})
        self.assertEqual(trial[12]["value"], "!theotokos(mary)")
        self.assertEqual((trial[8]["state"], trial[8]["end"]), ("popped", 15))

    def test_nested_restoration_same_value_and_independent_voices(self):
        data = """A read will natural
B read will personal
push
A read will personal
push
A read will personal
A ? ! ONE  WILL # inner
B ? one will
pop
A ? two wills
A read will natural
pop
A ? one will
"""
        self.assertEqual(self.cli(data=data), "")
        rows = self.bindings(data=data)
        self.assertEqual([(n, r["state"], r["end"], r["queries"]) for n, r in rows.items()],
                         [(1, "active", None, [13]), (2, "active", None, [8]),
                          (4, "superseded", 11, [10]), (6, "popped", 9, [7]),
                          (11, "popped", 12, [])])
        self.assertEqual(rows[1]["shadows"], [[4, 12]])
        self.assertEqual(rows[4]["shadows"], [[6, 9]])
        self.assertIn("never queried", rows[11]["message"])
        self.assertIn("restored", self.cli("--bindings", data=data))

    def test_signed_rebinding_and_proof_selection(self):
        data = """A + fusion
A - fusion
A - !fusion
B + fusion
push
A + fusion
A&B ? !fusion
pop
B&A ? fusion
A ? fusion
A ? union
"""
        rows = self.bindings(data=data)
        self.assertEqual((rows[1]["state"], rows[1]["end"]), ("superseded", 3))
        self.assertEqual(rows[3]["shadows"], [[6, 8]])
        self.assertEqual([r["queries"] for r in rows.values()],
                         [[], [7, 9, 10], [10], [9], [7]])
        self.assertEqual(rows[3]["masked"], [{"line": 9, "origin": "B, turn 4"}])

    def test_document_precedence_and_temporary_reading(self):
        rows = self.bindings("sources/02-hypostasis/dialogue.txt")
        self.assertEqual(rows[4]["shadows"], [[12, 14]])
        self.assertEqual(rows[4]["queries"], [15])
        self.assertEqual(rows[5]["queries"], [])
        self.assertEqual([item["line"] for item in rows[5]["masked"]], [8, 15])
        self.assertTrue(all(item["origin"].startswith("362 · ") for item in rows[5]["masked"]))

    def test_reports_and_assertions_are_not_questions(self):
        data = "A read nature fusion\nA ~ one nature\nA + one nature\nA ? fusion\n"
        rows = self.bindings(data=data)
        self.assertEqual(rows[1]["queries"], [])
        self.assertEqual(rows[1]["utterances"], [2, 3])
        self.assertEqual(rows[3]["queries"], [4])
        self.cli("--bindings", "--strict", data=data)

    def test_incomplete_input_keeps_only_normal_diagnostics(self):
        for error in ("bad move", "A read will unknown", "push"):
            with self.subTest(error=error):
                data = f"A + fusion\n{error}\nA read will natural\n"
                baseline = self.cli("--json", data=data, status=1)
                self.assertEqual(self.cli("--bindings", "--json", data=data, status=1), baseline)
