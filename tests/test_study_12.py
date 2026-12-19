"""Check the Gregory study's passage, signed judgments and proof origins."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/12-gregory.md"
MAXIM = "requires(intellect)"
MIND = "mind(word)"
HEALED = "healed(intellect)"


class GregoryStudyTests(unittest.TestCase):
    def guide(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        return GUIDE.read_text(encoding="utf-8")

    def test_maxim_and_wider_letter(self):
        guide = self.guide()
        passage = next(p for p in catalog.load() if p.id == "gregory-healing")
        self.assertEqual(passage.document, "Gregory101")
        self.assertEqual(passage.grants, (MAXIM,))
        letter = DOCS[passage.document]
        self.assertEqual(letter.claims[MAXIM], letter.claims[MIND])
        for detail in (passage.id, passage.excerpt, passage.gloss, passage.locator,
                       passage.edition, passage.url, letter.url, letter.claims[MIND]):
            self.assertIn(detail, guide)
        self.assertTrue(letter.claims.keys().isdisjoint({"!" + MIND, HEALED, "!" + HEALED}))
        self.assertEqual(dialogue.close(local={MAXIM: "trial"}).keys(), {MAXIM})

    def test_direct_denial_and_available_objection(self):
        guide = self.guide()
        note = "../laws/Healing.md"
        self.assertIn(f"]({note})", guide)
        self.assertTrue((GUIDE.parent / note).is_file())
        trial = re.search(r"^```\n(Reader \+ .*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(trial)
        session = dialogue.Session()
        answers, checks = [], []
        for line in trial[1].splitlines():
            reply = session.turn(line)
            if " ? " in line:
                docs, grants, claim, verdict, _ = session.samples[-1]
                self.assertEqual(docs, ())
                answers.append((grants, claim, verdict))
                if claim == HEALED:
                    known = dialogue.close(*session.context(("Reader",)))
                    self.assertFalse(known["!" + HEALED].premises)
            if " by " in line:
                checks.append(reply[0])
        self.assertEqual(checks, ["APPLIES  healing"])
        direct = (MAXIM, HEALED, "!" + HEALED)
        both = direct + ("!" + MIND,)
        self.assertEqual(answers, [
            (direct, HEALED, "both"), (direct, MIND, "open"),
            (both, HEALED, "both"), (both, MIND, "opposed"),
        ])
        self.assertEqual(session.snapshot().depth, 0)
        self.assertEqual(tuple(session.context(("Reader",))[1]), (MAXIM, HEALED))

    def test_signed_trials(self):
        blocks = re.findall(r"^```text\n(.*?)^```$", self.guide(), re.M | re.S)
        self.assertEqual(len(blocks), 2)
        original = (ROOT / "sources/12-gregory/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        self.assertEqual([line.partition("#")[0].strip() for line in blocks[0].splitlines()],
                         original[2:13] + original[14:17])
        for block, expected in zip(blocks, (
            [(MAXIM, "open"), (HEALED, "open"), (MIND, "open"),
             ("!" + MIND, "open"), (HEALED, "both"), ("!" + HEALED, "both"),
             (HEALED, "both"), ("created(word)", "open"), (HEALED, "supported"),
             (MIND, "supported"), (HEALED, "open")],
            [("!" + MIND, "opposed"), (MIND, "both"), (MIND, "both"),
             (HEALED, "opposed"), ("!" + HEALED, "supported"), ("created(word)", "open"),
             (MIND, "supported"), (HEALED, "open")],
        ), strict=True):
            session = dialogue.Session()
            for line in block.splitlines():
                move, _, comment = line.partition("#")
                reply = session.turn(line)
                if comment:
                    self.assertEqual(reply[0].removeprefix("BEFORE COMMITMENT  "),
                                     comment.strip(), move)
                if move.strip().endswith("- mind(word)"):
                    known = dialogue.close(*session.context((move.split()[0],)))
                    self.assertEqual([p.claim for p in known["!" + HEALED].premises],
                                     [MAXIM, "!" + MIND])
                    self.assertFalse(known["!" + MIND].premises)
            self.assertEqual([row[2:4] for row in session.samples], expected)
            self.assertEqual(session.snapshot().depth, 0)
            letter = dialogue.close(*session.context(("Author",)))
            self.assertEqual(letter[MIND].origin, "Gregory101 · " + DOCS["Gregory101"].claims[MIND])
            self.assertFalse(letter[MIND].premises)
