"""Replay the Ephesus study and distinguish proofs with the same verdict."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/04-ephesus.md"


class EphesusStudyTests(unittest.TestCase):
    def test_local_evidence(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = {p.id: p for p in catalog.load()}
        for key in ("cyril-birth", "nestorius-passion", "cyril-cross", "leo-cross"):
            with self.subTest(key=key):
                passage = passages[key]
                for detail in (key, passage.document, passage.locator, passage.url,
                               passage.excerpt, passage.gloss, *passage.grants):
                    self.assertIn(detail, guide)

    def test_worked_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        blocks = re.findall(r"^```text\n(.*?)^```$", GUIDE.read_text(encoding="utf-8"),
                            re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        session = dialogue.Session()
        traces = {}
        diagnostics = []
        for line in blocks[0].splitlines():
            move, _, expected = line.partition("#")
            reply = session.turn(line)
            if any(op in move for op in (" ? ", " + ", " by ")):
                answer = reply[-1] if reply[0].startswith("APPLIES") else reply[0]
                self.assertEqual(answer.removeprefix("BEFORE COMMITMENT  ").split()[0],
                                 expected.strip(), move)
                if answer.startswith(("AMBIGUOUS", "BLOCKED")):
                    diagnostics.append((move.strip(), answer.split()[0]))
                traces[move.strip()] = reply
        self.assertFalse(session.stack)
        self.assertEqual(diagnostics, [
            ("C ? God suffered", "AMBIGUOUS"),
            ("N by birth", "BLOCKED"),
            ("N by title", "BLOCKED"),
        ])
        self.assertEqual(traces["N by birth"], [
            "BLOCKED  birth needs sameperson(child,word), born(child,mary,human)"])
        self.assertEqual(traces["N by title"], ["BLOCKED  title needs born(word,mary,human)"])
        c, n, a, leo, r = ("431",), ("Nestorius",), ("Cyril12",), ("Leo28",), ("1994",)
        birth, title = "born(word,mary,human)", "theotokos(mary)"
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        cross = "crucified(word,human)"
        self.assertEqual([row[:4] for row in session.samples], [
            (c, (), "originates(mary,divine)", "opposed"),
            (c, (), birth, "supported"),
            (c, (), title, "supported"),
            (c, (), human, "supported"),
            (c, (), divine, "opposed"),
            (c, (), cross, "open"),
            (n, (), "christotokos(mary)", "supported"),
            (n, (), "count(subjects,two)", "open"),
            (n, (), title, "open"),
            (n, (), human, "open"),
            (n, (), divine, "opposed"),
            (n, (), birth, "open"),
            (n, (birth,), title, "supported"),
            (n, (), title, "open"),
            (a, (), cross, "supported"),
            (a, (), human, "supported"),
            (a, (), divine, "open"),
            (leo, (), cross, "supported"),
            (leo, (), human, "supported"),
            (leo, (), divine, "open"),
            (r, (), "christotokos(mary)", "supported"),
            (r, (), title, "supported"),
        ])
        for move, origins in [
            ("C by title", ["title", "birth", "431", "431", "431"]),
            ("C ? God suffered", ["passion", "431", "431"]),
            ("A ? " + human, ["Cyril12"]),
            ("L ? " + human, ["cross", "Leo28"]),
            ("R ? " + title, ["1994"]),
        ]:
            self.assertEqual([s.split("←")[1].split()[0] for s in traces[move] if "←" in s],
                             origins, move)
