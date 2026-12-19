import json
import subprocess
import sys
import unittest

from casaubon import dialogue, readings
from casaubon.registry import ROOT


class ReadingCostCliTests(unittest.TestCase):
    def cli(self, *args, status=0):
        result = subprocess.run([sys.executable, "-B", "-m", "casaubon.readings", *args],
                                cwd=ROOT, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, status, result.stderr)
        if status:
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_cost_json_and_cutoff(self):
        args = ("one nature", "553", "681", "--cost", "--json")
        full = json.loads(self.cli(*args))
        self.assertEqual(full, readings.reading_cost("one nature", ["553", "681"]))
        self.assertEqual(full["minimum"], ["553", "681"])
        self.assertEqual(full["checked"], 4)
        limited = json.loads(self.cli(*args, "--max-checks", "2"))
        self.assertTrue(limited["truncated"])
        self.assertIsNone(limited["minimum"])
        self.assertEqual(limited["checked"], 2)
        self.assertEqual([limited["lower_bound"], limited["upper_bound"]], [1, 2])
        self.assertEqual(limited["rows"], full["rows"])

    def test_cost_text_and_ties(self):
        args = ("one nature", "553", "--cost")
        self.assertIn("Tied verdicts  fusion, number", self.cli(*args))
        self.assertEqual(json.loads(self.cli(*args, "--json"))["indistinguishable"],
                         [["fusion", "number"]])
        expanded = ("one nature", "553", "681", "2014", "--cost")
        self.assertEqual(json.loads(self.cli(*expanded, "--json"))["minimum"], ["2014"])
        self.assertIn("Minimum  2014", self.cli(*expanded))
        limited = self.cli("one nature", "553", "681", "--cost", "--max-checks", "2")
        for fragment in ("TRUNCATED", "[1, 2]", "count(natures,one)", "681 OPEN"):
            self.assertIn(fragment, limited)
        self.assertIn("Minimum  (empty set)", self.cli("one will", "553", "--cost"))

    def test_modes_and_errors(self):
        registry = self.cli("--cost", "!one will", "--json", "--max-checks", "0")
        self.assertEqual(json.loads(registry), readings.reading_cost("!one will", max_checks=0))
        table = self.cli("one nature", "553", "--reading", "union", "--c", "--json")
        self.assertEqual(json.loads(table), readings.reading_table(
            "one nature", "553", reading="union", credits=True))
        for opts in [("--cost", "--reading", "union"), ("--cost", "--with-passages"),
                     ("--cost", "--credits"), ("--max-checks", "0"),
                     ("--cost", "--max-checks", "-1"), ("--cost", "--max-checks", "1.5")]:
            with self.subTest(opts=opts):
                self.cli("one nature", "553", "--json", *opts, status=2)


class ReadingCostTests(unittest.TestCase):
    def test_two_documents_and_exact_budget(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        keys = ["553", "681", "553"]
        result = readings.reading_cost(" One  Nature ", iter(keys), max_checks=4)
        self.assertEqual(result["documents"], ["553", "681"])
        self.assertEqual(result["minimum"], ["553", "681"])
        self.assertEqual(result["indistinguishable"], [])
        self.assertEqual(result["checked"], 4)
        self.assertFalse(result["truncated"])
        self.assertEqual((result["lower_bound"], result["upper_bound"]), (2, 2))
        self.assertEqual([row["vector"] for row in result["rows"]],
                         [["supported", "open"], ["opposed", "open"], ["opposed", "opposed"]])
        limited = readings.reading_cost("one nature", keys, max_checks=2)
        self.assertTrue(limited["truncated"])
        self.assertIsNone(limited["minimum"])
        self.assertEqual(limited["checked"], 2)
        self.assertEqual((limited["lower_bound"], limited["upper_bound"]), (1, 2))
        self.assertEqual(limited["rows"], result["rows"])
        self.assertEqual(limited["indistinguishable"], [])

    def test_full_vector_ties_and_empty_minimum(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        partial = readings.reading_cost("one nature", "553")
        self.assertEqual(partial["indistinguishable"], [["fusion", "number"]])
        self.assertEqual(partial["minimum"], ["553"])
        tied = readings.reading_cost("one will", "553", max_checks=1)
        self.assertEqual(tied["indistinguishable"], [["natural", "personal"]])
        self.assertEqual(tied["minimum"], [])
        self.assertFalse(tied["truncated"])
        self.assertEqual(readings.reading_cost("one will", ["2014", "681"])["minimum"],
                         ["2014"])
        self.assertEqual(readings.reading_cost("one will")["documents"], list(dialogue.DOCS))

    def test_signed_tables_against_pairwise_reference(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        keys = ["325", "553", "681", "2014", "Leo28"]
        for phrase in dialogue.PHRASES:
            for query in (phrase, "!" + phrase):
                with self.subTest(query=query):
                    table = readings.reading_table(query, keys)
                    result = readings.reading_cost(query, keys)
                    rows = [{"sense": row["sense"], "claim": row["claim"],
                             "vector": [cell["verdict"] for cell in row["cells"]]}
                            for row in table["rows"]]
                    self.assertEqual(result["rows"], rows)
                    # Each unequal pair requires a hit on some differing document.
                    differences = [{i for i, (a, b) in enumerate(zip(x["vector"], y["vector"]))
                                    if a != b}
                                   for j, x in enumerate(rows) for y in rows[:j]]
                    subsets = [[i for i in range(len(keys)) if mask & (1 << i)]
                               for mask in range(1 << len(keys))]
                    best = min((s for s in subsets if all(d.intersection(s) for d in differences if d)),
                               key=lambda s: (len(s), s))
                    self.assertEqual(result["minimum"], [keys[i] for i in best])

    def test_zero_budget_and_invalid_inputs(self):
        self.assertTrue(hasattr(readings, "reading_cost"))
        result = readings.reading_cost("one will", "681", max_checks=0)
        self.assertTrue(result["truncated"])
        self.assertIsNone(result["minimum"])
        self.assertEqual(result["checked"], 0)
        for limit in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                readings.reading_cost("one will", "681", max_checks=limit)
        for phrase, keys in [("one will", []), ("one will", "missing"), ("fusion", "553")]:
            with self.assertRaises(ValueError):
                readings.reading_cost(phrase, keys, max_checks=0)
