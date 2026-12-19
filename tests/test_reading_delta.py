import unittest

from casaubon import readings


class ReadingDeltaTests(unittest.TestCase):
    def test_will_keeps_original_occurrences_and_skips_controls(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        questions = ["count(naturalwills,two)", " One   WILL ", "one nature",
                     "!two wills", " One   WILL "]
        left, right = {"will": "natural"}, {"will": "personal"}
        rows = readings.reading_delta(questions, "681", left, right)
        self.assertEqual([(r["position"], r["question"]) for r in rows],
                         [(2, " One   WILL "), (4, "!two wills"), (5, " One   WILL ")])
        self.assertEqual(rows[0]["left"], {"claim": "count(naturalwills,one)",
                                          "verdict": "opposed", "ambiguous": False})
        self.assertEqual(rows[0]["right"], {"claim": "count(personalwills,one)",
                                           "verdict": "open", "ambiguous": False})
        self.assertEqual(rows[1]["left"]["claim"], "!count(naturalwills,two)")
        self.assertEqual(rows[1]["left"]["verdict"], "opposed")
        self.assertEqual(rows[1]["right"]["claim"], "!count(personalwills,two)")
        self.assertEqual(readings.reading_delta(questions, "681", left, left), [])

    def test_nature_changes_even_with_equal_verdicts(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        fusion = {"nature": "fusion"}
        row, = readings.reading_delta(["one nature"], "553", fusion, {"nature": "number"})
        self.assertEqual([(row[s]["claim"], row[s]["verdict"]) for s in ("left", "right")],
                         [("fusion", "opposed"), ("count(natures,one)", "opposed")])
        row, = readings.reading_delta(["one incarnate nature"], "553",
                                      {"nature": "union"}, fusion)
        self.assertEqual(row["left"]["claim"], "united")
        self.assertEqual(row["left"]["verdict"], "supported")

    def test_missing_reading_on_either_side_is_distinct_from_open(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        left, right = {"nature": "union"}, {"will": "personal"}
        will, nature = readings.reading_delta(["one will", "one nature"], "681", left, right)
        unresolved = {"claim": None, "verdict": None, "ambiguous": True}
        self.assertEqual(will["left"], unresolved)
        self.assertEqual(will["right"]["verdict"], "open")
        self.assertEqual(nature["right"], unresolved)
        self.assertEqual((left, right), ({"nature": "union"}, {"will": "personal"}))
        cairo, = readings.reading_delta(["one will"], "2014", {}, right)
        self.assertEqual(cairo["right"]["verdict"], "supported")

    def test_validate_both_environments_even_for_unused_axes(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        for bad in ({"wills": "natural"}, {"nature": "personal"}, {"will": None}):
            for left, right in ((bad, {}), ({}, bad)):
                with self.subTest(left=left, right=right), self.assertRaises(ValueError):
                    readings.reading_delta(["one will"], "681", left, right)
        for questions, document in [(["one will"], "missing"), (["mind(icon)"], "681"),
                                    ("one will", "681"), ([None], "681")]:
            with self.subTest(questions=questions, document=document), self.assertRaises(ValueError):
                readings.reading_delta(questions, document, {}, {})
