import unittest

from casaubon import readings


class GregoryComparisonTests(unittest.TestCase):
    def test_reading_and_objection_change_different_answers(self):
        self.assertTrue(hasattr(readings, "reading_premise_comparison"))
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        healing = "healed(intellect)"
        questions = ["God suffered", human, healing, "!God suffered",
                     "!" + human, "!" + healing, human, "God suffered"]
        flesh, divinity = {"suffering": "flesh"}, {"suffering": "divinity"}
        rows = readings.reading_premise_comparison(
            questions, "Gregory101", flesh, divinity, "!mind(word)")
        self.assertEqual([(r["position"], r["question"]) for r in rows],
                         list(enumerate(questions, 1)))
        columns = ("baseline", "reading_only", "premise_only")
        self.assertEqual([[r[c]["verdict"] for c in columns] for r in rows], [
            ["supported", "opposed", "supported"],
            ["supported", "supported", "supported"],
            ["open", "open", "opposed"],
            ["opposed", "supported", "opposed"],
            ["opposed", "opposed", "opposed"],
            ["open", "open", "supported"],
            ["supported", "supported", "supported"],
            ["supported", "opposed", "supported"],
        ])
        for column, sense in zip(columns, (human, divine, human)):
            self.assertEqual([r[column]["claim"] for r in rows],
                             [sense, human, healing, "!" + sense, "!" + human,
                              "!" + healing, human, sense])
            self.assertFalse(any(r[column]["ambiguous"] for r in rows))

    def test_premise_cannot_resolve_an_unread_phrase(self):
        self.assertTrue(hasattr(readings, "reading_premise_comparison"))
        compare = readings.reading_premise_comparison
        phrase, typed = compare([" God suffered ", "healed(intellect)"], "Gregory101",
                                {}, {"suffering": "flesh"}, "!mind(word)")
        unresolved = {"claim": None, "verdict": None, "ambiguous": True}
        self.assertEqual(phrase["question"], " God suffered ")
        self.assertEqual(phrase["baseline"], unresolved)
        self.assertEqual(phrase["premise_only"], unresolved)
        self.assertEqual(phrase["reading_only"]["verdict"], "supported")
        self.assertEqual(typed["baseline"], {"claim": "healed(intellect)",
                                             "verdict": "open", "ambiguous": False})
        with self.assertRaises(ValueError):
            compare(["God suffered"], "Gregory101", {}, {}, "God suffered")
