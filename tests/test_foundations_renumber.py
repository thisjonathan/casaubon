"""Replay private proofs with nonuniform shifts and a visible book."""
import re
import unittest

from casaubon.dialogue import Session, close
from casaubon.dialogue_diff import compare
from casaubon.registry import ROOT


TITLE = "theotokos(mary)"
ASK = "A ? " + TITLE
BIRTH = "born(child,mary,human)"
IDENTITY = "sameperson(child,word)"
DEITY = "god(word)"
PLAIN = ["A + " + p for p in (BIRTH, IDENTITY, DEITY)] + [ASK]
SHIFTED = ["B uses 431", PLAIN[0], "B + " + TITLE, *PLAIN[1:]]
SHARED = ["use 431", *SHIFTED[1:]]


def replay(lines):
    session = Session()
    for line in lines:
        reply = session.turn(line)
    return session.samples[-1], reply, close(*session.context(["A"]))


def project(proof, turns):
    # Only origins known to be A's actual grant occurrences get new names.
    return (proof.claim, turns.get(proof.origin, proof.origin),
            tuple(project(child, turns) for child in proof.premises))


class RenumberTests(unittest.TestCase):
    def test_interleaved_nested_proof(self):
        trees = []
        for lines, numbers in ((PLAIN, (1, 2, 3)), (SHIFTED, (2, 4, 5))):
            sample, reply, known = replay(lines)
            self.assertEqual(sample, ((), (BIRTH, IDENTITY, DEITY), TITLE,
                                      "supported", f"session line {len(lines)}, A"))
            self.assertEqual(set(known), {BIRTH, IDENTITY, DEITY, "born(word,mary,human)", TITLE})
            proof = known[TITLE]
            self.assertEqual(reply, ["SUPPORTED  " + TITLE, *proof.lines(1)])
            birth, god = proof.premises
            self.assertTrue(proof.origin.startswith("title · "))
            self.assertTrue(birth.origin.startswith("birth · "))
            identity, child = birth.premises
            self.assertEqual([p.claim for p in (identity, child, god)], [IDENTITY, BIRTH, DEITY])
            turns = {f"A, turn {n}": ("A", i) for i, n in enumerate(numbers, 1)}
            self.assertEqual([p.origin for p in (child, identity, god)], list(turns))
            trees.append((proof, project(proof, turns)))
        self.assertNotEqual(trees[0][0], trees[1][0])
        self.assertEqual(trees[0][1], trees[1][1])
        self.assertEqual(compare(PLAIN, SHIFTED)[0]["changes"], [])

    def test_sharing_and_deletion_controls(self):
        # Same answer, different leaf supplier. A's numbered grants stay put.
        row, = compare(SHIFTED, SHARED)
        self.assertEqual(row["changes"], ["grounds"])
        self.assertEqual(row["left"]["local"], row["right"]["local"])
        sample, reply, _ = replay(SHARED)
        self.assertEqual((sample[0], sample[3]), (("431",), "supported"))
        self.assertEqual(sum(line.endswith("431 · Cyril II, union and birth")
                             for line in reply), 3)
        # B's assent is dispensable. Each of A's three grants is essential
        # for a difference in grounds alone at this particular question.
        left, right = ([lines[0], *PLAIN] for lines in (SHIFTED, SHARED))
        self.assertEqual(compare(left, right)[0]["changes"], ["grounds"])
        for i in (1, 2, 3):
            pair = [lines[:i] + lines[i + 1:] for lines in (left, right)]
            self.assertEqual([replay(lines)[0][3] for lines in pair], ["open", "supported"])
        private, shared = ([lines[0], ASK] for lines in (SHIFTED, SHARED))
        self.assertEqual(replay(private)[1], ["OPEN  " + TITLE])
        self.assertEqual(replay(shared)[0][3], "supported")
        self.assertEqual(compare(private, shared)[0]["changes"], ["verdict", "grounds"])
        self.assertEqual(replay([ASK])[1], replay(private)[1])

    def test_both_signs_and_repeated_occurrences(self):
        plain = ["A + " + TITLE, "A - " + TITLE, "A + " + TITLE, ASK]
        shifted = [plain[0], "B uses 431", plain[1], "B + " + TITLE, *plain[2:]]
        for lines, pos, neg in ((plain, 3, 2), (shifted, 5, 3)):
            sample, reply, _ = replay(lines)
            self.assertEqual(sample[3], "both")
            self.assertEqual(reply[1:], [f"  {TITLE}  ←  A, turn {pos}",
                                         f"  !{TITLE}  ←  A, turn {neg}"])
        self.assertEqual(compare(plain, shifted)[0]["changes"], [])

    def test_checked_example_and_guide(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        _, marker, body = module.read_text(encoding="utf-8").partition("module Renumber where")
        self.assertTrue(marker, "missing proof of renumbering")
        article = guide.read_text(encoding="utf-8")
        for name in ("project", "invariant", "sameVerdict", "example", "sharing"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[Renumber.{name}](../../agda/Conversation.agda)", article)
        section = article.partition("## Does a new turn number change the proof?")[2]
        blocks = re.findall(r"```text\n(.*?)\n```", section.partition("\n## ")[0], re.S)
        self.assertEqual([block.splitlines() for block in blocks], [PLAIN, SHIFTED])
