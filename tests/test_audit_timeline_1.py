"""Distinguish direct agreement from access to the pooled proof's origin."""
import json
import unittest

from casaubon import timeline


class OriginProviderTests(unittest.TestCase):
    title = "theotokos(mary)"
    trial = ["B + god(word)", "A + born(child,mary,human)", "B + sameperson(child,word)"]

    def grants(self, lines, pool="A&B"):
        _, record = timeline.trace(lines, pool, self.title)
        row = timeline.compare(record)[-1]
        self.assertEqual(row["verdicts"], {"A": "OPEN", "B": "OPEN", pool: "SUPPORTED"})
        detail = row["distributed"][self.title]
        self.assertEqual(detail["proof"], record["turns"][-1]["after"]["proofs"][self.title])
        for grant in detail["grants"]:
            self.assertIn("origin_providers", grant)
        return {g["claim"]: g for g in detail["grants"]}

    def test_shared_and_private_document(self):
        for move, expected in [("use Nestorius", ["A", "B"]), ("A uses Nestorius", ["A"])]:
            with self.subTest(move=move):
                grants = self.grants(self.trial + [move])
                god = grants["god(word)"]
                self.assertEqual(god["origin"], "Nestorius · Reply on impassibility and the Marian title")
                self.assertEqual(god["providers"], ["A", "B"])
                self.assertEqual(god["origin_providers"], expected)
                self.assertIs(god["new"], False)
                self.assertEqual(grants["born(child,mary,human)"]["origin_providers"], ["A"])
                self.assertEqual(grants["sameperson(child,word)"]["origin_providers"], ["B"])

    def test_sorted_json_preserves_declared_pool_order(self):
        lines = ["A + born(child,mary,human)", "B + sameperson(child,word)", "use Nestorius"]
        _, record = timeline.trace(lines, "B&A", self.title)
        live = timeline.compare(record)
        restored = timeline.compare(json.loads(json.dumps(record, sort_keys=True)))
        self.assertEqual(live, restored)
        row = restored[-1]
        self.assertEqual(row["verdicts"], {"B": "OPEN", "A": "OPEN", "B&A": "SUPPORTED"})
        grants = row["distributed"][self.title]["grants"]
        god = next(g for g in grants if g["claim"] == "god(word)")
        self.assertEqual(god["origin"], "Nestorius · Reply on impassibility and the Marian title")
        self.assertEqual(god["providers"], ["B", "A"])
        self.assertEqual(god["origin_providers"], ["B", "A"])

    def test_duplicate_local_commitments_follow_pool_order(self):
        for pool, origin in [("A&B", "A, turn 4"), ("B&A", "B, turn 1")]:
            with self.subTest(pool=pool):
                god = self.grants(self.trial + ["A + god(word)"], pool)["god(word)"]
                self.assertEqual(god["origin"], origin)
                self.assertEqual(god["providers"], pool.split("&"))
                self.assertEqual(god["origin_providers"], [pool.split("&")[0]])
                self.assertIs(god["new"], False)

    def test_member_can_hold_the_pooled_origin_behind_another_document(self):
        lines = self.trial + ["A uses Nestorius", "B uses 325 Nestorius"]
        god = self.grants(lines)["god(word)"]
        self.assertTrue(god["origin"].startswith("Nestorius · "))
        self.assertEqual(god["origin_providers"], ["A", "B"])
