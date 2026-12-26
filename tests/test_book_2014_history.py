"""Which Cairo readings can a reader recover from linked excerpts?"""
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class CairoCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(coverage, "compare_readings", None)))
        self.docs = {"2014": registry.DOCS["2014"]}
        self.passages = catalog.load()

    def test_cairo_without_excerpt_links(self):
        baseline = coverage.audit(self.docs, self.passages)
        self.assertEqual(baseline["documents"][0]["totals"]["covered"], 0)
        self.assertFalse(any(p.document == "2014" for p in self.passages))
        rows = coverage.compare_readings(self.docs, self.passages)
        self.assertEqual(coverage.audit(self.docs, self.passages), baseline)
        self.assertEqual(rows, coverage.compare_readings(self.docs, self.passages[::-1]))
        self.assertEqual(len(rows), 16)
        self.assertEqual(len({(r["phrase"], r["sense"]) for r in rows}), 16)
        self.assertEqual({r["document"] for r in rows}, {"2014"})
        self.assertEqual({r["linked"] for r in rows}, {"open"})
        self.assertEqual([(r["phrase"], r["sense"], r["claim"], r["full"], r["missing"])
                          for r in rows if r["linked"] != r["full"]], [
            ("one will", "natural", "count(naturalwills,one)", "opposed", ["!count(naturalwills,one)"]),
            ("one will", "personal", "count(personalwills,one)", "supported", ["count(personalwills,one)"]),
            ("two wills", "natural", "count(naturalwills,two)", "supported", ["count(naturalwills,two)"]),
            ("two wills", "personal", "count(personalwills,two)", "opposed", ["!count(personalwills,two)"]),
            ("one nature", "union", "united", "supported", ["united"]),
            ("one nature", "fusion", "fusion", "opposed", ["!fusion"]),
            ("one incarnate nature", "union", "united", "supported", ["united"]),
            ("one incarnate nature", "fusion", "fusion", "opposed", ["!fusion"]),
        ])
        self.assertTrue(all(not r["missing"] for r in rows if r["full"] == "open"))

    def test_union_requires_three_links_to_the_same_document(self):
        docs = {**self.docs, "451": registry.DOCS["451"]}
        links = [replace(self.passages[0], id=f"trial-{i}", document="2014", grants=(sign,))
                 for i, sign in enumerate(("union", "!fusion", "!divided"))]

        def union_rows(passages):
            rows = coverage.compare_readings(docs, passages)
            return [(r["linked"], r["full"], r["missing"]) for r in rows
                    if r["document"] == "2014" and r["claim"] == "united"]

        absent = [("open", "supported", ["united"])] * 2
        for link in links:
            self.assertEqual(union_rows([link]), absent)
        self.assertEqual(union_rows(links), [("supported", "supported", [])] * 2)
        links[-1] = replace(links[-1], document="451")
        self.assertEqual(union_rows(links), absent)

    def test_clash_can_lose_either_or_both_signs(self):
        signs = ("fusion", "!fusion")
        trial = replace(self.docs["2014"], claims=dict.fromkeys(signs, "trial"))
        for grants, verdict, missing in [
            ((), "open", list(signs)),
            (signs[:1], "supported", ["!fusion"]),
            (signs[1:], "opposed", ["fusion"]),
            (signs, "both", []),
        ]:
            link = replace(self.passages[0], document="trial", grants=grants)
            rows = coverage.compare_readings({"trial": trial}, [link])
            self.assertEqual([(r["linked"], r["full"], r["missing"]) for r in rows
                              if r["claim"] == "fusion"], [(verdict, "both", missing)] * 2)
