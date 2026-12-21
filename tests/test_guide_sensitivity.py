"""Compare the guide's two kinds of denial with forward closure."""
import unittest
from unittest.mock import patch

from casaubon import dialogue
from casaubon.registry import ROOT
from casaubon.sensitivity import analyze


class SensitivityGuideTests(unittest.TestCase):
    def test_one_natural_will_and_opposition(self):
        guide = ROOT / "docs/sensitivity/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        rows = {}
        for line in text.splitlines():
            cells = [cell.strip(" `*").lower() for cell in line.strip("|").split("|")]
            if len(cells) >= 3:
                rows[cells[0]] = tuple(cells[1:3])
        one = "count(naturalwills,one)"
        two = "count(naturalwills,two)"
        label = "naturalwillsTwoExcludesOne"
        before = dialogue.close(["681"])
        enabled = {k: v for k, v in dialogue.RULES.items() if k != label}
        with patch.object(dialogue, "RULES", enabled):
            after = dialogue.close(["681"])

        for claim in (one, two, "opposition"):
            self.assertIn(claim, rows)
            expected = dialogue.status(before, claim), dialogue.status(after, claim)
            self.assertEqual(rows[claim], expected)
        self.assertEqual(before["!" + one].premises, (before[two],))
        for grant in (two, "!opposition"):
            self.assertEqual(after[grant].premises, ())
            self.assertEqual(after[grant].origin, "681 · Exposition, natural volitions and action")

        trial = analyze(docs=["681"], rules=[label], max_checks=1)["trials"][label]
        self.assertEqual(trial["lost"], sorted(before.keys() - after.keys()))
        self.assertEqual(trial["lost"], ["!" + one])
