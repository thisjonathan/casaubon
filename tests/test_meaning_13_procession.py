"""A hypothetical count beside John 15:26 remains distinct from a council grant."""
import inspect
import unittest

from casaubon import readings


class ProcessionReadingTests(unittest.TestCase):
    def test_hypothetical_natural_count_in_john(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("hypotheses", parameters)
        self.assertEqual(parameters["hypotheses"].kind, inspect.Parameter.KEYWORD_ONLY)
        two = "count(naturalwills,two)"
        options = dict(documents=["John1526", "681"], direct=True, with_passages=True)
        for phrase, expected in (("one will", "opposed"), ("!one will", "supported")):
            with self.subTest(phrase=phrase):
                baseline = readings.reading_table(phrase, **options)
                self.assertNotIn("hypotheses", baseline)
                self.assertEqual(readings.reading_table(phrase, hypotheses=[], **options), baseline)
                for row in baseline["rows"]:
                    self.assertEqual(row["cells"][0], {
                        "document": "John1526", "direct_verdict": "open",
                        "verdict": "open", "proofs": [],
                    })

                trial = readings.reading_table(phrase, hypotheses=[two], **options)
                natural, personal = trial["rows"]
                self.assertEqual((natural["sense"], personal["sense"]), ("natural", "personal"))
                self.assertEqual(personal, baseline["rows"][1])
                john, council = natural["cells"]
                self.assertEqual((john["direct_verdict"], john["verdict"]), ("open", expected))
                denial, = john["proofs"]
                self.assertEqual(denial["claim"], "!count(naturalwills,one)")
                self.assertEqual(denial["premises"], [
                    {"claim": two, "origin": "hypothetical local premise", "premises": []}
                ])
                self.assertEqual(council, baseline["rows"][0]["cells"][1])
                grant, = council["proofs"][0]["premises"]
                self.assertEqual(grant["claim"], two)
                self.assertTrue(grant["origin"].startswith("681 · "))
                self.assertEqual(readings.reading_table(phrase, **options), baseline)

    def test_two_wills_is_direct_only_in_the_council_column(self):
        self.assertIn("hypotheses", inspect.signature(readings.reading_table).parameters)
        trial = readings.reading_table("two wills", ["John1526", "681"], direct=True,
                                       hypotheses=["count(naturalwills,two)"])
        natural, personal = trial["rows"]
        self.assertEqual([(c["direct_verdict"], c["verdict"]) for c in natural["cells"]],
                         [("open", "supported"), ("supported", "supported")])
        self.assertEqual([c["verdict"] for c in personal["cells"]], ["open", "open"])

    def test_reject_invalid_hypotheses_even_after_a_valid_count(self):
        self.assertIn("hypotheses", inspect.signature(readings.reading_table).parameters)
        for bad in ("one will", "count(naturalwills, two)", "count(word,two)", "!!fusion"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                readings.reading_table("one will", "John1526",
                                       hypotheses=["count(naturalwills,two)", bad])
