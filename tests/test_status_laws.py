import unittest
from pathlib import Path

from casaubon.dialogue import close, flip, status


class StatusLawsTests(unittest.TestCase):
    def test_opposite_in_each_evidence_state(self):
        claim = "suffered(word,human)"
        denial = "!suffered(word,human)"
        self.assertEqual(flip(claim), denial)
        self.assertEqual(flip(denial), claim)
        for grants, expected in (
            ((), ("open", "open")),
            ((claim,), ("supported", "opposed")),
            ((denial,), ("opposed", "supported")),
            ((claim, denial), ("both", "both")),
        ):
            with self.subTest(grants=grants):
                known = close(local=dict.fromkeys(grants, "A"))
                self.assertEqual((status(known, claim), status(known, denial)), expected)

    def test_checked_entry_point_imports_status_laws(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        imports = (agda / "All.agda").read_text(encoding="utf-8").splitlines()
        self.assertIn("import StatusLaws", imports)
        self.assertTrue((agda / "StatusLaws.agda").is_file())
