"""A hypothetical premise affects closure for this call only.

>>> from casaubon.readings import reading_table
>>> trial = reading_table("one nature", "Vincent14", premise="!divided",
...                       direct=True, with_passages=True)
>>> union = trial["rows"][0]["cells"][0]
>>> union["direct_verdict"], union["verdict"]
('open', 'supported')

The denial of division completes the argument without becoming a grant
of Vincent's excerpt. Open refers to the selected fragment and rules.
"""
import inspect
import unittest

from casaubon import readings


class ChalcedonPremiseTests(unittest.TestCase):
    def test_fusion_conflict_preserves_the_councils_denial(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        options = dict(documents="451", direct=True, with_passages=True)
        baseline = readings.reading_table("one nature", **options)
        self.assertNotIn("premise", baseline)
        self.assertEqual([r["cells"][0]["verdict"] for r in baseline["rows"]],
                         ["supported", "opposed", "opposed"])
        denial, = baseline["rows"][1]["cells"][0]["proofs"]
        self.assertEqual(denial["claim"], "!fusion")
        self.assertEqual(denial["origin"], "451 · Definition, final confession")
        self.assertEqual([p["id"] for p in denial["passages"]], ["chalcedon-natures"])
        affirmation = {"claim": "fusion", "origin": "hypothetical local premise", "premises": []}

        for sign, closure, direct, proofs in (
            ("", ["supported", "both", "opposed"], ["open", "opposed", "open"],
             [affirmation, denial]),
            ("!", ["opposed", "both", "supported"], ["open", "supported", "open"],
             [denial, affirmation]),
        ):
            with self.subTest(sign=sign):
                trial = readings.reading_table(sign + "one nature", premise="fusion", **options)
                self.assertEqual(trial["premise"], "fusion")
                self.assertEqual([r["claim"] for r in trial["rows"]],
                                 [sign + q for q in ("united", "fusion", "count(natures,one)")])
                cells = [r["cells"][0] for r in trial["rows"]]
                self.assertEqual([c["verdict"] for c in cells], closure)
                self.assertEqual([c["direct_verdict"] for c in cells], direct)
                self.assertEqual(cells[1]["proofs"], proofs)
        self.assertEqual(readings.reading_table("one nature", **options), baseline)

    def test_denial_of_division_is_local_only_for_vincent(self):
        self.assertIn("premise", inspect.signature(readings.reading_table).parameters)
        options = dict(documents=["451", "Vincent14"], direct=True, with_passages=True)
        baseline = readings.reading_table("one nature", **options)
        council, vincent = baseline["rows"][0]["cells"]
        self.assertEqual(vincent["verdict"], "open")
        trial = readings.reading_table("one nature", premise="!divided", **options)
        union, fusion, number = trial["rows"]
        self.assertEqual([fusion, number], baseline["rows"][1:])
        # The same premise already has a documentary source in the first column.
        self.assertEqual(union["cells"][0], council)
        divided = council["proofs"][0]["premises"][2]
        self.assertEqual(divided["claim"], "!divided")
        self.assertEqual(divided["origin"], "451 · Definition, final confession")
        self.assertEqual(divided["passages"][0]["id"], "chalcedon-natures")

        cell = union["cells"][1]
        self.assertEqual((cell["direct_verdict"], cell["verdict"]), ("open", "supported"))
        proof, = cell["proofs"]
        self.assertEqual(proof["claim"], "united")
        self.assertTrue(proof["origin"].startswith("united · "))
        joined, unconfused, local = proof["premises"]
        self.assertEqual([joined["claim"], unconfused["claim"]], ["union", "!fusion"])
        for leaf in (joined, unconfused):
            self.assertEqual(leaf["origin"], "Vincent14 · XIV, analogy of soul and flesh")
            self.assertEqual([p["id"] for p in leaf["passages"]], ["vincent-union"])
        self.assertEqual(local, {"claim": "!divided", "origin": "hypothetical local premise",
                                 "premises": []})
        self.assertEqual(readings.reading_table("one nature", **options), baseline)
