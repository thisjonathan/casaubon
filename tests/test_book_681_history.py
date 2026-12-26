"""Which readings of Constantinople III survive restricting the catalog links?"""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class WillsCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(coverage, "compare_closures", None)))
        parameters = inspect.signature(coverage.compare_closures).parameters
        for option in ("include_excerpts", "include_inferences", "include_readings",
                       "include_reading_gaps"):
            self.assertIn(option, parameters)
        self.docs = {key: registry.DOCS[key] for key in ("681", "451")}
        self.passages = catalog.load()

    def compare(self, passages):
        return coverage.compare_closures(
            self.docs, passages, include_excerpts=True, include_inferences=True,
            include_readings=True, include_reading_gaps=True,
        )

    def test_unlinked_council_distinguishes_direct_and_inferred_denials(self):
        row = self.compare(self.passages)["681"]
        self.assertEqual(row["linked_excerpts"], [])
        self.assertEqual(row["linked_grants"], [])
        self.assertEqual(row["uncovered"], sorted(self.docs["681"].claims))
        self.assertEqual(len(row["uncovered"]), 10)
        self.assertEqual(len(row["full"]), 18)
        self.assertEqual(row["linked"], [])
        self.assertEqual(row["lost"], row["full"])
        self.assertIn("!opposition", row["uncovered"])
        self.assertNotIn("!count(naturalwills,one)", row["uncovered"])
        self.assertEqual(set(row["inferences"]["full"]),
                         set(row["full"]) - set(row["uncovered"]))
        self.assertEqual(row["inferences"]["linked"], {})

        readings = row["readings"]
        self.assertEqual(len(readings), 32)
        self.assertTrue(all(r["linked"] == "open" for r in readings))
        pairs = {(r["phrase"], r["sense"]): (r["full"], r["linked"]) for r in readings}
        self.assertEqual(len(pairs), 32)
        self.assertEqual(pairs["one will", "natural"], ("opposed", "open"))
        self.assertEqual(pairs["one will", "personal"], ("open", "open"))
        changed = [r for r in readings if r["full"] != r["linked"]]
        self.assertEqual(row["changed_readings"], changed)
        self.assertEqual(len(changed), 8)
        self.assertEqual(len({r["claim"] for r in changed}), 6)

    def test_only_the_natural_will_readings_recover(self):
        grant = "count(naturalwills,two)"
        trial = replace(self.passages[0], id="trial-681-wills", document="681", grants=(grant,))
        before = self.compare(self.passages)["681"]
        after = self.compare([*self.passages, trial])["681"]
        self.assertEqual(after["linked_excerpts"], [trial.id])
        self.assertEqual(after["linked_grants"], [grant])
        self.assertEqual(after["linked"], [
            "!count(naturalwills,one)", "!count(naturalwills,three)", grant,
        ])
        self.assertEqual(after["inferences"]["linked"]["!count(naturalwills,one)"],
                         dict(rule="naturalwillsTwoExcludesOne", premises=[grant]))
        self.assertEqual(after["full"], before["full"])
        restored = {"one will": "opposed", "!one will": "supported",
                    "two wills": "supported", "!two wills": "opposed"}
        self.assertEqual(after["readings"], [
            dict(r, linked=restored[r["phrase"]]) if r["sense"] == "natural" else r
            for r in before["readings"]
        ])
        self.assertEqual(after["changed_readings"],
                         [r for r in after["readings"] if r["full"] != r["linked"]])
        self.assertEqual(len(before["changed_readings"]) - len(after["changed_readings"]), 4)
        self.assertEqual(after["changed_readings"], [
            dict(phrase=sign + phrase, sense="number", claim=sign + "count(natures,one)",
                 full=verdict, linked="open")
            for phrase in ("one nature", "one incarnate nature")
            for sign, verdict in (("", "opposed"), ("!", "supported"))
        ])

    def test_chalcedon_cannot_cover_the_same_count_in_681(self):
        links = [p for p in self.passages if p.id == "chalcedon-natures"]
        self.assertEqual([p.document for p in links], ["451"])
        rows = self.compare(links)
        grant = "count(natures,two)"
        self.assertIn(grant, rows["451"]["linked_grants"])
        self.assertIn(grant, rows["681"]["uncovered"])
        self.assertEqual(rows["681"], self.compare([])["681"])
