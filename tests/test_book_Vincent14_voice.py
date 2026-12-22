"""Which questions identify Vincent's account of union?"""
import inspect
import unittest

from casaubon import compare, dialogue
from casaubon.language import GroundAtoms


class VincentVoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        self.search = compare.distinguish_documents
        self.assertIn("first_only", inspect.signature(self.search).parameters)
        self.rivals = [key for key in dialogue.DOCS if key != "Vincent14"]
        self.assertEqual(len(self.rivals), 21)
        self.atoms = [str(q) for head in dialogue.PREDS for q in GroundAtoms(head, limit=436)]
        self.assertEqual(len(set(self.atoms)), 436)

    def test_fusion_and_division_need_each_other(self):
        shared = ["451", "553", "2014"]
        for view, checks in (("closure", 66), ("direct", 47)):
            with self.subTest(projection=view):
                def ask(questions, **options):
                    return self.search("Vincent14", self.rivals, questions, projection=view,
                                       first_only=True, **options)

                self.assertEqual(ask(["!fusion"])["ties"], shared)
                self.assertEqual(ask(["divided"])["ties"],
                                 [key for key in self.rivals if key not in shared])
                # Put the proposed pair first, retaining every possible singleton.
                questions = ["!fusion", "divided", *self.atoms]
                result = ask(questions, max_checks=checks + 10, include_verdicts=True)
                self.assertEqual(result["ties"], [])
                self.assertEqual(result["verdicts"]["Vincent14"][:2], ["opposed", "open"])
                self.assertEqual(result["verdicts"]["451"][:2], ["opposed", "opposed"])
                self.assertEqual(result["minimum_sets"], [["fusion", "divided"]])
                self.assertEqual(result["minimum"], 2)
                self.assertEqual(result["checked"], checks)
                self.assertFalse(result["truncated"])

    def test_additional_excludes_rederived_grants(self):
        ties = ["325", "Arius", "381", "Nestorius", "Cyril12", "Gregory101",
                "John1526", "Quicumque"]
        witness = ["count(essences,three)", "count(principles,three)",
                   "count(subjects,three)", "honourreaches(icon,word)", "suffered(word,human)"]
        questions = witness + self.atoms

        def ask(budget, first=True):
            return self.search("Vincent14", self.rivals, questions, projection="additional",
                               max_size=5, max_checks=budget, first_only=first)

        # All subsets of 24 informative atoms through size four, then one quintet.
        result = ask(12952)
        self.assertEqual(result["ties"], ties)
        self.assertEqual(result["minimum_sets"], [witness])
        self.assertEqual(result["minimum"], 5)
        self.assertEqual(result["checked"], 12952)
        self.assertFalse(result["truncated"])
        rows = compare.matrix(self.rivals, witness, projection="additional")["rows"]
        self.assertEqual([key for i, key in enumerate(self.rivals)
                          if all(row["statuses"][i] == "open" for row in rows)], ties)

        for budget, first in ((0, True), (12951, True), (12952, False)):
            with self.subTest(budget=budget, first=first):
                short = ask(budget, first)
                self.assertEqual(short["ties"], ties)
                self.assertEqual((short["max_checks"], short["checked"]), (budget, budget))
                self.assertTrue(short["truncated"])
                self.assertIsNone(short["minimum"])
                self.assertEqual(short["minimum_sets"], [])
