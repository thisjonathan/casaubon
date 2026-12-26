"""Which answers distinguish the Definition from the other fragments?"""
import inspect
import unittest

from casaubon import catalog, compare, dialogue
from casaubon.language import GroundAtoms


class ChalcedonVoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        self.assertIn("include_verdicts", inspect.signature(compare.distinguish_documents).parameters)
        self.search = compare.distinguish_documents
        self.keys = list(dialogue.DOCS)
        self.assertEqual(len(self.keys), 22)
        passage, = catalog.search(catalog.load(), document="451", passage_id="chalcedon-natures")
        self.grants = passage.grants

    def test_four_adverbs_and_the_separate_exclusion(self):
        questions = ["count(natures,two)", "fusion", "changed", "divided", "separated"]
        count, fusion, changed, divided, separated = questions
        report = self.search("451", self.keys, self.grants, include_verdicts=True,
                             max_size=2, max_checks=16)
        self.assertEqual(report["questions"], questions)
        self.assertEqual(report["ties"], ["553"])
        self.assertEqual(report["minimum"], 2)
        self.assertEqual(report["minimum_sets"], [
            [count, fusion], [count, changed], [count, divided], [count, separated],
            [changed, divided], [changed, separated],
        ])
        self.assertFalse(report["truncated"])
        self.assertEqual(report["checked"], 16)
        for key in ("451", "553"):
            self.assertEqual(report["verdicts"][key], ["supported"] + ["opposed"] * 4)

        exclusion = "suffered(word,divine)"
        extended = self.search("451", self.keys, [*self.grants, exclusion],
                               include_verdicts=True, max_size=2, max_checks=22)
        self.assertFalse(extended["truncated"])
        self.assertEqual(extended["ties"], [])
        self.assertEqual(extended["minimum"], 2)
        self.assertEqual(extended["minimum_sets"], [[q, exclusion] for q in questions])
        self.assertEqual(extended["verdicts"]["451"][-1], "opposed")
        self.assertEqual(extended["verdicts"]["553"][-1], "open")

    def test_assumption_alone_breaks_the_tie(self):
        assumed = "assumed(word,human)"
        self.assertNotIn(assumed, self.grants)
        report = self.search("451", self.keys, [*self.grants, assumed],
                             include_verdicts=True, max_size=1, max_checks=7)
        self.assertEqual(report["ties"], [])
        self.assertEqual(report["minimum"], 1)
        self.assertEqual(report["minimum_sets"], [[assumed]])
        self.assertEqual(report["checked"], 7)
        self.assertFalse(report["truncated"])
        for key in self.keys:
            self.assertEqual(report["verdicts"][key][-1], "supported" if key == "451" else "open")

    def test_zero_checks_preserve_individual_answers_without_a_minimum(self):
        try:
            report = self.search("451", self.keys, self.grants, max_checks=0,
                                 include_verdicts=True)
        except ValueError as error:
            self.fail(f"A zero subset budget should still return the verdicts: {error}")
        self.assertEqual(report["ties"], ["553"])
        self.assertEqual((report["max_checks"], report["checked"]), (0, 0))
        self.assertTrue(report["truncated"])
        self.assertIsNone(report["minimum"])
        self.assertEqual(report["minimum_sets"], [])
        rows = compare.matrix(self.keys, report["questions"])["rows"]
        self.assertEqual(report["verdicts"], {
            key: [row["statuses"][i] for row in rows] for i, key in enumerate(self.keys)
        })
        for invalid in (-1, False, 0.0):
            with self.subTest(max_checks=invalid), self.assertRaises(ValueError):
                self.search("451", self.keys, self.grants, max_checks=invalid)

    def test_full_vocabulary_by_projection(self):
        questions = []
        for head in dialogue.PREDS:
            atoms = GroundAtoms(head, limit=436)
            self.assertFalse(atoms.truncated)
            questions.extend(map(str, atoms))
        self.assertEqual(len(questions), 436)
        assumed = "assumed(word,human)"
        birth = "born(word,mary,human)"
        pairs = [{first, second} for first in (birth, "theotokos(mary)")
                 for second in ("count(natures,one)", "count(natures,three)",
                                "suffered(word,human)", "united")]
        for view, checks in (("closure", 65), ("direct", 46), ("additional", 301)):
            with self.subTest(view=view):
                report = self.search("451", self.keys, questions, projection=view,
                                     include_verdicts=True, max_size=2, max_checks=checks)
                self.assertEqual(report["questions"], questions)
                self.assertEqual(report["ties"], [])
                self.assertFalse(report["truncated"])
                self.assertEqual(report["checked"], checks)
                answers = report["verdicts"]
                self.assertEqual(list(answers), ["451", *(k for k in self.keys if k != "451")])
                if view == "additional":
                    self.assertEqual(report["minimum"], 2)
                    self.assertCountEqual(list(map(set, report["minimum_sets"])), pairs)
                    self.assertEqual(answers["451"][questions.index(birth)], "supported")
                    self.assertEqual(answers["553"][questions.index(birth)], "open")
                else:
                    self.assertEqual(report["minimum"], 1)
                    self.assertEqual(report["minimum_sets"], [[assumed]])
                    index = questions.index(assumed)
                    for key in self.keys:
                        self.assertEqual(answers[key][index], "supported" if key == "451" else "open")

    def test_orientation_selection_and_compatibility(self):
        keys = ["553", "451", "553", "Vincent14"]
        signed = ["!divided", "divided", "!count(natures, two)", "count(natures,two)"]
        report = self.search("451", keys, signed, include_verdicts=True)
        self.assertEqual(report, self.search("451", ["553", "Vincent14"],
                                             ["divided", "count(natures,two)"],
                                             include_verdicts=True))
        self.assertEqual(report.pop("verdicts"), {
            "451": ["opposed", "supported"], "553": ["opposed", "supported"],
            "Vincent14": ["open", "open"],
        })
        self.assertEqual(report, self.search("451", keys, signed))
        self.assertEqual(report["distance"], 2)
        self.assertEqual(report["minimum_sets"], [["divided"], ["count(natures,two)"]])
        with self.assertRaises(ValueError):
            self.search("451", keys, ["mind(icon)"], include_verdicts=True)

    def test_truncation_preserves_answers_and_withholds_partial_family(self):
        # The first pair succeeds on check seven. Check sixteen completes the family.
        complete = self.search("451", self.keys, self.grants, include_verdicts=True)
        for size, checks, checked in ((1, 16, 6), (2, 7, 7), (2, 15, 15)):
            with self.subTest(size=size, checks=checks):
                short = self.search("451", self.keys, self.grants, include_verdicts=True,
                                    max_size=size, max_checks=checks)
                self.assertEqual((short["max_size"], short["max_checks"], short["checked"]),
                                 (size, checks, checked))
                self.assertTrue(short["truncated"])
                self.assertIsNone(short["minimum"])
                self.assertEqual(short["minimum_sets"], [])
                self.assertEqual(short["ties"], ["553"])
                self.assertEqual(short["verdicts"], complete["verdicts"])
