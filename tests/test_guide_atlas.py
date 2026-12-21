"""Follow the atlas chart from the selected proof to the cited grant."""
import json
import re
import unittest

from casaubon import atlas, dialogue
from casaubon.registry import DOCS, ROOT


class AtlasGuideTests(unittest.TestCase):
    def test_suffering_proofs_and_shared_crucifixion(self):
        guide = (ROOT / "docs/atlas/README.md").read_text(encoding="utf-8")
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        target = dialogue.elaborate("God suffered", {"suffering": "flesh"})
        panels = atlas.build_data()["documents"]
        shared = DOCS["Cyril12"].claims.keys() & DOCS["Leo28"].claims.keys()
        self.assertEqual(shared, {"crucified(word,human)"})
        common = dialogue.close(local=dict.fromkeys(shared, "shared grant"))
        self.assertEqual(common[target].origin.split(" · ")[0], "cross")

        for key, passage in (("Cyril12", "cyril-cross"), ("Leo28", "leo-cross")):
            with self.subTest(document=key):
                row = next((line for line in guide.splitlines()
                            if f"[{passage}](" in line), None)
                self.assertIsNotNone(row, f"Missing catalog citation for {key}")
                known = dialogue.close([key])
                self.assertEqual(dialogue.status(known, target), "supported")
                proof = known[target]
                leaf = proof.premises[0] if proof.premises else proof
                self.assertFalse(leaf.premises)
                self.assertIn(f"`{key}`", row)
                self.assertIn(f"`{leaf.claim}`", row)
                self.assertIn(panels[key]["proofs"][target]["kind"], row)
                if proof.premises:
                    self.assertIn(f"`{proof.origin.split(' · ')[0]}`", row)

                link = re.search(re.escape(f"[{passage}](../../sources/catalog.json")
                                 + r"#L(\d+)-L(\d+)\)", row)
                self.assertIsNotNone(link)
                start, end = map(int, link.groups())
                self.assertTrue(1 <= start <= end <= len(lines))
                cited = json.loads("\n".join(lines[start - 1:end]).removesuffix(","))
                self.assertEqual((cited["id"], cited["document"]), (passage, key))
                self.assertIn(leaf.claim, cited["grants"])
                self.assertTrue(shared.issubset(cited["grants"]))
