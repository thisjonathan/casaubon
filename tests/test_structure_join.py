"""Check the coordinate bounds in the Marian pooling study."""

from itertools import combinations, product
import unittest

from casaubon.dialogue import close
from casaubon.registry import ROOT


TITLE = "theotokos(mary)"
GRANTS = {
    "C": "born(child,mary,human)",
    "I": "sameperson(child,word)",
    "D": "god(word)",
    "W": "born(word,mary,human)",
    "N": "!" + TITLE,
}


def maxima(states):
    return {s for s in states if not any(s < t for t in states)}


class JoinTests(unittest.TestCase):
    def test_four_element_chain(self):
        # All monotone bits, including both constants, are final segments.
        chain = range(4)
        bits = [b for b in product((0, 1), repeat=4) if tuple(sorted(b)) == b]
        self.assertEqual(len(bits), 5)
        for pair in product(bits, repeat=2):
            rows = {tuple(b[max(x, z)] for z in chain for b in pair) for x in chain}
            self.assertLess(len(rows), 4)
        self.assertEqual(len({tuple(x >= t for t in (1, 2, 3)) for x in chain}), 4)

    def test_marian_coordinates(self):
        inputs = [frozenset(a) for n in range(6) for a in combinations(GRANTS, n)]
        facts = {a: frozenset(close(local={GRANTS[i]: "trial" for i in a}))
                 for a in inputs}
        self.assertEqual(len(set(facts.values())), 28)
        # Each pair needs its own atomic question, even with every partner available.
        for base, key in (("W", "C"), ("W", "I"), ("", "N")):
            a, b = frozenset(base), frozenset(base + key)
            differences = set().union(*(facts[a | x] ^ facts[b | x] for x in inputs))
            self.assertEqual(differences, {GRANTS[key]})

        def state(a):
            return frozenset(i for i, literal in GRANTS.items() if literal in facts[a])

        states = {state(a) for a in inputs}
        self.assertEqual(len(states), 28)
        covers = {s: {t for t in states if s < t and not any(s < u < t for u in states)}
                  for s in states}
        mandatory = {s for s in states if len(covers[s]) == 1}
        self.assertEqual(len(mandatory), 6)
        self.assertIn(frozenset("CDWN"), covers[frozenset("CDN")] & mandatory)
        self.assertIn(frozenset("CDN"), mandatory)

        # Read the proposed maximal zeros as data. Evaluate both signs independently.
        paper = ROOT / "docs/research/minimal-pool.md"
        self.assertTrue(paper.is_file())
        study = paper.read_text(encoding="utf-8")
        groups = []
        for label, required in (("Positive", set("WDN")), ("Negative", set("CI"))):
            prefix = label + " maximal zeros | "
            entries = [line.split("|")[2].split() for line in study.splitlines()
                       if line.startswith("| " + prefix)]
            self.assertEqual(len(entries), 1, prefix)
            group = {frozenset(word) for word in entries[0]}
            self.assertEqual(group, maxima({s for s in states if not required <= s}))
            groups.append(group)
        self.assertEqual(set.union(*groups), mandatory)

        def observe(s, family):
            return tuple(not any(s <= m for m in group) for group in family)

        cuts = [{m} for m in mandatory]
        self.assertEqual(len({observe(s, cuts) for s in states}), 28)
        for m in mandatory:
            others = [group for group in cuts if m not in group]
            upper, = covers[m]
            self.assertEqual(observe(m, others), observe(upper, others))
        for a, b in product(states, repeat=2):
            self.assertEqual(observe(state(a | b), cuts),
                             tuple(x or y for x, y in zip(observe(a, cuts), observe(b, cuts))))

        def rows(family):
            return {tuple(observe(state(a | x), family) for x in inputs) for a in inputs}

        self.assertEqual(len(rows(groups)), 28)
        for group in groups:
            self.assertLess(len(rows([group])), 28)
        for m in mandatory:
            reduced = [group - {m} for group in groups]
            self.assertLess(len(rows(reduced)), 28)
        for queries, expected in (((TITLE,), 16), ((TITLE, GRANTS["C"]), 20),
                                  ((TITLE, GRANTS["C"], GRANTS["I"]), 28)):
            profiles = {tuple(sign in facts[a | x] for x in inputs for q in queries
                              for sign in (q, "!" + q)) for a in inputs}
            self.assertEqual(len(profiles), expected)
