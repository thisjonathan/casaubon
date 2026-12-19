import unittest
from itertools import product
from pathlib import Path

from casaubon.dialogue import close, status


class KnowledgeOrderTests(unittest.TestCase):
    def test_all_verdict_pairs(self):
        claim = "suffered(word,human)"
        denial = "!suffered(word,human)"
        grants = {
            "open": set(),
            "supported": {claim},
            "opposed": {denial},
            "both": {claim, denial},
        }
        above = {
            "open": {"open", "supported", "opposed", "both"},
            "supported": {"supported", "both"},
            "opposed": {"opposed", "both"},
            "both": {"both"},
        }
        for old, target in product(grants, repeat=2):
            with self.subTest(old=old, target=target):
                initial = close(local=dict.fromkeys(grants[old], "A"))
                self.assertEqual(status(initial, claim), old)
                # Adding the target's evidence reaches it exactly iff old ≤ target.
                merged = close(local=dict.fromkeys(grants[old] | grants[target], "A"))
                self.assertEqual(status(merged, claim) == target, target in above[old])

    def test_checked_entry_point_imports_knowledge_order(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        self.assertTrue((agda / "KnowledgeOrder.agda").is_file())
        imports = (agda / "All.agda").read_text(encoding="utf-8").splitlines()
        self.assertIn("import KnowledgeOrder", imports)
