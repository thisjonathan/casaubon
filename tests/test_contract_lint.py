"""Binding histories count displayed proofs once per speaker."""
import unittest

from casaubon.lint import lint


class LintContractTests(unittest.TestCase):
    def test_repeated_pool_members_get_one_use_or_mask_per_query(self):
        turns = ["A + fusion", "B + fusion", "A&B&A&B ? fusion"]
        rows = lint(turns, "trial", bindings=True)

        # One proof uses A's premise and masks B's identical premise.
        history = [
            (row["speaker"], row["queries"], [item["line"] for item in row["masked"]])
            for row in rows if row["code"] == "BINDING"
        ]
        self.assertEqual(history, [("A", [3], []), ("B", [], [3])])
