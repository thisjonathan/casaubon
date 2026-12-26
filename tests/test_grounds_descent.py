"""Pair projections, majority, and three readings of procession."""
from itertools import combinations, product
import re
import unittest

from casaubon import dialogue
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


ROWS = set(product((0, 1), repeat=3))
PAIRS = tuple(combinations(range(3), 2))
CREATED = "created(spirit)"
SON = "proceeds(spirit,word)"
ALONE = "soleorigin(spirit,father)"


def project(row, pair):
    return tuple(row[i] for i in pair)


def projections(policy):
    return {p: {project(r, p) for r in policy} for p in PAIRS}


def passing(tables):
    return {r for r in ROWS if all(project(r, p) in tables[p] for p in PAIRS)}


class DescentTests(unittest.TestCase):
    def test_all_three_bit_policies(self):
        exact = 0
        for size in range(9):
            for rows in combinations(sorted(ROWS), size):
                policy = set(rows)
                # Repeating a row always returns that row.
                votes = {tuple(sorted(column)[1] for column in zip(*three))
                         for three in combinations(rows, 3)}
                self.assertEqual(passing(projections(policy)) == policy, votes <= policy, rows)
                exact += votes <= policy
        self.assertEqual(exact, 166)

    def test_only_pairs_in_passing_targets_need_lifts(self):
        uniform = {(0, 0, 0), (1, 1, 1)}
        tables = projections(uniform)
        tables[0, 1] = set(product((0, 1), repeat=2))
        self.assertNotIn((0, 1), projections(uniform)[0, 1])
        self.assertEqual(passing(tables), uniform)
        # Drop one more equality. Now a passing target lacks a lift.
        tables[0, 2] = tables[0, 1]
        self.assertIn((0, 1, 1), passing(tables) - uniform)

    def test_corroboration(self):
        john = set(DOCS["John1526"].claims)
        creed = set(DOCS["381"].claims)
        gregory = john | {"!" + CREATED}
        self.assertEqual(john, {"proceeds(spirit,father)"})
        self.assertIn("coworship(spirit)", creed)
        ties = []
        for grants in (john, creed, gregory, creed | set(DOCS["382"].claims)):
            options = {"0": grants, "1": grants | {ALONE}}
            a, b = (assess(q, options).verdicts for q in (CREATED, SON))
            self.assertEqual(b, {"0": "open", "1": "opposed"})
            self.assertEqual(a["0"], a["1"])
            ties.append({int(k) for k in options if a[k] == b[k]})
        self.assertEqual(ties, [{0}, {0}, {1}, {1}])
        target, = product(*ties[:3])
        policy = {(j, c, g) for j, c, g in ROWS if not g or j or c}
        self.assertEqual(projections(policy), projections(ROWS))
        self.assertEqual(passing(projections(policy)) - policy, {target})
        for pair, witness in zip(PAIRS, ((0, 0, 0), (0, 1, 1), (1, 0, 1))):
            self.assertIn(witness, policy)
            self.assertEqual(project(witness, pair), project(target, pair))
        # Requiring John specifically makes the obstruction visible on JG.
        fixed = {(j, c, g) for j, c, g in ROWS if not g or j}
        self.assertIn((0, 1), projections(policy)[0, 2])
        self.assertNotIn((0, 1), projections(fixed)[0, 2])
        self.assertEqual(passing(projections(fixed)), fixed)
        self.assertNotIn(target, passing(projections(fixed)))
        self.assertEqual(policy & set(product(ties[0], ties[3], ties[2])), {(0, 1, 1)})

    def test_published_example(self):
        guide = (ROOT / "docs/research/observations.md").read_text(encoding="utf-8")
        section = guide.partition("## Can Gregory stand alone?")[2].partition("\n## ")[0]
        self.assertIn("Descent.Policy", section)
        proof = (ROOT / "agda/Interpretations.agda").read_text(encoding="utf-8")
        self.assertIn("module Descent where", proof)
        for name in ("necessary", "sufficient", "conditions", "assemble", "everyPair", "noJoint"):
            self.assertIn("    " + name + " :", proof.partition("module Descent where")[2])
            self.assertIn(f"`{name}`", section)
        blocks = re.findall(r"```dialogue\n(.*?)\n```", section, re.S)
        self.assertEqual(len(blocks), 2)
        original, reduced = [b.splitlines() for b in blocks]
        self.assertEqual(reduced, [m for m in original if m != "C ? " + CREATED])
        for moves in (original, reduced):
            samples = dialogue.run(moves, quiet=True).samples
            expected = [(("381",), local, q, answer)
                        for local, verdict in [((), "open"), ((ALONE,), "opposed")]
                        for q, answer in [(CREATED, "open"), (SON, verdict)]
                        if moves == original or q == SON]
            self.assertEqual([s[:4] for s in samples if s[2] in (CREATED, SON)], expected)
