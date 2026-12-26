"""A local count can align two verdicts without changing either document."""
import inspect
import unittest

from casaubon import readings


class WillReadingTests(unittest.TestCase):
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
