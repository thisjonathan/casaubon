"""Follow the collection guide's two readings of οὐκ ἦν."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


class CollectionGuideTests(unittest.TestCase):
    def test_quotation_and_condemnation(self):
        guide = ROOT / "docs/collection/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        anchors = re.findall(r"\(\.\./\.\./sources/catalog\.json#L(\d+)(?:-L\d+)?\)", text)
        linked = [lines[int(number) - 1] for number in anchors]
        passages = {p.id: p for p in catalog.load()}
        claim = "priorabsence(word)"
        for key, sign, verdict in (("arius-before", claim, "SUPPORTED"),
                                   ("nicaea-before", dialogue.flip(claim), "OPPOSED")):
            with self.subTest(key=key):
                self.assertTrue(any(f'"id": "{key}"' in line for line in linked),
                                f"Missing catalog link for {key}")
                passage = passages[key]
                self.assertIn("οὐκ ἦν", passage.excerpt)
                self.assertIn(sign, passage.grants)
                command = f"source {passage.document} '{claim}'"
                example = re.search(re.escape(command) + r"\s+#\s+(\w+)", text)
                self.assertIsNotNone(example, command)
                known = dialogue.close([passage.document])
                self.assertEqual(example[1], dialogue.status(known, claim).upper())
                self.assertEqual(example[1], verdict)
