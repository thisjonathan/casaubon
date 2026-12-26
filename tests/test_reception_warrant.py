"""Private rules for Leo IV, separate from dialogue vocabulary."""
from itertools import product
from pathlib import Path
import unittest

from casaubon import dialogue, theory
from casaubon.corpus import DOCS, Rule


ROOT = Path(__file__).resolve().parents[1]
CLAUSE = "For each form does what is proper to it with the co-operation of the other"
RULES = {
    "cite": Rule(("cooperation",), "cite Leo", "Allow citation for cooperation."),
    "infer": Rule(("cooperation", "distinct principles"), "two",
                  "Assign one distinct natural principle to each of the two forms."),
    "diction": Rule(("two", "precedent"), "teach", "Approved wording accompanies the count."),
    "sense": Rule(("two", "sense suffices"), "teach", "The inference licenses the formula."),
}


def trial(infer, license_by_sense, precedent=False):
    inputs = {"cooperation"}
    if infer:
        inputs.add("distinct principles")
    if license_by_sense:
        inputs.add("sense suffices")
    if precedent:
        inputs.add("precedent")
    return theory.closure(inputs, RULES)


class ReceptionWarrantTests(unittest.TestCase):
    def test_documented_comparison(self):
        exercise = (ROOT / "docs/research/reading-test.md").read_text(encoding="utf-8")
        self.assertIn("> " + CLAUSE + "\n", exercise)
        study = (ROOT / "docs/history/reception.md").read_text(encoding="utf-8")
        section = study.split("## When could Leo’s words authorize a formula?")[1].split(
            "## Why this passage")[0]
        rows = []
        for infer, license_by_sense in product((False, True), repeat=2):
            known = trial(infer, license_by_sense)
            flags = (infer, license_by_sense, "two" in CLAUSE.lower().split(),
                     "two" in known, "teach" in known, "cite Leo" in known)
            rows.append("| " + " | ".join("yes" if flag else "no" for flag in flags) + " |")
        self.assertEqual([line for line in section.splitlines()
                          if line.startswith(("| yes |", "| no |"))], rows)
        self.assertIn(CLAUSE, " ".join(section.split()))

    def test_distinguishing_observations(self):
        strict = trial(True, False)
        self.assertEqual(strict, {"cooperation", "cite Leo", "distinct principles", "two"})
        self.assertEqual(trial(True, True) - strict, {"sense suffices", "teach"})
        visible = {"cite Leo", "teach"}
        self.assertEqual(strict & visible, trial(False, False) & visible)
        self.assertNotIn("two", trial(False, False))
        for infer, license_by_sense, precedent in product((False, True), repeat=3):
            known = trial(infer, license_by_sense, precedent)
            self.assertEqual("two" in known, infer)
            self.assertEqual("teach" in known, infer and (license_by_sense or precedent))
            self.assertIn("cite Leo", known)
        self.assertFalse(theory.closure({"distinct principles", "sense suffices", "precedent"},
                                        RULES) & {"cite Leo", "teach", "two"})

    def test_independent_registered_passages(self):
        count = "count(operations,two)"
        self.assertEqual(set(DOCS["Leo28"].claims), {"crucified(word,human)"})
        self.assertEqual(dialogue.status(dialogue.close(["Leo28"]), count), "open")
        self.assertEqual(DOCS["681"].claims[count], "Exposition, natural volitions and action")
        council = dialogue.close(["681"])
        self.assertEqual(dialogue.status(council, count), "supported")
        self.assertEqual(dialogue.status(council, "count(operations,one)"), "opposed")
