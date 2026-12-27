"""Compare direct coverage with an independent set calculation."""
import json
import unittest
from dataclasses import replace
from inspect import signature
from itertools import combinations

from casaubon import bibliography, catalog, coverage, registry
from tests.test_sources import invoke


class CoverageIntersectionTests(unittest.TestCase):
    def test_invalid_grant_links_and_recovery(self):
        greek, latin = [p for p in catalog.load() if p.id in ("nicaea-son", "nicaea-latin")]
        grant = "!created(word)"
        repeated = replace(greek, grants=(grant, grant))
        unlinked = replace(latin, document=None, grants=(grant,))
        for links in ([repeated], [unlinked], [repeated, unlinked], [unlinked, repeated]):
            with self.subTest(ids=[p.id for p in links]):
                with self.assertRaises(ValueError) as error:
                    coverage.intersections(registry.DOCS, links, include_edition_excerpts=True)
                message = str(error.exception)
                self.assertIn(links[0].id, message)
                if links[0] is repeated:
                    self.assertIn("repeated grant", message)
                    self.assertIn(grant, message)
                else:
                    self.assertIn("unlinked", message)

        first = replace(repeated, grants=(grant,))
        second = replace(unlinked, document="325")
        report = coverage.intersections(registry.DOCS, [first, second])
        self.assertEqual(report["totals"]["covered"], 1)
        self.assertEqual(report["totals"]["multiple"], 1)

        # A second Greek ID sorts earlier but comes last in the catalog.
        links = [first, second, replace(first, id="another")]
        report = coverage.intersections(registry.DOCS, links, include_edition_excerpts=True)
        self.assertEqual(report["totals"]["covered"], 1)
        editions = report["intersections"]["editions"]
        pair, = editions["pairs"]
        row, = pair["grants"]
        self.assertEqual({editions["groups"][key]["language"]: ids
                          for key, ids in row["excerpt_ids"].items()},
                         {"grc": ["nicaea-son", "another"], "la": ["nicaea-latin"]})

    def test_edition_excerpts_follow_citation_when_labels_swap(self):
        self.assertIn("include_edition_excerpts", signature(coverage.intersections).parameters)
        greek = next(p for p in catalog.load() if p.id == "nicaea-son")
        grant = "!created(word)"

        def trial(first, second):
            links = [replace(greek, id=name, edition=label, grants=(grant,))
                     for name, label in (("trial-one", first), ("trial-two", second))]
            report = coverage.intersections(registry.DOCS, links, include_edition_excerpts=True)
            section = report["intersections"]["editions"]
            pair, = section["pairs"]
            row, = pair["grants"]
            citations = bibliography.build(registry.DOCS, links)["editions"]
            keys = {e["edition"]: e["key"] for e in citations}
            self.assertEqual([pair["left"], pair["right"]], sorted(keys.values()))
            self.assertEqual(row.pop("excerpt_ids"),
                             {keys[first]: ["trial-one"], keys[second]: ["trial-two"]})
            self.assertEqual(row, {"document": "325", "grant": grant})
            self.assertEqual(report["totals"]["covered"], 1)
            self.assertEqual(report, coverage.intersections(registry.DOCS, links))
            return report

        self.assertEqual(trial("Trial A", "Trial B"), trial("Trial B", "Trial A"))

    def test_edition_excerpts_by_document_and_grant(self):
        self.assertIn("include_edition_excerpts", signature(coverage.intersections).parameters)
        greek = next(p for p in catalog.load() if p.id == "nicaea-son")
        grant = "!created(word)"
        links = [replace(greek, id=f"{label}-{doc}", edition=label, document=doc,
                         grants=(grant,)) for doc in ("325", "381") for label in ("a", "b")]
        links.append(replace(links[0], id="a-1"))
        report = coverage.intersections(registry.DOCS, links, include_edition_excerpts=True)
        section = report["intersections"]["editions"]
        keys = {group["edition"]: key for key, group in section["groups"].items()}
        pair, = section["pairs"]
        self.assertEqual(pair["grants"], [
            dict(document="325", grant=grant,
                 excerpt_ids={keys["a"]: ["a-325", "a-1"], keys["b"]: ["b-325"]}),
            dict(document="381", grant=grant,
                 excerpt_ids={keys["a"]: ["a-381"], keys["b"]: ["b-381"]}),
        ])
        self.assertEqual(report["totals"]["covered"], 2)
        self.assertEqual([g["covered"] for g in section["groups"].values()], [2, 2])

        links.extend([replace(links[0], id="a-other", grants=("sameessence(word,father)",)),
                      replace(greek, id="c-both", edition="c")])
        report = coverage.intersections(registry.DOCS, links, include_edition_excerpts=True)
        section = report["intersections"]["editions"]
        keys = {group["edition"]: key for key, group in section["groups"].items()}
        self.assertEqual(len(section["pairs"]), 3)
        for pair in section["pairs"]:
            for row in pair["grants"]:
                self.assertEqual(row["excerpt_ids"], {
                    key: [p.id for p in links if keys[p.edition] == key
                          and p.document == row["document"] and row["grant"] in p.grants]
                    for key in (pair["left"], pair["right"])
                })

    def test_edition_excerpts_cli(self):
        args = ("-B", "-m", "casaubon.coverage")
        self.assertIn("--edition-excerpts", invoke(*args, "--help"))
        report = json.loads(invoke(*args, "--edition-excerpts", "--json"))
        text = invoke(*args, "--intersections", "--edition-excerpts")
        pair, = report["intersections"]["editions"]["pairs"]
        for row in pair["grants"]:
            self.assertEqual(row.pop("excerpt_ids"), {
                pair["left"]: ["nicaea-latin"], pair["right"]: ["nicaea-son"]})
            self.assertIn(f"    [325] {row['grant']}\n"
                          f"      {pair['left']} · nicaea-latin\n"
                          f"      {pair['right']} · nicaea-son", text)
        self.assertEqual(report, coverage.intersections(registry.DOCS, catalog.load()))

    def test_empty_grants_abbreviation_with_edition_excerpts(self):
        args = ("-B", "-m", "casaubon.coverage")
        self.assertIn("--edition-excerpts", invoke(*args, "--help"))
        for flags in ((), ("--json",)):
            self.assertEqual(invoke(*args, "--e", *flags), invoke(*args, "--empty-grants", *flags))
        combined = json.loads(invoke(*args, "--e", "--edition-excerpts", "--json"))
        self.assertIn("empty_grants", combined)
        pair, = combined["intersections"]["editions"]["pairs"]
        self.assertEqual(pair["grants"][0]["excerpt_ids"],
                         {pair["left"]: ["nicaea-latin"], pair["right"]: ["nicaea-son"]})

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
