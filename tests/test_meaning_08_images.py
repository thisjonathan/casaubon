"""A local premise can separate readings without changing the icon grants."""
import inspect
import json
import unittest

from casaubon import dialogue, readings


class ImagePremiseTests(unittest.TestCase):
    def test_reading_table_keeps_the_cross_local_to_the_trial(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        grants = dict(dialogue.DOCS["787"].claims)
        cross = "crucified(word,human)"
        options = dict(documents="787", direct=True, with_passages=True)
        for phrase, expected in (("God suffered", "supported"), ("!God suffered", "opposed")):
            with self.subTest(phrase=phrase):
                baseline = readings.reading_table(phrase, **options)
                self.assertNotIn("premise", baseline)
                self.assertEqual([row["sense"] for row in baseline["rows"]], ["flesh", "divinity"])
                for row in baseline["rows"]:
                    self.assertEqual(row["cells"], [{"document": "787", "verdict": "open",
                                                     "direct_verdict": "open", "proofs": []}])

                trial = readings.reading_table(phrase, premise=cross, **options)
                self.assertEqual(trial["premise"], cross)
                flesh, divinity = trial["rows"]
                self.assertEqual(divinity, baseline["rows"][1])
                cell, = flesh["cells"]
                self.assertEqual((cell["verdict"], cell["direct_verdict"]), (expected, "open"))
                proof, = cell["proofs"]
                self.assertEqual(proof["claim"], "suffered(word,human)")
                self.assertTrue(proof["origin"].startswith("cross · "))
                self.assertEqual(proof["premises"], [
                    {"claim": cross, "origin": "hypothetical local premise", "premises": []}
                ])
                self.assertEqual(dialogue.DOCS["787"].claims, grants)
                self.assertEqual(readings.reading_table(phrase, **options), baseline)

                denied = readings.reading_table(phrase, premise="!" + cross, **options)
                self.assertEqual(denied, {**baseline, "premise": "!" + cross})
                self.assertEqual(dialogue.DOCS["787"].claims, grants)

    def test_cross_separates_suffering_readings_and_keeps_controls(self):
        self.assertTrue(hasattr(readings, "premise_comparison"))
        grants = dict(dialogue.DOCS["787"].claims)
        table = readings.reading_table("God suffered", "787")
        cross = "crucified(word,human)"
        permission = "permitted(veneration,icon)"
        controls = [permission, cross, "!" + permission, permission]
        report = readings.premise_comparison("787", cross, iter(controls))
        self.assertEqual(json.loads(json.dumps(report)), report)
        self.assertEqual((report["document"], report["hypothetical_premise"]), ("787", cross))
        self.assertEqual([row["claim"] for row in report["controls"]], controls)
        self.assertEqual([(r["direct_verdict"], r["baseline"], r["trial"])
                          for r in report["controls"]], [
            ("supported", "supported", "supported"), ("open", "open", "supported"),
            ("opposed", "opposed", "opposed"), ("supported", "supported", "supported"),
        ])

        # Both nature phrases retain their own occurrences of the shared claims.
        expected = [(sign + phrase, axis, sense, sign + template.format(n=number))
                    for phrase, (axis, number) in dialogue.PHRASES.items()
                    for sign in ("", "!")
                    for sense, template in dialogue.READINGS[axis].items()]
        rows = report["rows"]
        self.assertEqual([(r["phrase"], r["key"], r["sense"], r["claim"]) for r in rows],
                         expected)
        self.assertTrue(all(r["direct_verdict"] == r["baseline"] == "open" for r in rows))
        self.assertEqual([(r["phrase"], r["sense"], r["baseline"], r["trial"])
                          for r in rows if r["key"] == "suffering"], [
            ("god suffered", "flesh", "open", "supported"),
            ("god suffered", "divinity", "open", "open"),
            ("!god suffered", "flesh", "open", "opposed"),
            ("!god suffered", "divinity", "open", "open"),
        ])
        self.assertTrue(all(r["trial"] == "open" for r in rows if r["key"] != "suffering"))
        self.assertEqual(dialogue.DOCS["787"].claims, grants)
        self.assertEqual(readings.reading_table("God suffered", "787"), table)
        self.assertNotIn("premise", table)
        change, = readings.reading_delta(["God suffered", permission], "787",
                                         {"suffering": "flesh"}, {"suffering": "divinity"})
        self.assertEqual(change["question"], "God suffered")
        self.assertEqual([change[s]["verdict"] for s in ("left", "right")], ["open", "open"])

    def test_honour_is_ground_and_its_denial_retains_the_inference(self):
        self.assertTrue(hasattr(readings, "premise_comparison"))
        father = "honourreaches(icon,father)"
        word = "honourreaches(icon,word)"
        trial = readings.premise_comparison("787", "represents(icon,father)", father)
        self.assertEqual(trial["controls"], [
            {"claim": father, "direct_verdict": "open", "baseline": "open", "trial": "open"}
        ])
        conflict = readings.premise_comparison("787", "!" + word, [word, "!" + word])
        self.assertEqual([(r["direct_verdict"], r["baseline"], r["trial"])
                          for r in conflict["controls"]],
                         [("open", "supported", "both"), ("open", "opposed", "both")])

    def test_one_document_and_canonical_signed_inputs(self):
        self.assertTrue(hasattr(readings, "premise_comparison"))
        for bad in (None, ["fusion"], "God suffered", "suffered(icon,human)",
                    "crucified(word, human)", "!!fusion", "fusion united"):
            with self.subTest(premise=bad), self.assertRaises(ValueError):
                readings.premise_comparison("787", bad)
        for bad in ("missing", ["787"]):
            with self.subTest(document=bad), self.assertRaises(ValueError):
                readings.premise_comparison(bad, "fusion")
        for bad in ("God suffered", "sameperson(icon,word)", "!!fusion"):
            with self.subTest(control=bad), self.assertRaises(ValueError):
                readings.premise_comparison("787", "fusion", [bad])
