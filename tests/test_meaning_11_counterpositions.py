"""A local objection can conflict with a grant or complete an argument."""
import inspect
import unittest

from casaubon import dialogue, readings


class CounterpositionTests(unittest.TestCase):
    def setUp(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("premise", parameters)
        self.assertEqual(parameters["premise"].kind, inspect.Parameter.KEYWORD_ONLY)

    def test_fusion_conflicts_only_on_the_fusion_reading(self):
        options = dict(documents="553", direct=True, with_passages=True)
        grants = dialogue.DOCS["553"].claims.copy()
        for phrase, baseline, amended, direct in (
            ("one nature", ["supported", "opposed", "opposed"],
             ["supported", "both", "opposed"], ["open", "opposed", "open"]),
            ("!one nature", ["opposed", "supported", "supported"],
             ["opposed", "both", "supported"], ["open", "supported", "open"]),
        ):
            with self.subTest(phrase=phrase):
                before = readings.reading_table(phrase, **options)
                self.assertNotIn("premise", before)
                trial = readings.reading_table(phrase, premise="fusion", **options)
                self.assertEqual(trial["premise"], "fusion")
                for table, expected in ((before, baseline), (trial, amended)):
                    rows = table["rows"]
                    self.assertEqual([r["sense"] for r in rows], ["union", "fusion", "number"])
                    cells = [r["cells"][0] for r in rows]
                    self.assertEqual([c["verdict"] for c in cells], expected)
                    self.assertEqual([c["direct_verdict"] for c in cells], direct)
                denial, = before["rows"][1]["cells"][0]["proofs"]
                self.assertEqual(denial["claim"], "!fusion")
                self.assertEqual(denial["origin"], "553 · Anathemas 7–8")
                local = {"claim": "fusion", "origin": "hypothetical local premise", "premises": []}
                self.assertEqual(trial["rows"][1]["cells"][0]["proofs"],
                                 [denial, local] if phrase.startswith("!") else [local, denial])
                self.assertEqual(readings.reading_table(phrase, **options), before)
        self.assertEqual(dialogue.DOCS["553"].claims, grants)

    def test_passion_requires_identity_and_child_suffering_in_the_same_column(self):
        documents = ["451", "Nestorius", "431"]
        grants = {key: dialogue.DOCS[key].claims.copy() for key in documents}
        options = dict(documents=documents, direct=True, with_passages=True)
        premise = "suffered(child,human)"
        alone = dialogue.close(local={premise: "trial"})
        self.assertEqual(dialogue.status(alone, "suffered(word,human)"), "open")
        before = readings.reading_table("God suffered", **options)
        trial = readings.reading_table("God suffered", premise=premise, **options)
        flesh, divinity = trial["rows"]
        self.assertEqual((flesh["sense"], divinity["sense"]), ("flesh", "divinity"))
        original = before["rows"][0]["cells"]
        self.assertEqual([c["verdict"] for c in original], ["open", "open", "supported"])
        self.assertEqual(divinity, before["rows"][1])
        self.assertEqual([c["verdict"] for c in divinity["cells"]], ["opposed"] * 3)
        council, reply, cyril = flesh["cells"]
        self.assertEqual((council["direct_verdict"], council["verdict"]), ("open", "supported"))
        self.assertEqual([reply, cyril], original[1:])
        proof, = council["proofs"]
        self.assertEqual(proof["claim"], "suffered(word,human)")
        self.assertTrue(proof["origin"].startswith("passion · "))
        identity, local = proof["premises"]
        self.assertEqual(identity["claim"], "sameperson(child,word)")
        self.assertEqual(identity["origin"], "451 · Definition, final confession")
        self.assertEqual(identity["premises"], [])
        self.assertIn("passages", identity)
        self.assertEqual(local, {"claim": premise, "origin": "hypothetical local premise",
                                 "premises": []})
        self.assertEqual(cyril["proofs"][0]["premises"][1]["origin"], "431 · Cyril II, suffering")
        self.assertEqual(readings.reading_table("God suffered", **options), before)
        self.assertEqual({key: dialogue.DOCS[key].claims for key in documents}, grants)

    def test_premise_requires_one_canonical_signed_literal(self):
        for bad in ("one nature", "!!fusion", "suffered(child, human)", "suffered(icon,human)"):
            with self.subTest(premise=bad), self.assertRaises(ValueError):
                readings.reading_table("one nature", "553", premise=bad)
        baseline = readings.reading_table("one nature", "553", with_passages=True)
        repeated = readings.reading_table("one nature", "553", premise="!fusion", with_passages=True)
        self.assertEqual(repeated, {**baseline, "premise": "!fusion"})
