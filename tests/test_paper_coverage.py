"""Follow the coverage guide from a Greek count to two document rows."""
import json
import re
import unittest

from casaubon import catalog, coverage, dialogue, registry


class PaperCoverageTests(unittest.TestCase):
    def test_same_count_different_witnesses(self):
        page = registry.ROOT / "docs/coverage/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        link = re.search(
            r"\[chalcedon-natures\]\((\.\./\.\./sources/catalog\.json)#L(\d+)-L(\d+)\)",
            guide,
        )
        self.assertIsNotNone(link, "Missing link to the Chalcedon excerpt")
        target, first, last = link.groups()
        source = page.parent / target
        self.assertTrue(source.is_file())
        lines = source.read_text(encoding="utf-8").splitlines()
        passage = json.loads("\n".join(lines[int(first) - 1:int(last)]).rstrip(","))
        self.assertEqual(passage["id"], "chalcedon-natures")
        self.assertIn("ἐν δύο φύσεσιν", passage["excerpt"])
        grant = "count(natures,two)"
        self.assertIn(grant, passage["grants"])
        self.assertEqual(passage["document"], "451")

        report = coverage.audit(registry.DOCS, catalog.load())
        docs = {doc["key"]: doc for doc in report["documents"]}
        for key, expected in (("451", [passage["id"]]), ("681", [])):
            with self.subTest(document=key):
                row, = [r for r in docs[key]["grants"] if r["grant"] == grant]
                self.assertEqual([ref["id"] for ref in row["excerpts"]], expected)
                self.assertEqual(dialogue.status(dialogue.close([key]), grant), "supported")
