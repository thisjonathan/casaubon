"""Check the gluing argument and its Latin application in the observations study."""
from itertools import combinations, product
import re
import unittest

from casaubon import dialogue
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT
from casaubon.theory import compatible


PATH = ((0, 1), (1, 2))
LATIN = ("a", "aq", "q")
UNIFORM = {(0, 0), (1, 1)}


def project(assignments, scope):
    return {tuple(row[k] for k in scope) for row in map(dict, assignments)}


def join(scopes, tables):
    return compatible([[dict(zip(scope, row)) for row in table]
                       for scope, table in zip(scopes, tables)])


def prune(scopes, tables, edges):
    """Test every neighbour against the previous round, even on empty overlaps."""
    tables = list(tables)
    for _ in range(1 + sum(map(len, tables))):
        after = [set(table) for table in tables]
        for i, j in edges:
            shared = sorted(set(scopes[i]) & set(scopes[j]))
            for source, target in ((i, j), (j, i)):
                left = [scopes[source].index(k) for k in shared]
                right = [scopes[target].index(k) for k in shared]
                allowed = {tuple(r[k] for k in right) for r in tables[target]}
                after[source] &= {r for r in tables[source]
                                  if tuple(r[k] for k in left) in allowed}
        if after == tables:
            return after
        tables = after
    raise AssertionError("Deletion exceeded the initial number of rows")


def alternatives(scope):
    rows = list(product((0, 1), repeat=len(scope)))
    return [set(group) for n in range(len(rows) + 1) for group in combinations(rows, n)]


class DescentTests(unittest.TestCase):
    def test_exact_projections(self):
        star = ((0, 1), (0, 2), (0, 3))
        for scopes, edges in [(LATIN, PATH), (("a", "a", "a", "b"), star)]:
            families = list(product(*map(alternatives, scopes)))
            self.assertEqual(len(families), 256)
            for tables in families:
                solutions = join(scopes, tables)
                expected = [project(solutions, s) for s in scopes]
                self.assertEqual(prune(scopes, tables, edges), expected, tables)

    def test_disconnected_occurrences(self):
        scopes = ("ab", "bc", "ac")
        equal = {(0, 0), (1, 1)}
        tables = [equal, equal, {(0, 1), (1, 0)}]
        self.assertEqual(prune(scopes, tables, PATH), tables)
        self.assertEqual(prune(scopes, tables, (*PATH, (0, 2))), tables)
        self.assertFalse(join(scopes, tables))

    def test_support_requires_a_single_row_on_the_overlap(self):
        scopes = ("ab", "ab")
        tables = [{(0, 0), (1, 1)}, {(0, 1), (1, 0)}]
        for column in (0, 1):
            for table in tables:
                self.assertEqual({r[column] for r in table}, {0, 1})
        self.assertEqual(prune(scopes, tables, [(0, 1)]), [set(), set()])
        self.assertFalse(join(scopes, tables))

    def test_latin_choices(self):
        count = "count(principles,one)"
        joint = "jointorigin(spirit,father,word)"
        creed = set(DOCS["Quicumque"].claims)
        context = set(DOCS["Augustine5"].claims)
        self.assertEqual(context, {count, joint})
        self.assertEqual(creed, {"proceeds(spirit,father)", "proceeds(spirit,word)",
                                 "!created(spirit)"})
        ties = []
        for options, expected in [(({count}, context), "supported"),
                                  ((creed, creed | {joint}), "open")]:
            family = dict(zip(("0", "1"), options))
            first, second = (assess(q, family).verdicts for q in (count, joint))
            self.assertEqual(dict(first), {"0": expected, "1": expected})
            self.assertEqual(dict(second), {"0": "open", "1": "supported"})
            ties.append({(int(k),) for k in family if first[k] == second[k]})
        self.assertEqual(ties, [{(1,)}, {(0,)}])
        fixed_creed = [{(0,), (1,)}, UNIFORM, ties[1]]
        self.assertEqual(prune(LATIN, fixed_creed, PATH), [{(0,)}, {(0, 0)}, {(0,)}])
        tables = [ties[0], UNIFORM, ties[1]]
        for i, j in combinations(range(3), 2):
            self.assertTrue(join([LATIN[i], LATIN[j]], [tables[i], tables[j]]))
        for policy in alternatives("aq"):
            tables = [ties[0], policy, ties[1]]
            expected = {(1, 0)} & policy
            self.assertEqual(project(join(LATIN, tables), "aq"), expected)
            self.assertEqual(prune(LATIN, tables, PATH),
                             [ties[0], expected, ties[1]] if expected else [set()] * 3)


class ObservationsStudyTests(unittest.TestCase):
    def test_projection_argument_and_latin_witnesses(self):
        guide = (ROOT / "docs/research/observations.md").read_text(encoding="utf-8")
        section = guide.partition("## Which local choices extend?")[2].partition("\n## ")[0]
        self.assertIn(r"S_i = \pi_{X_i}(J)", section)
        proof = " ".join(section.partition("**Proof.**")[2].partition("\n\n")[0].split())
        self.assertIn("running intersection", proof)
        self.assertIn("unique edge", proof)
        self.assertIn("global assignment", proof)
        for policy in (UNIFORM, UNIFORM | {(1, 0)}):
            rows = join(LATIN, [{(1,)}, policy, {(0,)}])
            projections = ["{" + ", ".join("".join(map(str, r))
                                           for r in sorted(project(rows, s))) + "}"
                           for s in LATIN]
            self.assertIn("`" + " — ".join(projections) + "`", section)

        blocks = re.findall(r"```dialogue\n(.*?)\n```", section, re.S)
        self.assertEqual(len(blocks), 2)
        original, reduced = [block.splitlines() for block in blocks]
        self.assertEqual(original, ["A + count(principles,one)", *reduced])
        question = "A ? proceeds(spirit,word)"
        self.assertEqual(reduced, [question, "A + jointorigin(spirit,father,word)", question])
        for moves in (original, reduced):
            samples = dialogue.run(moves, quiet=True).samples
            self.assertEqual(len(samples), len(moves))
            self.assertEqual([sample[2:4] for move, sample in zip(moves, samples)
                              if move == question],
                             [("proceeds(spirit,word)", "open"),
                              ("proceeds(spirit,word)", "supported")])
