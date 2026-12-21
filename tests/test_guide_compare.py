"""Trace the procession comparison from the two Latin records to the verdicts."""
import json
import re
import unittest

from casaubon.dialogue import close, status
from casaubon.registry import DOCS, ROOT


class CompareGuideTests(unittest.TestCase):
    def test_procession_from_shared_grants(self):
        path = ROOT / "docs/compare/README.md"
        self.assertTrue(path.is_file())
        guide = path.read_text(encoding="utf-8")
        catalog = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        grants = []
        for key, entry in (("Quicumque", "quicumque-spirit"),
                           ("Augustine5", "augustine-principle")):
            link = re.search(rf"\[{entry}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
            self.assertIsNotNone(link, entry)
            start, end = map(int, link.groups())
            record = json.loads("\n".join(catalog[start - 1:end]).rstrip(","))
            self.assertEqual((record["id"], record["document"]), (entry, key))
            self.assertEqual(set(record["grants"]), set(DOCS[key].claims))
            grants.append(set(record["grants"]))

        left, right = grants
        contexts = [close(local=dict.fromkeys(signs, "trial"))
                    for signs in (left, right, left & right, left | right)]
        son = "proceeds(spirit,word)"
        self.assertIn(son, contexts[0].keys() & contexts[1].keys())
        self.assertNotIn(son, contexts[2])
        for claim in (son, "count(principles,two)"):
            row = re.search(rf"^\|\s*`{re.escape(claim)}`\s*\|(.+?)\|\s*$", guide, re.M)
            self.assertIsNotNone(row, claim)
            self.assertEqual([cell.strip() for cell in row[1].split("|")],
                             [status(context, claim).upper() for context in contexts])
