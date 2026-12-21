"""Independent finite closures for the typed extension in Interpretations."""
from pathlib import Path
import unittest

from casaubon.dialogue import DOCS, RULES, Session, flip, status


ROOT = Path(__file__).resolve().parents[1]
N1, N2 = "count(naturalwills,one)", "count(naturalwills,two)"
P1, P2 = "count(personalwills,one)", "count(personalwills,two)"


def consequences(grants, rules):
    known = set(grants)
    while True:
        added = {head for body, head in rules if known.issuperset(body)} - known
        if not added:
            return known
        known.update(added)


class ConservativeTests(unittest.TestCase):
    def test_old_signs_and_bridge(self):
        old = {N1, N2, flip(N1), flip(N2)}
        fresh = {P1, P2, flip(P1), flip(P2)}
        self.assertEqual(old & DOCS["681"].claims.keys(), {N2})
        self.assertEqual(fresh & DOCS["2014"].claims.keys(), {P1})
        rules = [(RULES[key].premises, RULES[key].conclusion) for key in
                 ("naturalwillsTwoExcludesOne", "personalwillsOneExcludesTwo")]
        self.assertEqual(rules, [((N2,), flip(N1)), ((P1,), flip(P2))])
        guarded = rules + [((P1, N2), flip(N1))]
        bridge = guarded + [((P1,), N1)]
        atoms = sorted(old | fresh)
        changed = 0
        for mask in range(1 << len(atoms)):
            grants = {p for i, p in enumerate(atoms) if mask & (1 << i)}
            before = consequences(grants & old, rules[:1])
            self.assertEqual(consequences(grants, guarded) & old, before)
            extra = (consequences(grants, bridge) & old) - before
            self.assertEqual(extra, {N1} if P1 in grants and N1 not in grants else set())
            changed += bool(extra)
        self.assertEqual(changed, 64)
        self.assertEqual(status(consequences({N2, P1}, guarded), N1), "opposed")
        self.assertEqual(status(consequences({N2, P1}, bridge), N1), "both")

    def test_extension_and_replay(self):
        module = ROOT / "agda/Interpretations.agda"
        self.assertTrue(module.is_file(), "missing old-head inversion proof")
        self.assertIn("import Interpretations", (ROOT / "agda/All.agda").read_text().splitlines())
        proof = module.read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        self.assertIn("../../agda/Interpretations.agda", guide)
        for name in ("oldGrant", "oldRule", "reflect", "conservative", "noRetraction",
                     "failsReflection"):
            self.assertRegex(proof, rf"(?m)^ +{name} :")
            self.assertIn(f"`{name}`", guide)
        original = (ROOT / "sources/07-wills/dialogue.txt").read_text().splitlines()
        reduced = [original[i - 1] for i in (2, 3, 4, 5, 10, 11, 13, 14)]
        self.assertIn("\n".join(reduced), guide)
        for moves in (original, reduced):
            session = Session()
            answers = []
            for move in moves:
                reply = session.turn(move)
                if move.endswith("? one will"):
                    answers.append(reply[0].split()[0])
            self.assertEqual(answers, ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
            self.assertEqual(session.books, ("681",))
            self.assertEqual(session.voices["A"].books, ())
            self.assertEqual(session.voices["B"].books, ("2014",))
