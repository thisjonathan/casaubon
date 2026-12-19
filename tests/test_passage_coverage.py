"""Check the editorial inventory against both source inputs."""
import json
import unittest
from collections import Counter
from dataclasses import replace
from importlib.util import find_spec

from casaubon import catalog, registry
from tests.test_sources import invoke


class PassageCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.coverage"), "missing coverage command")
        from casaubon import coverage
        self.coverage = coverage

    def test_parallel_nicaea(self):
        pair = [p for p in catalog.load() if p.id in ("nicaea-son", "nicaea-latin")]
        report = self.coverage.audit({"325": registry.DOCS["325"]}, pair)
        rows = {row["grant"]: row for row in report["documents"][0]["grants"]}
        denial = rows["!created(word)"]
        self.assertEqual(denial["locator"], "Profession §1")
        self.assertEqual(denial["count"], 2)
        self.assertEqual([(p["id"], p["language"]) for p in denial["excerpts"]],
                         [("nicaea-son", "grc"), ("nicaea-latin", "la")])
        # Both excerpts also map to sameessence. Each grant contributes once.
        self.assertEqual(report["totals"]["covered"], 2)
        self.assertEqual(report["totals"]["multiple"], 2)
        single = replace(registry.DOCS["325"], claims={"!created(word)": "Profession §1"})
        links = [replace(p, grants=("!created(word)",)) for p in pair]
        totals = self.coverage.audit({"325": single}, links)["documents"][0]["totals"]
        self.assertEqual(totals, dict(grants=1, covered=1, zero=0, one=0, multiple=1))

    def test_partial_uncovered_and_catalog_only(self):
        docs = {
            "A": registry.Document("First", "", {"x": "§1", "!x": "§1"}, "trial"),
            "B": registry.Document("Second", "", {"x": "§2"}, "trial"),
        }
        linked = replace(catalog.load()[0], id="linked", document="A", grants=("x",))
        lone = replace(linked, id="alone", document=None, grants=(), locator="§3")
        report = self.coverage.audit(docs, [linked, lone])
        first, second = report["documents"]
        self.assertEqual(first["totals"], dict(grants=2, covered=1, zero=1, one=1, multiple=0))
        self.assertEqual(second["totals"], dict(grants=1, covered=0, zero=1, one=0, multiple=0))
        self.assertEqual(first["grants"][1]["excerpts"], [])
        self.assertEqual(second["grants"][0]["excerpts"], [])
        self.assertEqual(report["catalog_only"], [
            dict(id="alone", language=lone.language, locator="§3", work=lone.work)
        ])
        text = self.coverage.format_text(report)
        self.assertIn("0/1 direct grants", text)
        self.assertIn("1/2 direct grants", text)
        self.assertEqual(text.count("alone"), 1)

    def test_command_formats(self):
        def run(*args):
            return invoke("-B", "-m", "casaubon.coverage", *args)

        raw, text = run("--json"), run()
        self.assertEqual(raw, run("--json"))
        self.assertEqual(text, run())
        report = json.loads(raw)
        passages = catalog.load()
        counts = Counter((p.document, g) for p in passages for g in p.grants)
        expected = [(key, loc, g) for key, doc in registry.DOCS.items()
                    for g, loc in doc.claims.items()]
        self.assertEqual([d["key"] for d in report["documents"]], list(registry.DOCS))
        rows = [(d["key"], r["locator"], r["grant"], r["count"])
                for d in report["documents"] for r in d["grants"]]
        self.assertEqual(rows, [(k, loc, g, counts[k, g]) for k, loc, g in expected])
        sizes = [counts[k, g] for k, _, g in expected]
        covered = sum(n > 0 for n in sizes)
        only = [p.id for p in passages if p.document is None]
        self.assertEqual([p["id"] for p in report["catalog_only"]], only)
        self.assertEqual(report["totals"], dict(
            grants=len(sizes), covered=covered, zero=sizes.count(0), one=sizes.count(1),
            multiple=sum(n > 1 for n in sizes), documents=len(registry.DOCS),
            excerpts=len(passages), catalog_only=len(only)))
        self.assertIn(f"Overall · {covered}/{len(sizes)} direct grants", text)
