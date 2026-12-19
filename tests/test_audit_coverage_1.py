"""Keep hypothetical document links without grants visible on request."""
import inspect
import json
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry
from tests.test_sources import invoke


class EmptyGrantTests(unittest.TestCase):
    def setUp(self):
        self.by_id = {p.id: p for p in catalog.load()}
        self.empty = replace(self.by_id["nicaea-son"], id="trial-empty", grants=())

    def test_single_document_link(self):
        self.assertIn("include_empty_grants", inspect.signature(coverage.audit).parameters)
        default = coverage.audit(registry.DOCS, [self.empty])
        self.assertEqual(set(default), {"totals", "documents", "catalog_only"})
        self.assertNotIn("trial-empty", coverage.format_text(default))
        report = coverage.audit(registry.DOCS, [self.empty], include_empty_grants=True)
        self.assertEqual(report["totals"], dict(
            documents=22, excerpts=1, catalog_only=0, grants=114,
            covered=0, zero=114, one=0, multiple=0))
        text = coverage.format_text(report)
        self.assertEqual(text.count("trial-empty"), 1)
        self.assertIn("[325] trial-empty (grc) · Nicaea I, Creed (325) · "
                      "Profession, clause on the Son", text)
        self.assertEqual(report.pop("empty_grants"), [
            dict(document="325", id="trial-empty", language="grc",
                 work="Nicaea I, Creed (325)", locator="Profession, clause on the Son")
        ])
        self.assertEqual(report, default)

    def test_mixed_witnesses(self):
        self.assertIn("include_empty_grants", inspect.signature(coverage.intersections).parameters)
        greek = self.by_id["nicaea-son"]
        latin = self.by_id["nicaea-latin"]
        other = replace(self.by_id["arius-ages"], id="another-empty", grants=())
        passages = [greek, self.empty, self.by_id["john-word-grc"], latin,
                    replace(greek, id="repeat-grc"), other, replace(latin, id="repeat-la")]
        default = coverage.intersections(registry.DOCS, passages)
        report = coverage.intersections(registry.DOCS, passages, include_empty_grants=True)
        self.assertEqual(report.pop("empty_grants"), [
            dict(document=p.document, id=p.id, language=p.language, work=p.work,
                 locator=p.locator) for p in (self.empty, other)
        ])
        self.assertEqual(report, default)
        self.assertEqual([p["id"] for p in report["catalog_only"]], ["john-word-grc"])
        self.assertEqual([r["count"] for d in report["documents"] for r in d["grants"]
                          if r["count"]], [4, 4])
        for section in report["intersections"].values():
            self.assertEqual([pair["grants"] for pair in section["pairs"]],
                             [[dict(document="325", grant=g) for g in greek.grants]])

    def test_combined_command(self):
        command = ("-B", "-m", "casaubon.coverage")
        self.assertIn("--empty-grants", invoke(*command, "--help"))
        args = (*command, "--worklist", "--intersections")
        default = invoke(*args, "--json")
        report = json.loads(invoke(*args, "--empty-grants", "--json"))
        self.assertEqual(report.pop("empty_grants"), [])
        self.assertEqual(default, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        self.assertEqual(invoke(*args, "--empty-grants"),
                         invoke(*args) + "\nDocument-linked excerpts without grants · 0\n")
