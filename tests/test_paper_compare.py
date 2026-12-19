"""Follow the two quotations and vary the attribution of the Nicene one."""
import json
import re
import unittest

from casaubon.compare import compare
from casaubon.dialogue import Speaker
from casaubon.registry import DOCS, ROOT


class PaperCompareTests(unittest.TestCase):
    def test_prior_absence_under_condemnation_or_report(self):
        page = ROOT / "docs/compare/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        catalog = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        claim = "priorabsence(word)"
        for passage, key, sign in (("nicaea-before", "325", "!" + claim),
                                   ("arius-before", "Arius", claim)):
            link = re.search(rf"\[{passage}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
            self.assertIsNotNone(link, passage)
            first, last = map(int, link.groups())
            record = json.loads("\n".join(catalog[first - 1:last]).rstrip(","))
            self.assertEqual((record["id"], record["document"], record["grants"]),
                             (passage, key, [sign]))
            self.assertIn("οὐκ ἦν", record["excerpt"])
            self.assertIn(sign, DOCS[key].claims)

        baseline = compare("325", "Arius", "!" + claim)
        self.assertEqual(baseline["conflicts"], [[claim, "!" + claim]])
        self.assertEqual(baseline["new"], [])

        # Retain the profession while treating the quoted position as a report.
        grants = dict(DOCS["325"].claims)
        self.assertEqual(grants.pop("!" + claim), "Closing anathemas §2")
        trial = compare(Speaker(claims=grants), "Arius", "!" + claim)
        self.assertEqual(trial["query"], {"claim": "!" + claim, "left": "open",
                                          "right": "opposed", "pooled": "opposed"})
        self.assertEqual(trial["conflicts"], [])
        self.assertEqual(trial["common"], ["begotten(word,father)"])
