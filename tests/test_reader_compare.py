"""Check the browser examples against the desk's actual direct links."""
import json
import re
import unittest

from casaubon import catalog, dialogue, reader
from casaubon.registry import DOCS, ROOT
from tests.test_reader import snapshot


class ReaderComparisonTests(unittest.TestCase):
    def test_comparison_examples(self):
        page = reader.render()
        self.assertIn('id="comparison"', page)
        self.assertIn("compare(index.get(selected[0]), index.get(selected[1]))", page)
        rows = {r["passage"]["id"]: r for r in snapshot(page)}
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        plans = re.findall(r"```json\n(\{.*?\})\n```", guide, re.DOTALL)
        checks = [step["expect"] for plan in plans for step in json.loads(plan)["steps"]
                  if "#shared code" in step.get("expect", {})]
        self.assertTrue({
            ("#nicaea-son", "#nicaea-latin"),
            ("#arius-before", "#nicaea-before"),
            ("#nicaea-son", "#john-flesh-la"),
        }.issubset(tuple(c["article a"]) for c in checks))
        passages = {p.id: p for p in catalog.load()}
        for check in checks:
            left, right = [passages[name[1:]] for name in check["article a"]]
            with self.subTest(pair=(left.id, right.id)):
                a, b = set(left.grants), set(right.grants)
                self.assertEqual(check["#shared code"], [g for g in left.grants if g in b])
                opposite = [(g, dialogue.flip(g)) for g in left.grants if dialogue.flip(g) in b]
                self.assertEqual(check["#opposite code"], [g for pair in opposite for g in pair])
                citations = []
                for side, p, other in (("A", left, b), ("B", right, a)):
                    unmatched = set(p.grants) - other - set(map(dialogue.flip, other))
                    self.assertEqual(check[f"#only{side} code"], [g for g in p.grants if g in unmatched])
                    self.assertEqual(rows[p.id]["passage"]["grants"], list(p.grants))
                    for g in p.grants:
                        locator = DOCS[p.document].claims[g]
                        self.assertEqual(rows[p.id]["mapping"]["locators"][g], locator)
                        citations.append(f"{side} [{p.document}] · {locator}")
                self.assertCountEqual(check["#comparison small"], citations)
