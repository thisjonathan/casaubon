from contextlib import redirect_stdout
import inspect
import io
import json
import unittest

from casaubon import readings


class ReadingCreditTests(unittest.TestCase):
    def cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            readings.main(args)
        return output.getvalue()

    def test_linked_passage_credits_are_opt_in(self):
        self.assertIn("credits", inspect.signature(readings.reading_table).parameters)
        args = ("one hypostasis", "Tert25")
        table = readings.reading_table(*args, credits=True)
        essence, person = (row["cells"][0] for row in table["rows"])
        self.assertEqual(person, {"document": "Tert25", "verdict": "open", "proofs": []})
        leaf, = essence["proofs"]
        self.assertEqual(leaf["claim"], "count(essences,one)")
        passage, = leaf["passages"]
        self.assertEqual(passage["id"], "tertullian-unity")
        self.assertEqual(passage["work"], "Tertullian, Adversus Praxean")
        self.assertEqual(passage["edition"], "The Latin Library")
        report = self.cli(*args, "--credits")
        for field in ("work", "edition"):
            self.assertIn(passage[field], report)
            self.assertNotIn(passage[field], self.cli(*args, "--with-passages"))
        self.assertEqual(json.loads(self.cli(*args, "--with-passages", "--credits", "--json")),
                         table)
        del passage["work"], passage["edition"]
        self.assertEqual(readings.reading_table(*args, with_passages=True), table)
        del leaf["passages"]
        self.assertEqual(readings.reading_table(*args), table)
        self.assertNotIn("tertullian-unity", self.cli(*args))

    def test_unlinked_grant_has_no_credits(self):
        self.assertIn("credits", inspect.signature(readings.reading_table).parameters)
        args = ("one will", "681")
        table = readings.reading_table(*args, credits=True)
        self.assertEqual(table, readings.reading_table(*args, with_passages=True))
        natural, personal = (row["cells"][0] for row in table["rows"])
        self.assertEqual(natural["proofs"][0]["premises"][0]["passages"], [])
        self.assertEqual(personal, {"document": "681", "verdict": "open", "proofs": []})
        self.assertEqual(self.cli(*args, "--credits"), self.cli(*args, "--with-passages"))
