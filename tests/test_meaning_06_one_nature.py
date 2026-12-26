"""A reading selects a claim. Committing to it can change a typed answer."""
import unittest

from casaubon import readings


class NatureCommitmentTests(unittest.TestCase):
    def test_signed_commitments_keep_controls_and_isolate_rows(self):
        self.assertTrue(hasattr(readings, "commitment_table"))
        controls = ["count(natures,two)", "!count(natures,two)", "fusion", "united"]
        baseline = ["supported", "opposed", "opposed", "supported"]
        table = readings.reading_table("one nature", "553", direct=True)
        self.assertEqual([row["cells"][0]["verdict"] for row in table["rows"]],
                         ["supported", "opposed", "opposed"])
        for sign, expected in (
            ("", [baseline, ["supported", "opposed", "both", "supported"],
                  ["both", "both", "opposed", "supported"]]),
            ("!", [["supported", "opposed", "opposed", "both"], baseline, baseline]),
        ):
            with self.subTest(sign=sign):
                phrase = sign + "one nature"
                report = readings.commitment_table(phrase, "553", iter(controls))
                self.assertEqual((report["phrase"], report["key"], report["document"]),
                                 (phrase, "nature", "553"))
                rows = report["rows"]
                self.assertEqual([row["sense"] for row in rows], ["union", "fusion", "number"])
                self.assertEqual([row["commitment"] for row in rows],
                                 [sign + p for p in ("united", "fusion", "count(natures,one)")])
                for row, after in zip(rows, expected):
                    self.assertEqual(row["controls"], [
                        {"question": q, "before": b, "after": a}
                        for q, b, a in zip(controls, baseline, after)
                    ])
                delta = readings.reading_delta([phrase, *controls], "553",
                                               {"nature": "fusion"}, {"nature": "number"})
                self.assertEqual([change["question"] for change in delta], [phrase])
                self.assertEqual(readings.reading_table("one nature", "553", direct=True), table)

    def test_requires_typed_controls(self):
        self.assertTrue(hasattr(readings, "commitment_table"))
        for controls in ([], ["one nature"], ["count(word,two)"], ["!!fusion"]):
            with self.subTest(controls=controls), self.assertRaises(ValueError):
                readings.commitment_table("one nature", "553", controls)
