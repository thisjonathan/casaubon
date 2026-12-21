"""Compare case 10 transcripts with independent rank bounds on pooled answers."""

import unittest
from itertools import combinations

from casaubon import dialogue
from casaubon.registry import ROOT


STUDY = ROOT / "docs/studies/10-premises.md"
MOVES = {
    "C": "+ born(child,mary,human)",
    "I": "+ sameperson(child,word)",
    "D": "+ god(word)",
    "W": "+ born(word,mary,human)",
    "N": "- theotokos(mary)",
}
VERDICTS = ("open", "supported", "opposed", "both")


def pooled(a, b):
    lines = ["use none", "A uses none", "B uses none"]
    for voice, grants in (("A", a), ("B", b)):
        lines.extend(f"{voice} {MOVES[key]}" for key in grants)
    return dialogue.run([*lines, "A&B ? theotokos(mary)"], quiet=True).samples[-1][3]


def exchange(a, b, signed):
    first = tuple(key in a.replace("W", "CI") for key in ("CIDN" if signed else "CID"))
    reply = ()
    if not all(first[:3]):
        reply += (all(x or key in b.replace("W", "CI")
                      for x, key in zip(first, "CID")),)
    if signed and not first[3]:
        reply += ("N" in b,)
    return first + reply


def read_answer(bits, signed):
    reply = iter(bits[4 if signed else 3:])
    positive = all(bits[:3]) or next(reply)
    negative = signed and (bits[3] or next(reply))
    return VERDICTS[positive + 2 * negative]


def rank(rows, verdict):
    """Eliminate over GF(2), with each indicator row packed into an integer."""
    pivots = {}
    for row in rows:
        mask = sum(1 << i for i, value in enumerate(row) if value == verdict)
        while mask:
            position = mask.bit_length()
            if position not in pivots:
                pivots[position] = mask
                break
            mask ^= pivots[position]
    return len(pivots)


class TitleProtocolTests(unittest.TestCase):
    def test_cost_and_leaves(self):
        states = ["".join(s) for n in range(6) for s in combinations(MOVES, n)]
        answers = {(a, b): pooled(a, b) for a in states for b in states}
        self.assertEqual(len(answers), 1024)
        self.assertTrue(STUDY.is_file())
        study = " ".join(STUDY.read_text(encoding="utf-8").split())
        for keys in ("CID", "CIDW", "CIDN", "CIDWN"):
            with self.subTest(keys=keys):
                signed = "N" in keys
                domain = [s for s in states if set(s) <= set(keys)]
                rows = [tuple(answers[a, b] for b in domain) for a in domain]
                profiles = (len(set(rows)), len(set(zip(*rows))))
                self.assertEqual(profiles, (16, 16) if signed else (8, 8))
                simultaneous = sum((size - 1).bit_length() for size in profiles)
                ranks = tuple(rank(rows, v) for v in VERDICTS)
                self.assertEqual(ranks, (7, 8, 14, 16) if signed else (7, 8, 0, 0))
                leaves = set()
                for a in domain:
                    for b in domain:
                        bits = exchange(a, b, signed)
                        self.assertEqual(read_answer(bits, signed), answers[a, b], (a, b))
                        leaves.add(bits)
                self.assertFalse(any(bits[:i] in leaves for bits in leaves
                                     for i in range(len(bits))))
                self.assertEqual(len(leaves), sum(ranks))
                depth = max(map(len, leaves))
                self.assertEqual(depth, (sum(ranks) - 1).bit_length())
                self.assertEqual(simultaneous - depth, 2)

                regime = "With N" if signed else "Without N"
                result = (f"{regime}, {simultaneous} simultaneous bits fall to "
                          f"{depth} interactive bits with {len(leaves)} leaves.")
                self.assertIn(result, study, result)

    def test_omitting_the_last_reply_confuses_distinct_answers(self):
        # Same private input at A. Even knowing it cannot repair a lost bit.
        for signed, other, verdict in ((False, "ID", "supported"), (True, "N", "opposed")):
            first = exchange("C", "", signed)
            second = exchange("C", other, signed)
            self.assertEqual(first[:-1], second[:-1])
            self.assertNotEqual(first, second)
            self.assertEqual((pooled("C", ""), pooled("C", other)), ("open", verdict))
