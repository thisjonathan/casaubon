"""What can the Spirit excerpt recover from the mapping of 381?"""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, dialogue, registry
from casaubon.language import parse_phrase


class ConstantinopleCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        parameters = inspect.signature(coverage.compare_closures).parameters
        self.assertIn("include_readings", parameters)
        self.assertIn("hypothetical", parameters)
        self.docs = {"381": registry.DOCS["381"]}
        self.passages = catalog.load()

    def test_spirit_excerpt_leaves_five_son_grants_uncovered(self):
        baseline = coverage.audit(self.docs, self.passages)
        self.assertEqual([p.id for p in self.passages if p.document == "381"],
                         ["constantinople-spirit"])
        row = coverage.compare_closures(self.docs, self.passages, include_readings=True)["381"]
        spirit = ["coworship(spirit)", "proceeds(spirit,father)"]
        son = ["!created(word)", "beforeages(word)", "begotten(word,father)",
               "god(word)", "sameessence(word,father)"]
        self.assertEqual(row["full"], sorted(spirit + son))
        self.assertEqual(row["linked_grants"], spirit)
        self.assertEqual(row["linked"], spirit)
        self.assertEqual(row["uncovered"], son)
        self.assertEqual(row["lost"], son)
        expected = {}
        for grant in son:
            expected[grant] = dict(full="supported", linked="open")
            expected[dialogue.flip(grant)] = dict(full="opposed", linked="open")
        self.assertEqual(len(row["changed"]), 10)
        self.assertEqual(row["changed"], expected)
        readings = [
            dict(phrase=text, sense=sense, claim=str(claim), full="open", linked="open")
            for phrase in dialogue.PHRASES for text in (phrase, "!" + phrase)
            for sense, claim in parse_phrase(text).readings.items()
        ]
        self.assertEqual(len(readings), 32)
        self.assertEqual(row["readings"], readings)
        self.assertNotIn("changed", baseline["documents"][0])
        self.assertEqual(coverage.audit(self.docs, self.passages), baseline)

    def test_hypothetical_birth_and_restored_divinity(self):
        birth, title = "born(word,mary,human)", "theotokos(mary)"
        baseline = coverage.compare_closures(self.docs, self.passages)["381"]
        trial = coverage.compare_closures(self.docs, self.passages, hypothetical=(birth,))["381"]
        for side in ("full", "linked"):
            self.assertEqual(dialogue.status(baseline[side], title), "open")
            self.assertIn(birth, trial[side])
        self.assertEqual(trial["changed"][title], dict(full="supported", linked="open"))
        self.assertEqual(trial["changed"]["!" + title], dict(full="opposed", linked="open"))

        # Restore only the missing link on the excerpt side, keeping the birth common.
        excerpt = next(p for p in self.passages if p.id == "constantinople-spirit")
        synthetic = replace(excerpt, id="trial-son", grants=("god(word)",))
        repaired = coverage.compare_closures(
            self.docs, (excerpt, synthetic), hypothetical=(birth,)
        )["381"]
        self.assertEqual(repaired["full"], trial["full"])
        self.assertEqual(repaired["linked_grants"], sorted(trial["linked_grants"] + ["god(word)"]))
        self.assertIn(title, repaired["linked"])
        self.assertNotIn(title, repaired["changed"])
        self.assertNotIn("!" + title, repaired["changed"])

    def test_two_excerpts_together_recover_the_flesh_reading(self):
        identity, passion = "sameperson(child,word)", "suffered(child,human)"
        conclusion = "suffered(word,human)"
        doc = registry.Document("Trial", "", {identity: "§1", passion: "§2"}, "trial")
        links = [replace(self.passages[0], document="Trial", id=key, grants=(grant,))
                 for key, grant in (("identity", identity), ("passion", passion))]
        for excerpts in (links[:1], links[1:], links):
            with self.subTest(links=[p.id for p in excerpts]):
                row = coverage.compare_closures(
                    {"Trial": doc}, excerpts, include_readings=True
                )["Trial"]
                changes = [(r["phrase"], r["sense"], r["full"], r["linked"])
                           for r in row["readings"] if r["full"] != r["linked"]]
                if len(excerpts) == 1:
                    self.assertNotIn(conclusion, row["linked"])
                    self.assertEqual(changes, [
                        ("god suffered", "flesh", "supported", "open"),
                        ("!god suffered", "flesh", "opposed", "open"),
                    ])
                else:
                    self.assertNotIn(conclusion, row["linked_grants"])
                    self.assertIn(conclusion, row["linked"])
                    self.assertEqual(row["changed"], {})
                    self.assertEqual(changes, [])
