"""A local count can align two verdicts without changing either document."""
import inspect
import unittest

from casaubon import readings


class WillReadingTests(unittest.TestCase):
    def test_report_identifies_even_an_unused_premise(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        self.assertTrue(hasattr(readings, "_report"))
        denial = "!count(personalwills,one)"
        ordinary = readings.reading_table("two wills", "681")
        trial = readings.reading_table("two wills", "681", premise=denial)
        self.assertNotIn("premise", ordinary)
        self.assertEqual(trial, {**ordinary, "premise": denial})
        lines = list(readings._report(ordinary))
        self.assertNotIn("Hypothetical premise", "\n".join(lines))
        self.assertEqual(list(readings._report(trial)),
                         [lines[0], f"Hypothetical premise  {denial}", *lines[1:]])

    def test_single_premise_distinguishes_personal_counts(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        options = dict(documents=["681", "2014"], direct=True, credits=True)
        for phrase, natural, cairo, answers in (
            ("one will", "opposed", "supported", ("opposed", "opposed", "opposed")),
            ("!one will", "supported", "opposed", ("supported", "supported", "supported")),
            ("two wills", "supported", "opposed", ("open", "supported", "opposed")),
            ("!two wills", "opposed", "supported", ("open", "opposed", "supported")),
        ):
            baseline = readings.reading_table(phrase, **options)
            faculties, subject = baseline["rows"]
            self.assertEqual([c["verdict"] for c in faculties["cells"]], [natural, natural])
            self.assertEqual([c["verdict"] for c in subject["cells"]], ["open", cairo])
            premises = ("!count(personalwills,one)", "count(personalwills,two)",
                        "count(personalwills,three)")
            for premise, expected in zip(premises, answers, strict=True):
                with self.subTest(phrase=phrase, premise=premise):
                    trial = readings.reading_table(phrase, premise=premise, **options)
                    self.assertEqual(trial["premise"], premise)
                    self.assertEqual(trial["rows"][0], faculties)
                    council, agreement = trial["rows"][1]["cells"]
                    self.assertEqual(council["verdict"], expected)
                    self.assertEqual(council["direct_verdict"], "open")
                    self.assertEqual(agreement["direct_verdict"], cairo if "one" in phrase else "open")
                    self.assertEqual(agreement["verdict"], "both" if "one" in phrase or
                                     premise == "count(personalwills,two)" else cairo)
                    if expected == "open":
                        self.assertEqual(council["proofs"], [])
                    else:
                        proof, = council["proofs"]
                        if proof["claim"] != premise:
                            proof, = proof["premises"]
                        self.assertEqual(proof, {"claim": premise, "premises": [],
                                                 "origin": "hypothetical local premise"})
            self.assertEqual(readings.reading_table(phrase, **options), baseline)

    def test_reject_invalid_will_premises(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        args = ("one will", "681")
        baseline = readings.reading_table(*args)
        for bad in ("one will", "!!count(personalwills,one)", "count(personalwills, two)",
                    "count(word,two)", ["count(personalwills,two)"]):
            with self.subTest(premise=bad), self.assertRaises(ValueError):
                readings.reading_table(*args, premise=bad)
        self.assertEqual(readings.reading_table(*args), baseline)

    def test_local_will_counts(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("local", parameters)
        self.assertEqual(parameters["local"].kind, inspect.Parameter.KEYWORD_ONLY)
        two = "count(personalwills,two)"
        denial = "!count(personalwills,one)"
        options = dict(documents=["681", "2014"], direct=True, credits=True)
        for question, expected, cairo in (
            ("one will", "opposed", "supported"),
            ("two wills", "supported", "opposed"),
            ("!one will", "supported", "opposed"),
            ("!two wills", "opposed", "supported"),
        ):
            with self.subTest(question=question):
                baseline = readings.reading_table(question, **options)
                natural, personal = baseline["rows"]
                self.assertEqual([c["verdict"] for c in personal["cells"]], ["open", cairo])
                trial = readings.reading_table(question, local={two: "B's trial"}, **options)
                self.assertEqual(trial["rows"][0], natural)
                self.assertEqual([row["cells"][0]["verdict"] for row in trial["rows"]],
                                 [expected, expected])
                council, agreement = trial["rows"][1]["cells"]
                self.assertEqual(council["direct_verdict"], "open")
                self.assertEqual(agreement["verdict"], "both")
                self.assertEqual(agreement["direct_verdict"], personal["cells"][1]["direct_verdict"])
                proof, = council["proofs"]
                if "one" in question:
                    self.assertEqual(proof["claim"], denial)
                    proof, = proof["premises"]
                self.assertEqual(proof, {"claim": two, "origin": "B's trial", "premises": []})
                alternative = readings.reading_table(question, local={denial: "B denies"}, **options)
                self.assertEqual(alternative["rows"][0], natural)
                cell = alternative["rows"][1]["cells"][0]
                self.assertEqual(cell["verdict"], "open" if "two" in question else expected)
                self.assertEqual(readings.reading_table(question, **options), baseline)

    def test_local_mapping_and_documentary_priority(self):
        self.assertIn("local", inspect.signature(readings.reading_table).parameters)
        args = ("one will", "681")
        for bad in ([], {"one will": "B"}, {"!!fusion": "B"}, {"count(word,one)": "B"},
                    {"count(personalwills, two)": "B"}, {"fusion": None}):
            with self.subTest(local=bad), self.assertRaises(ValueError):
                readings.reading_table(*args, local=bad)
        with self.assertRaises(ValueError):
            readings.reading_table(*args, premise="fusion", local={"union": "B"})
        baseline = readings.reading_table(*args, credits=True)
        self.assertEqual(readings.reading_table(*args, local={}, credits=True), baseline)
        local = {"count(naturalwills,two)": "A", "count(personalwills,one)": "B",
                 "!count(personalwills,one)": "C"}
        natural, personal = readings.reading_table(*args, local=local, credits=True)["rows"]
        self.assertEqual(natural, baseline["rows"][0])
        cell, = personal["cells"]
        self.assertEqual(cell["verdict"], "both")
        self.assertEqual([p["origin"] for p in cell["proofs"]], ["B", "C"])
        self.assertTrue(all("passages" not in p for p in cell["proofs"]))
