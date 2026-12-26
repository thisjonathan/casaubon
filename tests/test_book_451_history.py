"""What can the four adverbs establish without the rest of the confession?"""
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, dialogue, registry


class ChalcedonCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(coverage, "compare_closures", None)))
        self.assertTrue(callable(getattr(coverage, "compare_readings", None)))
        self.docs = {"451": registry.DOCS["451"]}
        self.passages = catalog.load()
        self.excerpt, = [p for p in self.passages if p.document == "451"]

    def compare(self, passages, question):
        return coverage.compare_closures(
            self.docs, passages, question=question, include_excerpts=True,
            include_readings=True, include_inferences=True)["451"]

    def test_same_opposition_different_grounds(self):
        row = self.compare(self.passages, "!divided")
        self.assertEqual(row, self.compare([self.excerpt], "!divided"))
        self.assertEqual(row["linked_excerpts"], ["chalcedon-natures"])
        self.assertEqual(row["linked_grants"], sorted(self.excerpt.grants))
        self.assertCountEqual(row["linked_grants"], [
            "count(natures,two)", "!fusion", "!changed", "!divided", "!separated",
        ])
        self.assertEqual(row["question"], dict(claim="!divided", linked="supported",
                                               full="supported"))
        self.assertEqual(row["inferences"]["linked"], {
            f"!count(natures,{n})": dict(rule="naturesTwoExcludes" + n.title(),
                                         premises=["count(natures,two)"])
            for n in ("one", "three")
        })
        cells = {(r["phrase"], r["sense"]): (
            dialogue.status(row["linked_grants"], r["claim"]), r["linked"], r["full"])
            for r in row["readings"]}
        self.assertEqual(len(cells), 32)
        for phrase in ("one nature", "one incarnate nature"):
            self.assertEqual(cells[phrase, "fusion"], ("opposed", "opposed", "opposed"))
            self.assertEqual(cells[phrase, "number"], ("open", "opposed", "opposed"))
            self.assertEqual(cells[phrase, "union"], ("open", "open", "supported"))
            self.assertEqual(cells["!" + phrase, "fusion"], ("supported",) * 3)
            self.assertEqual(cells["!" + phrase, "number"], ("open", "supported", "supported"))
            self.assertEqual(cells["!" + phrase, "union"], ("open", "open", "opposed"))

    def test_missing_links_preserve_the_full_mapping(self):
        row = self.compare(self.passages, "union")
        self.assertEqual(row["question"], dict(claim="union", linked="open", full="supported"))
        self.assertIn("union", row["uncovered"])
        self.assertNotIn("united", row["uncovered"])
        self.assertIn("united", row["lost"])
        readings = coverage.compare_readings(self.docs, self.passages)
        self.assertEqual(len(readings), 16)
        self.assertEqual([(r["phrase"], r["sense"], r["missing"]) for r in readings
                          if r["missing"]], [
            ("one nature", "union", ["united"]),
            ("one incarnate nature", "union", ["united"]),
            ("god suffered", "divinity", ["!suffered(word,divine)"]),
        ])
        others = [p for p in self.passages if p.document != "451"]
        empty = self.compare(others, "!divided")
        self.assertEqual(empty["linked_excerpts"], [])
        self.assertEqual(empty["linked_grants"], [])
        self.assertEqual(empty["linked"], [])
        self.assertEqual(empty["lost"], row["full"])
        self.assertEqual(empty["question"], dict(claim="!divided", linked="open",
                                                 full="supported"))
        self.assertEqual({r["linked"] for r in empty["readings"]}, {"open"})

    def test_identical_pools_can_hide_a_joint_inference(self):
        # Hypothetical allocations of the same four grants to the same two IDs.
        a = replace(self.excerpt, id="trial-a", grants=("!fusion", "!divided"))
        b = replace(self.excerpt, id="trial-b", grants=("union", "!changed"))
        split = self.compare([a, b], "united")
        together = replace(a, grants=(*a.grants, "union"))
        self.assertEqual(split, self.compare([together, replace(b, grants=("!changed",))],
                                             "united"))
        self.assertNotIn("united", split["linked_grants"])
        self.assertEqual(split["inferences"]["linked"]["united"], {
            "rule": "united", "premises": ["union", "!fusion", "!divided"],
        })
        self.assertEqual(split["question"]["linked"], "supported")
        for passage, expected in ((a, "open"), (b, "open"), (together, "supported")):
            with self.subTest(grants=passage.grants):
                single = self.compare([passage], "united")
                self.assertEqual(single["question"]["linked"], expected)
                self.assertEqual([r["linked"] for r in single["readings"]
                                  if r["claim"] == "united"], [expected, expected])
