"""What can a single identification add to a reader's event judgments?"""
from itertools import product
from pathlib import Path
import unittest

from casaubon.dialogue import Session, close
from casaubon.registry import DOCS


ROOT = Path(__file__).resolve().parents[1]
IDENTITY = "sameperson(child,word)"
CHILD = "suffered(child,human)"
HUMAN = "suffered(word,human)"
DIVINE = "suffered(word,divine)"
CROSS = "crucified(word,human)"


class RespectTests(unittest.TestCase):
    def test_identity_extension(self):
        for template in ("born({},mary,{})", "suffered({},{})"):
            child = template.format("child", "human")
            human = template.format("word", "human")
            divine = template.format("word", "divine")
            signs = {human, divine, "!" + human, "!" + divine}
            choices = (child, template.format("child", "divine"), human, divine,
                       "!" + human, "!" + divine, CROSS)
            for mask in product((False, True), repeat=len(choices)):
                grants = {q for q, keep in zip(choices, mask) if keep}
                before = close(local=dict.fromkeys(grants, "trial"))
                after = close(local=dict.fromkeys(grants | {IDENTITY}, "trial"))
                expected = signs & grants
                if human == HUMAN and CROSS in grants:
                    expected.add(human)
                self.assertEqual(signs & before.keys(), expected, grants)
                if child in grants:
                    expected.add(human)
                self.assertEqual(signs & after.keys(), expected, grants)

    def test_letter_and_rival(self):
        grants = set(DOCS["431"].claims)
        self.assertTrue({IDENTITY, CHILD, "!" + DIVINE} <= grants)
        self.assertNotIn(HUMAN, grants)
        self.assertEqual(close(("431",))[HUMAN].origin.split()[0], "passion")
        without = grants - {IDENTITY}
        self.assertNotIn(HUMAN, close(local=dict.fromkeys(without, "trial")))
        # Replacing the birth alone cannot license attribution in §2.
        rival = (without - {"born(child,mary,human)"}) | {"born(word,mary,human)"}
        known = close(local=dict.fromkeys(rival, "trial"))
        self.assertIn("theotokos(mary)", known)
        self.assertTrue({HUMAN, "!" + HUMAN, DIVINE}.isdisjoint(known))
        self.assertIn("!" + DIVINE, known)
        with_leo = close(("Leo28",), dict.fromkeys(rival, "trial"))
        self.assertEqual(with_leo[HUMAN].origin.split()[0], "cross")

    def test_checked_law_and_trial(self):
        module = ROOT / "agda/Attribution.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition("module Respect where")[2]
        self.assertTrue(body, "missing Respect proof")
        article = guide.read_text(encoding="utf-8")
        for name in ("criterion", "divineLocal", "letter"):
            self.assertIn(f"  {name} :", body)
            self.assertIn(f"[Respect.{name}](../../agda/Attribution.agda)", article)
        section = article.partition("## Who suffered, and in what respect?")[2]
        trial, fence, _ = section.partition("```text\n")[2].partition("```")
        self.assertTrue(fence)
        session = Session()
        answers = []
        for line in trial.splitlines():
            session.turn(line)
            if " ? " in line:
                answers.append(session.samples[-1][2:4])
        self.assertEqual(answers, [(HUMAN, "open"), (HUMAN, "supported"),
                                   (DIVINE, "open"), (DIVINE, "opposed"),
                                   (DIVINE, "both")])
