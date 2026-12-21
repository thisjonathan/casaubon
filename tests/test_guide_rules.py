"""Replay the two routes to suffering and the attempted reverse transfer."""
import re
import unittest

from casaubon.dialogue import Session, close
from casaubon.registry import ROOT


class RulesGuideTests(unittest.TestCase):
    def test_identity_and_direction(self):
        guide = ROOT / "docs/rules/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        trials = [block for block in re.findall(r"```text\n(.*?)```", text, re.S)
                  if "Leo28" in block and "431" in block]
        self.assertTrue(trials, "Missing comparison of Cyril and Leo with identity granted")
        session = Session()
        answers = {}
        for line in trials[0].splitlines():
            move, _, expected = line.partition("#")
            session.turn(move)
            if "?" in move:
                docs, local, claim, verdict, _ = session.samples[-1]
                self.assertEqual(expected.strip(), verdict.upper(), move)
                answers[docs, local, claim] = verdict

        identity = "sameperson(child,word)"
        child = "suffered(child,human)"
        word = "suffered(word,human)"
        cyril = ("431",)
        leo = ("Leo28",)
        self.assertEqual(answers[cyril, (), word], "supported")
        self.assertEqual(answers[cyril, (), "crucified(word,human)"], "open")
        self.assertEqual(answers[leo, (identity,), word], "supported")
        self.assertEqual(answers[leo, (identity,), child], "open")

        for docs, local, rule, premises in (
            (cyril, {}, "passion", (identity, child)),
            (leo, {identity: "trial"}, "cross", ("crucified(word,human)",)),
        ):
            proof = close(docs, local)[word]
            self.assertEqual(proof.origin.split()[0], rule)
            self.assertEqual(tuple(p.claim for p in proof.premises), premises)
