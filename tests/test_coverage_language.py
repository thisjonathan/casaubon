"""Compare direct coverage with an independent set calculation."""
import json
import unittest
from dataclasses import replace
from itertools import combinations

from casaubon import bibliography, catalog, coverage, registry
from tests.test_sources import invoke


class CoverageIntersectionTests(unittest.TestCase):
    def test_catalog_intersections(self):
        self.assertTrue(hasattr(coverage, "intersections"))
        passages = catalog.load()
        report = coverage.intersections(registry.DOCS, passages)
        args = ("-B", "-m", "casaubon.coverage", "--intersections")
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        text = invoke(*args)
        self.assertIn("grc ∩ la · 2", text)
        self.assertIn("ed-ed1eca3fd10a7d73a81a", text)
        sections = report.pop("intersections")
        self.assertEqual(set(sections), {"languages", "editions"})
        combined = json.loads(invoke(*args, "--worklist", "--json"))
        self.assertEqual(combined.pop("intersections"), sections)
        self.assertEqual(combined, json.loads(invoke(*args[:-1], "--worklist", "--json")))
        self.assertEqual(report, coverage.audit(registry.DOCS, passages))
        editions = bibliography.build(registry.DOCS, passages)["editions"]
        keys = {x["id"]: e["key"] for e in editions for x in e["excerpts"]}
        for axis, section in sections.items():
            expected = {}
            for p in passages:
                key = p.language if axis == "languages" else keys[p.id]
                expected.setdefault(key, set()).update((p.document, g) for g in p.grants)
            self.assertEqual(set(section["groups"]), set(expected))
            self.assertEqual(len(set.union(*expected.values())), report["totals"]["covered"])
            for key, grants in expected.items():
                self.assertEqual(section["groups"][key]["covered"], len(grants))
            shared = {(a, b): expected[a] & expected[b]
                      for a, b in combinations(sorted(expected), 2) if expected[a] & expected[b]}
            self.assertEqual(len(section["pairs"]), len(shared))
            for row in section["pairs"]:
                self.assertCountEqual([(g["document"], g["grant"]) for g in row["grants"]],
                                      shared[row["left"], row["right"]])
        self.assertEqual(len(sections["editions"]["groups"]), 19)
        self.assertEqual(sections["languages"]["pairs"][0]["grants"], [
            {"document": "325", "grant": "!created(word)"},
            {"document": "325", "grant": "sameessence(word,father)"},
        ])

    def test_repeated_links_and_distinct_books(self):
        self.assertTrue(hasattr(coverage, "intersections"))
        greek, latin = [p for p in catalog.load() if p.id in ("nicaea-son", "nicaea-latin")]

        def link(p, key):
            return replace(p, id=p.id + "-" + key, document=key, grants=("!created(word)",))

        links = [link(greek, "325"), link(latin, "381")]
        sections = coverage.intersections(registry.DOCS, links)["intersections"]
        for section in sections.values():
            self.assertEqual(section["pairs"], [])
        links.extend([link(greek, "381"), link(latin, "325"),
                      replace(links[0], id="another")])
        sections = coverage.intersections(registry.DOCS, links)["intersections"]
        for section in sections.values():
            self.assertEqual([g["covered"] for g in section["groups"].values()], [2, 2])
            self.assertEqual([g["document"] for g in section["pairs"][0]["grants"]],
                             ["325", "381"])

        # A third citation in Greek adds two edition pairs and no language pair.
        links.append(replace(links[0], id="third", edition="Hypothetical third citation"))
        report = coverage.intersections(registry.DOCS, links)
        self.assertEqual(report["totals"]["covered"], 2)
        self.assertEqual(report["intersections"]["languages"], sections["languages"])
        pairs = report["intersections"]["editions"]["pairs"]
        self.assertCountEqual([len(pair["grants"]) for pair in pairs], [1, 1, 2])
