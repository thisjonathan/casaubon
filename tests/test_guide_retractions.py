"""Replay the guide's single withdrawals from the linked passage records."""
import json
import re
import unittest

from casaubon.dialogue import close, status
from casaubon.registry import DOCS, ROOT
from casaubon.retractions import analyze


class RetractionsGuideTests(unittest.TestCase):
    def test_one_grant_withdrawn_from_each_passage(self):
        guide = (ROOT / "docs/retractions/README.md").read_text(encoding="utf-8")
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        query = "suffered(word,human)"
        passages = {"cyril-cross": "Cyril12", "leo-cross": "Leo28"}
        withdrawals = []
        for line in guide.splitlines():
            cells = [cell.strip(" `*") for cell in line.strip("|").split("|")]
            if len(cells) >= 3 and cells[0] in passages.values():
                withdrawals.append(tuple(cells[:3]))

        # The guide identifies these rows as grants 3, 4 and 5 in the pooled report.
        pooled = analyze(query, docs=["431", *passages.values()], max_checks=0)
        self.assertEqual(
            [(doc, claim) for doc, claim, _ in withdrawals],
            [(g["document"], g["claim"]) for g in pooled["eligible"][2:5]],
        )

        for passage, key in passages.items():
            with self.subTest(passage=passage):
                link = re.search(
                    rf"\[{passage}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
                self.assertIsNotNone(link)
                start, end = map(int, link.groups())
                record = json.loads("\n".join(lines[start - 1:end]).rstrip(","))
                self.assertEqual((record["id"], record["document"]), (passage, key))
                self.assertEqual(set(record["grants"]), set(DOCS[key].claims))

                # Each row names the grant withheld and the surviving verdict.
                rows = [(claim, verdict) for doc, claim, verdict in withdrawals if doc == key]
                self.assertCountEqual([claim for claim, _ in rows], record["grants"])
                for removed, verdict in rows:
                    remaining = dict(DOCS[key].claims)
                    del remaining[removed]
                    known = close(local=remaining)
                    self.assertEqual(verdict, status(known, query).upper())
                    if removed == query:
                        self.assertEqual(known[query].origin.split()[0], "cross")
                        self.assertEqual([p.claim for p in known[query].premises],
                                         ["crucified(word,human)"])
