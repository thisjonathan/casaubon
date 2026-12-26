"""Check the reduced dispute against the registered dialogue."""
import re
import unittest

from casaubon import dialogue
from casaubon.registry import ROOT, get_case


class ReadingsGuideTests(unittest.TestCase):
    def test_one_natural_will_disputes_wills_but_preserves_activities(self):
        page = ROOT / "docs/readings/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        lines = get_case("11").path.read_text(encoding="utf-8").splitlines()
        one = dialogue.elaborate("one will", {"will": "natural"})
        two = dialogue.elaborate("two wills", {"will": "natural"})
        original = [move for move in dialogue.iter_history(lines)
                    if move.text.startswith("Third&Monothelite ?")]
        expected = [(("681",), (one,), two, "both"),
                    (("681",), (one,), "count(operations,two)", "supported")]
        self.assertEqual([move.samples[0][:4] for move in original], expected)

        blocks = [block.splitlines() for block in re.findall(r"```text\n(.*?)```", guide, re.S)
                  if original[0].text in block]
        self.assertTrue(blocks, "Missing reduced dialogue on the natural count")
        remaining = iter(lines)
        for line in blocks[0]:
            self.assertIn(line, remaining)
        questions = [move for move in dialogue.iter_history(blocks[0]) if move.op == "?"]
        self.assertEqual([move.samples[0][:4] for move in questions], expected)
