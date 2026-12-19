"""Transcription priorities follow selected proofs in actual judgment contexts."""
import json
import unittest

from casaubon import catalog, coverage, dialogue, registry
from tests.test_sources import invoke


class GrantGapTests(unittest.TestCase):
    def test_ranked_replay_and_parallel_links(self):
        self.assertTrue(hasattr(coverage, "worklist"))
        args = ("-B", "-m", "casaubon.coverage", "--worklist")
        report = json.loads(invoke(*args, "--json"))
        inventory = coverage.audit(registry.DOCS, catalog.load())
        self.assertEqual({k: report[k] for k in inventory}, inventory)
        gaps = report["worklist"]
        expected = [(doc["key"], g["grant"]) for doc in inventory["documents"]
                    for g in doc["grants"] if not g["count"]]
        keys = [(r["document"], r["grant"]) for r in gaps]
        self.assertCountEqual(keys, expected)
        scores = {}
        for key, row in zip(keys, gaps):
            uses = {u["sample"] for route in row["routes"] for u in route["uses"]}
            scores[key] = (row["judgments"], row["proof_routes"])
            self.assertEqual(scores[key], (len(uses), len(row["routes"])))
        self.assertEqual(keys, sorted(expected, key=scores.get, reverse=True))
        self.assertNotIn(("325", "!created(word)"), keys)
        self.assertEqual(scores["2014", "count(naturalwills,two)"], (0, 0))
        self.assertEqual(scores["681", "count(naturalwills,two)"], (6, 2))
        row = gaps[keys.index(("681", "count(naturalwills,two)"))]
        self.assertEqual(row["locator"], "Exposition, natural volitions and action")
        exclusion, direct = row["routes"]
        self.assertEqual(exclusion["rules"], ["naturalwillsTwoExcludesOne"])
        self.assertEqual(exclusion["root"], "!count(naturalwills,one)")
        self.assertEqual(exclusion["uses"][0]["source"], "07-wills/dialogue.txt line 5, A")
        self.assertEqual(direct["rules"], [])
        self.assertIn("both", [u["verdict"] for u in direct["uses"]])
        text = invoke(*args)
        for part in ("Proof-selection bias", "naturalwillsTwoExcludesOne",
                     "nicaea-son (grc)", "nicaea-latin (la)", "No selected proof"):
            self.assertIn(part, text)
        self.assertIn("Proof-selection bias", report["policy"])

    def test_local_only_and_two_judgments_on_one_line(self):
        self.assertTrue(hasattr(coverage, "worklist"))
        session = dialogue.run(["A + mind(word)", "A ? mind(word)", "use 681",
                                "A - mind(word)"], quiet=True)
        rows = coverage.worklist(catalog.load(), session.samples)["worklist"]
        mind = {r["document"]: r for r in rows if r["grant"] == "mind(word)"}
        self.assertEqual(mind["451"]["judgments"], 0)
        row = mind["681"]
        self.assertEqual((row["judgments"], row["proof_routes"]), (2, 1))
        self.assertEqual([(u["sample"], u["query"], u["verdict"])
                          for u in row["routes"][0]["uses"]],
                         [(3, "!mind(word)", "opposed"), (4, "mind(word)", "both")])

    def test_nested_route(self):
        self.assertTrue(hasattr(coverage, "worklist"))
        samples = dialogue.run(["C uses 431", "C by title"], quiet=True).samples
        rows = coverage.worklist(catalog.load(), samples)["worklist"]
        row = next(r for r in rows if r["document"] == "431"
                   and r["grant"] == "sameperson(child,word)")
        self.assertEqual(row["routes"][0]["rules"], ["title", "birth"])
        self.assertEqual(row["routes"][0]["root"], "theotokos(mary)")
