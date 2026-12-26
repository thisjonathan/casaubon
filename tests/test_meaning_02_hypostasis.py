"""Agreement on a verdict can leave the two claims distinct."""
import unittest

from casaubon import dialogue, readings


class HypostasisTrialTests(unittest.TestCase):
    premise = "count(hypostases,one)"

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
