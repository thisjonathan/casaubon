"""Check which references survive a single catalog deletion."""
import unittest

from casaubon import catalog, coverage, registry


class CoverageDeletionTests(unittest.TestCase):
    def test_remove_either_nicaea_profession(self):
        passages = catalog.load()
        greek = dict(id="nicaea-son", language="grc", work="Nicaea I, Creed (325)",
                     locator="Profession, clause on the Son")
        latin = dict(id="nicaea-latin", language="la", work="Nicaea I, Creed (325)",
                     locator="Latin profession, clause on the Son")
        for removed, survivor in (("nicaea-son", latin), ("nicaea-latin", greek)):
            with self.subTest(removed=removed):
                remaining = [p for p in passages if p.id != removed]
                report = coverage.intersections(registry.DOCS, remaining)
                documents = {d["key"]: d for d in report["documents"]}
                rows = {r["grant"]: r for r in documents["325"]["grants"]}
                for grant in ("!created(word)", "sameessence(word,father)"):
                    self.assertEqual(rows[grant]["locator"], "Profession §1")
                    self.assertEqual(rows[grant]["count"], 1)
                    self.assertEqual(rows[grant]["excerpts"], [survivor])
                self.assertEqual(report["totals"], dict(
                    documents=22, excerpts=23, catalog_only=5, grants=114,
                    covered=32, zero=82, one=32, multiple=0))
                self.assertEqual(report["intersections"]["languages"]["pairs"], [])
                self.assertEqual(report["intersections"]["editions"]["pairs"], [])

    def test_remove_catalog_only_john(self):
        passages = catalog.load()
        baseline = coverage.audit(registry.DOCS, passages)
        remaining = [p for p in passages if p.id != "john-word-grc"]
        report = coverage.audit(registry.DOCS, remaining)
        self.assertEqual(report["documents"], baseline["documents"])
        self.assertEqual(baseline["totals"]["catalog_only"], 5)
        self.assertEqual(report["totals"]["catalog_only"], 4)
        self.assertEqual(len(report["catalog_only"]), 4)
        self.assertEqual(report["catalog_only"], [
            ref for ref in baseline["catalog_only"] if ref["id"] != "john-word-grc"
        ])
