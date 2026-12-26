"""Agreement on a verdict can leave the two claims distinct."""
import inspect
import unittest

from casaubon import dialogue, readings


class HypostasisTrialTests(unittest.TestCase):
    premise = "count(hypostases,one)"

    def test_table_applies_one_premise_to_separate_documents(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        options = dict(documents=["Tert25", "362"], direct=True, credits=True, reading="person")
        for question, answer, alexandria, direct in (
            ("one hypostasis", "supported", "opposed", "open"),
            ("!one hypostasis", "opposed", "supported", "open"),
            ("three hypostases", "opposed", "supported", "supported"),
            ("!three hypostases", "supported", "opposed", "opposed"),
        ):
            with self.subTest(question=question):
                before = readings.reading_table(question, **options)
                self.assertNotIn("premise", before)
                after = readings.reading_table(question, premise=self.premise, **options)
                self.assertEqual(after["premise"], self.premise)
                essence, person = after["rows"]
                self.assertEqual(essence, before["rows"][0])
                self.assertEqual([c["verdict"] for c in essence["cells"]], [answer, answer])
                original = before["rows"][1]["cells"]
                self.assertEqual([c["verdict"] for c in original], ["open", alexandria])
                self.assertEqual([c["verdict"] for c in person["cells"]], [answer, "both"])
                for cells in (original, person["cells"]):
                    self.assertEqual([c["direct_verdict"] for c in cells], ["open", direct])
                self.assertEqual(readings.reading_table(question, **options), before)

    def test_table_validates_and_attributes_hypothetical_leaves(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        args = ("one hypostasis", "Tert25")
        for bad in ("", [self.premise], "one hypostasis", "count(word,one)",
                    "count(hypostases, one)", "!!fusion", "fusion united"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                readings.reading_table(*args, premise=bad)
        negative = readings.reading_table(*args, premise="!" + self.premise, credits=True)
        essence, person = negative["rows"]
        source, = essence["cells"][0]["proofs"]
        self.assertEqual(source["passages"][0]["id"], "tertullian-unity")
        self.assertEqual(person["cells"][0]["verdict"], "opposed")
        self.assertEqual(person["cells"][0]["proofs"], [
            {"claim": "!" + self.premise, "origin": "hypothetical local premise", "premises": []}
        ])
        duplicate = readings.reading_table(*args, premise=source["claim"], credits=True)
        self.assertEqual(duplicate["rows"][0], essence)
        three = readings.reading_table("three hypostases", "Tert25", premise=self.premise,
                                       with_passages=True)
        denial, = three["rows"][1]["cells"][0]["proofs"]
        self.assertEqual(denial["claim"], "!count(hypostases,three)")
        self.assertEqual(denial["premises"], [
            {"claim": self.premise, "origin": "hypothetical local premise", "premises": []}
        ])

    def test_signed_counts_before_and_after_one_local_premise(self):
        self.assertTrue(hasattr(readings, "reading_trial"))
        for phrase, number, verdict, opposite in (
            ("one hypostasis", "one", "supported", "opposed"),
            ("three hypostases", "three", "opposed", "supported"),
        ):
            for sign, answer, rival in (("", verdict, opposite), ("!", opposite, verdict)):
                for doc in ("Tert25", "362"):
                    with self.subTest(question=sign + phrase, doc=doc):
                        grants = dict(dialogue.DOCS[doc].claims)
                        trial = readings.reading_trial(sign + phrase, doc, self.premise)
                        self.assertEqual(trial["premise"], self.premise)
                        essence, person = trial["rows"]
                        self.assertEqual((essence["sense"], person["sense"]), ("essence", "person"))
                        self.assertEqual(essence["claim"], f"{sign}count(essences,{number})")
                        self.assertEqual(person["claim"], f"{sign}count(hypostases,{number})")
                        self.assertNotEqual(essence["claim"], person["claim"])
                        self.assertEqual(essence["baseline"], essence["amended"])
                        self.assertEqual(essence["baseline"]["verdict"], answer)
                        self.assertEqual(person["baseline"]["verdict"],
                                         "open" if doc == "Tert25" else rival)
                        self.assertEqual(person["amended"]["verdict"],
                                         answer if doc == "Tert25" else "both")
                        for row in trial["rows"]:
                            self.assertEqual(row["direct_verdict"],
                                             dialogue.status(grants, row["claim"]))
                        self.assertEqual(dialogue.DOCS[doc].claims, grants)

    def test_local_leaf_and_documentary_credit(self):
        self.assertTrue(hasattr(readings, "reading_trial"))
        args = ("one hypostasis", "Tert25")
        before = readings.reading_table(*args, with_passages=True, direct=True)
        essence, person = readings.reading_trial(*args, self.premise)["rows"]
        source, = essence["amended"]["proofs"]
        self.assertEqual(source["passages"][0]["id"], "tertullian-unity")
        leaf, = person["amended"]["proofs"]
        self.assertEqual(leaf, {"claim": self.premise, "origin": "hypothetical local premise",
                                "premises": []})
        three = readings.reading_trial("three hypostases", "Tert25", self.premise)
        denial, = three["rows"][1]["amended"]["proofs"]
        self.assertEqual(denial["claim"], "!count(hypostases,three)")
        self.assertEqual(denial["premises"], [leaf])
        duplicate = readings.reading_trial(*args, source["claim"])
        self.assertEqual(duplicate["rows"][0]["amended"]["proofs"], [source])
        self.assertEqual(readings.reading_table(*args, with_passages=True, direct=True), before)

    def test_only_one_canonical_signed_premise(self):
        self.assertTrue(hasattr(readings, "reading_trial"))
        args = ("one hypostasis", "Tert25")
        for bad in (None, [self.premise], "one hypostasis", "count(word,one)",
                    "count(hypostases, one)", "!!fusion", "fusion united"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                readings.reading_trial(*args, bad)
        trial = readings.reading_trial(*args, "!" + self.premise)
        self.assertEqual(trial["rows"][1]["amended"]["verdict"], "opposed")
