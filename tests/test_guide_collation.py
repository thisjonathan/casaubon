"""Follow the aligned quotation from a report to the two document readings."""

import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


class CollationGuideTests(unittest.TestCase):
    def test_reporting_prior_absence_and_accepting_documents(self):
        guide = ROOT / "docs/collation/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        claim = "priorabsence(word)"
        trials = [block for block in re.findall(r"```text\n(.*?)```", text, re.S)
                  if f"~ {claim}" in block]
        self.assertTrue(trials, "Missing trial of the reported proposition")

        passages = {p.id: p for p in catalog.load()}
        letter = passages["arius-before"]
        creed = passages["nicaea-before"]
        self.assertEqual(letter.grants, (claim,))
        self.assertEqual(creed.grants, (dialogue.flip(claim),))

        session = dialogue.Session()
        reports = []
        for line in trials[0].splitlines():
            move, _, expected = line.partition("#")
            reply = session.turn(move)
            if "~" in move:
                self.assertFalse(session.samples)
                self.assertEqual(expected.strip(), reply[0].split()[0], move)
                reports.append(reply[0].split()[:2])
            if "?" in move:
                self.assertEqual(expected.strip(), reply[0].split()[0], move)

        self.assertEqual(reports, [["REPORTED", claim]])
        self.assertEqual([sample[:4] for sample in session.samples], [
            ((), (), claim, "open"),
            ((letter.document,), (), claim, "supported"),
            ((creed.document,), (), claim, "opposed"),
            ((letter.document, creed.document), (), claim, "both"),
        ])
