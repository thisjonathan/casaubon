"""Which conclusions of Cyril's wider mapping survive excerpt selection?"""
import inspect
import json
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry
from tests.test_sources import invoke


class EphesusCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        self.assertIn("include_reading_gaps", inspect.signature(coverage.compare_closures).parameters)
        self.passages = catalog.load()

    def test_closures_command_preserves_inventory(self):
        command = ("-B", "-m", "casaubon.coverage")
        self.assertIn("--closures", invoke(*command, "--help"))
        report = json.loads(invoke(*command, "--closures", "--json"))
        self.assertIn("closures", report)
        rows = report.pop("closures")
        self.assertEqual(report, json.loads(invoke(*command, "--json")))
        self.assertEqual(list(rows), list(registry.DOCS))
        self.assertEqual(rows, coverage.compare_closures(
            registry.DOCS, self.passages[::-1], include_reading_gaps=True))
        text = invoke(*command, "--closures")
        self.assertTrue(text.startswith(invoke(*command)))
        self.assertIn("[431] linked grants 1 · linked signs 1 · full signs 14 · lost 13", text)
        self.assertIn("  Lost · theotokos(mary)\n", text)
        self.assertIn("god suffered (flesh) · suffered(word,human) · OPEN → SUPPORTED", text)

    def test_cyril_denies_divine_origin_but_title_requires_more(self):
        row = coverage.compare_closures(
            {"431": registry.DOCS["431"]}, self.passages, include_reading_gaps=True)["431"]
        denial = "!originates(mary,divine)"
        self.assertEqual(row["linked_grants"], [denial])
        self.assertEqual(row["linked"], [denial])
        self.assertEqual(len(row["full"]), 14)
        self.assertIn(denial, row["full"])
        self.assertEqual(len(row["lost"]), 13)
        self.assertEqual(row["lost"], sorted(set(row["full"]) - {denial}))
        self.assertIn("theotokos(mary)", row["lost"])
        self.assertEqual(row["changed_readings"], [
            dict(phrase=phrase, sense=sense, claim=claim, linked="open", full=verdict)
            for phrase, sense, claim, verdict in (
                ("god suffered", "flesh", "suffered(word,human)", "supported"),
                ("god suffered", "divinity", "suffered(word,divine)", "opposed"),
                ("!god suffered", "flesh", "!suffered(word,human)", "opposed"),
                ("!god suffered", "divinity", "!suffered(word,divine)", "supported"),
            )
        ])

    def test_birth_requires_two_links_under_one_key(self):
        docs = dict(left=registry.DOCS["431"], right=registry.DOCS["431"])
        identity, child = "sameperson(child,word)", "born(child,mary,human)"
        birth = "born(word,mary,human)"
        first, second = (replace(self.passages[0], id=name, document="left", grants=(grant,))
                         for name, grant in (("trial-identity", identity), ("trial-child", child)))
        for excerpt in (first, second):
            alone = coverage.compare_closures(docs, [excerpt])
            self.assertNotIn(birth, alone["left"]["linked"])
        together = coverage.compare_closures(docs, [first, second])
        self.assertIn(birth, together["left"]["linked"])
        self.assertEqual(together["right"]["linked"], [])
        duplicate = replace(first, id="trial-repeat")
        self.assertEqual(coverage.compare_closures(docs, [second, duplicate, first]), together)
        separate = coverage.compare_closures(docs, [first, replace(second, document="right")])
        self.assertEqual(separate["left"]["linked"], [identity])
        self.assertEqual(separate["right"]["linked"], [child])
