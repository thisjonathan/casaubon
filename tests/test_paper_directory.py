"""Follow the two quotations in the studies index to their signed readings."""
import json
from pathlib import Path
import re
import unittest

from casaubon import dialogue
from casaubon.registry import DOCS


ROOT = Path(__file__).resolve().parents[1]


class PaperDirectoryTests(unittest.TestCase):
    def test_prior_absence_in_letter_and_anathema(self):
        index = ROOT / "docs/studies/README.md"
        catalog = ROOT / "sources/catalog.json"
        self.assertTrue(index.is_file())
        self.assertTrue(catalog.is_file())
        guide = index.read_text(encoding="utf-8")
        lines = catalog.read_text(encoding="utf-8").splitlines()
        question = dialogue.typed("priorabsence(word)")
        for pid, key, grant, verdict in (
            ("arius-before", "Arius", question, "supported"),
            ("nicaea-before", "325", "!" + question, "opposed"),
        ):
            with self.subTest(passage=pid):
                link = re.search(
                    rf"\[{pid}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide
                )
                self.assertIsNotNone(link, pid)
                first, last = map(int, link.groups())
                passage = "\n".join(lines[first - 1:last]).rstrip().removesuffix(",")
                record = json.loads(passage)
                self.assertEqual(record["id"], pid)
                self.assertIn("οὐκ ἦν", record["excerpt"])
                self.assertEqual(record["document"], key)
                self.assertIn(grant, record["grants"])
                self.assertIn(grant, DOCS[key].claims)
                self.assertEqual(dialogue.status(dialogue.close([key]), question), verdict)
