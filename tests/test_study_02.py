"""Replay the annotated dialogue in the hypostasis reading guide."""
from pathlib import Path
import unittest

from casaubon import catalog
from casaubon.dialogue import Session
from casaubon.registry import DOCS


GUIDE = Path(__file__).resolve().parents[1] / "docs/studies/02-hypostasis.md"


class HypostasisStudy(unittest.TestCase):
    def test_local_evidence(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passage = next(p for p in catalog.load() if p.id == "tertullian-unity")
        self.assertIn(passage.id, guide)
        self.assertIn(passage.excerpt, guide)
        for key in ("Tert25", "362"):
            self.assertIn(DOCS[key].url, guide)
            for claim, locator in DOCS[key].claims.items():
                self.assertIn(locator, guide)
                self.assertIn(claim, guide)

    def test_worked_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        self.assertEqual(guide.count("```text\n"), 1)
        block, end, _ = guide.split("```text\n")[1].partition("\n```")
        self.assertTrue(end)
        session = Session()
        for line in block.splitlines():
            reply = session.turn(line)
            if "?" in line:
                expected = line.partition("#")[2].strip()
                self.assertTrue(expected, line)
                self.assertEqual(" ".join(reply[0].split()), expected, line)
        self.assertFalse(session.stack)
        self.assertEqual([row[:4] for row in session.samples], [
            (("Tert25",), (), "count(essences,one)", "supported"),
            (("362",), (), "count(essences,one)", "supported"),
            (("Tert25",), (), "count(essences,three)", "opposed"),
            (("362",), (), "count(essences,three)", "opposed"),
            (("Tert25",), (), "count(hypostases,one)", "open"),
            (("362",), (), "count(hypostases,one)", "opposed"),
            (("Tert25",), (), "count(hypostases,two)", "open"),
            (("362",), (), "count(hypostases,two)", "opposed"),
            (("Tert25",), (), "count(hypostases,three)", "open"),
            (("362",), (), "count(hypostases,three)", "supported"),
            ((), (), "count(essences,one)", "open"),
            (("Tert25",), (), "count(essences,one)", "supported"),
        ])

    def test_three_as_a_personal_count(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        _, start, rest = guide.partition("```dialogue\n")
        self.assertTrue(start, "Missing single-premise trial")
        block, end, _ = rest.partition("\n```")
        self.assertTrue(end)
        session = Session()
        for line in block.splitlines():
            reply = session.turn(line)
            if "?" in line:
                self.assertEqual(reply[0].split()[0], line.partition("#")[2].strip(), line)

        essence = "count(essences,one)"
        three = "count(hypostases,three)"
        one = "count(hypostases,one)"
        self.assertEqual([row[:4] for row in session.samples], [
            (("Tert25",), (), essence, "supported"),
            (("Tert25",), (), three, "open"),
            (("Tert25",), (), one, "open"),
            (("Tert25",), (), three, "open"),  # Before commitment
            (("Tert25",), (three,), essence, "supported"),
            (("Tert25",), (three,), three, "supported"),
            (("Tert25",), (three,), one, "opposed"),
        ])

    def test_non_unus_denies_one_only(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        trials = [part.partition("\n```") for part in guide.split("```dialogue\n")[1:]]
        denials = [trial for trial in trials if "T - count(hypostases,one)" in trial[0]]
        self.assertEqual(len(denials), 1, "Expected one denial-only trial")
        block, end, _ = denials[0]
        self.assertTrue(end)
        session = Session()
        for line in block.splitlines():
            reply = session.turn(line)
            if "?" in line:
                self.assertEqual(reply[0].split()[0], line.partition("#")[2].strip(), line)

        docs = ("Tert25",)
        one = "count(hypostases,one)"
        denial = "!" + one
        self.assertEqual([row[:4] for row in session.samples], [
            (docs, (), one, "open"),
            (docs, (), denial, "open"),  # Before commitment
            (docs, (denial,), one, "opposed"),
            (docs, (denial,), "count(hypostases,two)", "open"),
            (docs, (denial,), "count(hypostases,three)", "open"),
            (docs, (denial,), "count(essences,one)", "supported"),
        ])
        self.assertFalse(session.stack)
        speaker = session.voices["T"]
        self.assertEqual(speaker.books, docs)
        self.assertFalse(speaker.lexicon)
        self.assertEqual(tuple(speaker.claims), (denial,))
