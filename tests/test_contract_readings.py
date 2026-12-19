import unittest

from casaubon import readings


class ReadingContractTests(unittest.TestCase):
    def test_union_proof_keeps_all_three_signed_premises(self):
        table = readings.reading_table("one incarnate nature", "553", reading="union")
        union = next(row for row in table["rows"] if row["sense"] == "union")
        cell, = union["cells"]
        proof, = cell["proofs"]
        self.assertEqual(proof["claim"], "united")
        # Case 06 requires both exclusions alongside the grant of union.
        self.assertCountEqual(
            [child["claim"] for child in proof["premises"]],
            ["union", "!fusion", "!divided"],
        )
