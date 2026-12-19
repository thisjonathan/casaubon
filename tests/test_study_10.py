"""Replay the case 10 reduction and compare complete signed closures."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/10-premises.md"
TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"
GOD = "god(word)"
CHILD = "born(child,mary,human)"
IDENTITY = "sameperson(child,word)"


class PremisesStudyTests(unittest.TestCase):
    def guide(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        return GUIDE.read_text(encoding="utf-8")

    def test_identity_survives_only_outside_supposition(self):
        trial = re.search(r"^```dialogue\n(.*?)^```$", self.guide(), re.M | re.S)
        self.assertIsNotNone(trial)
        moves = [line.partition("#")[0].strip() for line in trial[1].splitlines()]
        original = (ROOT / "sources/10-premises/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        baseline = [original[n - 1] for n in (3, 4, 7, 8, 12, 13, 15, 16)]
        self.assertEqual(moves, baseline[:2] + [baseline[3], baseline[2]] + baseline[4:])

        for lines, retained, verdict in ((baseline, set(), "open"),
                                         (moves, {IDENTITY}, "supported")):
            session = dialogue.Session()
            for line in lines:
                session.turn(line)
            self.assertEqual([row[2:4] for row in session.samples[-2:]],
                             [(TITLE, "both"), (TITLE, verdict)])
            self.assertEqual(set(session.samples[-1][1]), {CHILD, GOD} | retained)

    def test_historical_readings(self):
        guide = self.guide()
        passage = next(p for p in catalog.load() if p.id == "cyril-birth")
        self.assertEqual(passage.document, "431")
        origin = "originates(mary,divine)"
        self.assertEqual(tuple(passage.grants), ("!" + origin,))
        doc = DOCS["431"]
        for detail in (passage.id, passage.edition, passage.url, passage.locator,
                       passage.excerpt, passage.gloss, doc.url, doc.claims["!" + origin]):
            self.assertIn(detail, guide)
        for grant in (CHILD, GOD, IDENTITY, "!" + origin):
            self.assertIn(grant, guide)
            self.assertEqual(doc.claims[grant], "Cyril II, union and birth")
        self.assertNotIn(TITLE, doc.claims)
        known = dialogue.close(("431",))
        self.assertEqual(dialogue.status(known, TITLE), "supported")
        self.assertEqual(dialogue.status(known, origin), "opposed")

    def test_reduction_and_controls(self):
        blocks = re.findall(r"^```text\n(.*?)^```$", self.guide(), re.M | re.S)
        self.assertEqual(len(blocks), 3)
        original = (ROOT / "sources/10-premises/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        reduced = [original[n - 1] for n in (3, 4, 8, 9, 10, 11)]
        self.assertEqual([line.partition("#")[0].strip() for line in blocks[0].splitlines()],
                         reduced)

        for mask in range(8):
            session = dialogue.Session()
            for i, move in enumerate(reduced):
                if i >= 3 or mask & (1 << i):
                    session.turn(move)
            self.assertEqual([row[2:4] for row in session.samples[-3:]], [
                (TITLE, "open"), (TITLE, "open"),
                (TITLE, "supported" if mask == 7 else "open")], mask)

        pair = {BIRTH, GOD}
        for block, left, right, common in (
            (blocks[0], {CHILD}, {GOD, IDENTITY}, set()),
            (blocks[1], {BIRTH}, {GOD}, set()),
            (blocks[2], pair, pair, pair | {TITLE}),
        ):
            session = dialogue.Session()
            for line in block.splitlines():
                move, _, expected = line.partition("#")
                reply = session.turn(line)
                self.assertEqual(reply[0].removeprefix("BEFORE COMMITMENT  "),
                                 expected.strip() + "  " + move.split()[2], line)
            a, b, pool = [dialogue.close(*session.context(names))
                          for names in (("A",), ("B",), ("A", "B"))]
            self.assertEqual(a.keys(), left | common)
            self.assertEqual(b.keys(), right | common)
            self.assertEqual(a.keys() & b.keys(), common)
            self.assertEqual(pool.keys(), left | right | {BIRTH, TITLE})
            self.assertEqual([line.partition("#")[0].strip() for line in block.splitlines()[-3:]],
                             reduced[-3:])
            self.assertTrue(all(row[0] == () for row in session.samples))
