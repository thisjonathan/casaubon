"""Can the same report answer both kinds of comparison in succession?"""

import unittest
from itertools import combinations

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, status
from casaubon.registry import ROOT
from casaubon.standpoints import Reader

C, I = "born(child,mary,human)", "sameperson(child,word)"
D, W = "god(word)", "born(word,mary,human)"
T = "theotokos(mary)"


def indistinguishable(answers):
    """Refine equal answers by one operation until all remaining pairs persist."""
    same = {(a, b) for a in answers for b in answers if answers[a] == answers[b]}
    while True:
        step = {(a, b) for a, b in same if all(
            (a & x, b & x) in same and (a | x, b | x) in same for x in answers)}
        if step == same:
            return same
        same = step


class ContextTests(unittest.TestCase):
    def test_separate_questions_miss_a_mixed_context(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        closures = {s: Reader(s, RULES).closure() for s in states}
        answers = {s: status(c, T) for s, c in closures.items()}
        # Independent truth condition without consulting the rule table.
        for s in states:
            expected = D in s and (W in s or {C, I} <= s)
            self.assertEqual(answers[s], "supported" if expected else "open", s)

        pool = {s: tuple(answers[s | y] for y in states) for s in states}
        keep = {s: tuple(answers[s & x] for x in states) for s in states}
        short = frozenset({C, I})
        full = short | {W}
        self.assertEqual(closures[short], closures[full])
        self.assertEqual(pool[short], pool[full])
        self.assertEqual(keep[short], keep[full])

        # Divinity alone cannot detect any change in the route to birth.
        for query in (T, D):
            observed = {s: status(c, query) for s, c in closures.items()}
            rows = {s: tuple(observed[(s & x) | y] for x in states for y in states)
                    for s in states}
            same = indistinguishable(observed)
            self.assertEqual(same, {(a, b) for a in states for b in states
                                    if rows[a] == rows[b]})
            self.assertEqual(all((a, b) in same for a, b in combinations(states, 2)
                                 if closures[a] == closures[b]), query == D)
            self.assertEqual(len(set(rows.values())), 2 if query == D else 16)
            splits = {(s, g) for s in states for g in closures[s] - s
                      if g in inventory and rows[s] != rows[s | {g}]}
            self.assertEqual(splits, set() if query == D else {(short, W), (short | {D}, W)})

        table = []
        for label, s in (("CI", short), ("CIW", full)):
            results = [answers[s | {D}], answers[s & {W}], answers[(s & {W}) | {D}]]
            table.append("| " + " | ".join([label, *map(str.upper, results)]) + " |")
        self.assertEqual([answers[(s & {W}) | {D}] for s in (short, full)],
                         ["open", "supported"])
        paper = ROOT / "docs/research/minimal-pool.md"
        self.assertTrue(paper.is_file())
        self.assertIn("\n".join(table), paper.read_text(encoding="utf-8"))

    def test_full_mappings_and_an_independent_birth_route(self):
        cyril = frozenset(DOCS["431"].claims)
        self.assertTrue({C, I, D, "!originates(mary,divine)"} <= cyril)
        self.assertFalse({W, T} & cyril)
        trial = cyril | {W}
        self.assertEqual(set(close(["431"])), set(close(["431"], {W: "trial"})))
        for key, expected in (("1994", ["open", "supported"]),
                              ("451", ["supported", "supported"])):
            witness = Reader(DOCS[key].claims, RULES)
            common = [Reader(s, RULES).common(witness) for s in (cyril, trial)]
            self.assertEqual([status(r.closure(), T) for r in common], expected)
            for r in common:
                self.assertNotIn(T, r.grants)
                self.assertEqual(set(close(local=dict.fromkeys(r.grants, key))), r.closure())
            self.assertEqual([r.grants & {C, I, D, W} for r in common],
                             [{D}, {D, W}] if key == "1994" else [{C, I, D}] * 2)

        # Entering the title itself in Cyril bypasses the disputed birth step.
        declaration = Reader(DOCS["1994"].claims, RULES)
        for s in (cyril, trial):
            shared = Reader(s | {T}, RULES).common(declaration)
            self.assertIn(T, shared.grants)
            self.assertEqual(status(shared.closure(), T), "supported")
