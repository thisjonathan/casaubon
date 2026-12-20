"""Renaming a two-axis fragment, independently of the Agda recursion."""
from itertools import product
from pathlib import Path
import unittest

from casaubon.dialogue import RULES, Session, flip, status


ROOT = Path(__file__).resolve().parents[1]
N, P = "naturalwills", "personalwills"


def count(axis, number):
    return f"count({axis},{number})"


def exclusion(axis):
    rule = RULES[f"{axis}TwoExcludesOne"]
    return rule.premises, rule.conclusion


def close_trial(grants, rule):
    # The sole head is negative and cannot discharge the positive premise.
    body, head = rule
    return grants | ({head} if set(body) <= grants else set())


class RenameTests(unittest.TestCase):
    def test_swap_and_collapse(self):
        atoms = [count(x, n) for x, n in product((N, P), ("one", "two"))]
        questions = atoms + list(map(flip, atoms))
        swap = {q: q.replace(N, P) if N in q else q.replace(P, N) for q in questions}
        source, target = exclusion(N), exclusion(P)
        self.assertEqual(source, ((atoms[1],), flip(atoms[0])))
        self.assertEqual(target, (tuple(map(swap.get, source[0])), swap[source[1]]))
        observed = set()
        for mask in range(1 << len(questions)):
            grants = {q for i, q in enumerate(questions) if mask & (1 << i)}
            before = close_trial(grants, source)
            after = close_trial({swap[q] for q in grants}, target)
            self.assertEqual(after, {swap[q] for q in before})
            for q in questions:
                verdict = status(before, q)
                observed.add(verdict)
                self.assertEqual(status(after, swap[q]), verdict)
        self.assertEqual(observed, {"supported", "opposed", "open", "both"})

        # The two grants from the projected trial. Omitting the rule change
        # loses a denial even though the change of names is invertible.
        grants = {count(N, "two"), count(P, "one")}
        before = close_trial(grants, source)
        renamed = {swap[q] for q in grants}
        self.assertEqual(status(before, count(N, "one")), "opposed")
        self.assertEqual(status(before, count(P, "one")), "supported")
        self.assertEqual(status(close_trial(renamed, target), count(P, "one")), "opposed")
        self.assertEqual(status(close_trial(renamed, source), count(P, "one")), "open")
        merged = close_trial({q.replace(P, N) for q in grants}, source)
        for q in (count(N, "one"), flip(count(N, "one"))):
            self.assertEqual(status(merged, q), "both")

    def test_proof_and_case_reduction(self):
        module = ROOT / "agda/SignSymmetry.agda"
        self.assertTrue(module.is_file(), "missing typed transport proof")
        self.assertIn("import SignSymmetry", (ROOT / "agda/All.agda").read_text().splitlines())
        proof = module.read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/Fourfold.md").read_text(encoding="utf-8")
        self.assertIn("../../agda/SignSymmetry.agda", guide)
        for name in ("transport", "reflect", "preserveStatus", "reflectStatus",
                     "exchange", "coalesce", "merged", "failsReflection"):
            self.assertRegex(proof, rf"(?m)^ +{name} :")
            self.assertIn(f"`{name}`", guide)
        original = (ROOT / "sources/07-wills/dialogue.txt").read_text().splitlines()
        reduced = [line for line in original if line.endswith("? one will") or
                   " read will " in line or line in ("use 681", "B uses 2014")]
        self.assertEqual(len(reduced), 8)
        self.assertIn("\n".join(reduced), guide)
        for moves in (original, reduced):
            session = Session()
            answers = []
            for move in moves:
                reply = session.turn(move)
                if move.endswith("? one will"):
                    answers.append(reply[0].split()[0])
            self.assertEqual(answers, ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
