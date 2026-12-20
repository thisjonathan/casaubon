"""Recompute the decision costs and replay an explicit tree on every claim."""
from functools import cache
from itertools import combinations
from math import inf
import unittest

from casaubon import dialogue
from casaubon.readings import reading_table
from casaubon.registry import ROOT


KEYS = tuple(dialogue.DOCS)
RESEARCH = ROOT / "docs/research"


def optimal(rows):
    """Return minimax depth and all optimal first keys. Ties can be insoluble."""
    @cache
    def solve(state):
        if len(state) == 1:
            return 0, set()
        costs = {}
        for key in KEYS:
            branches = {}
            for claim in state:
                branches.setdefault(rows[claim][key], set()).add(claim)
            if len(branches) > 1:
                costs[key] = 1 + max(solve(frozenset(b))[0] for b in branches.values())
        best = min(costs.values(), default=inf)
        return best, {k for k, cost in costs.items() if cost == best < inf}

    return solve(frozenset(rows))


def fixed(pairs, bound):
    """Each bit represents one required distinction. Finish the winning size."""
    masks = {k: sum(1 << i for i, (a, b) in enumerate(pairs) if a[k] != b[k])
             for k in KEYS}
    full = (1 << len(pairs)) - 1
    checked = 0
    for size in range(bound + 1):
        winners = set()
        for group in combinations(KEYS, size):
            checked += 1
            mask = 0
            for key in group:
                mask |= masks[key]
            if mask == full:
                winners.add(frozenset(group))
        if winners:
            return winners, checked
    return set(), checked


class MinimalQuestionsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.phrases = {
            phrase: {r["claim"]: {c["document"]: c["verdict"] for c in r["cells"]}
                     for r in reading_table(phrase, KEYS)["rows"]}
            for phrase in dialogue.PHRASES
        }
        cls.rows = {c: v for group in cls.phrases.values() for c, v in group.items()}

    def test_known_phrase_and_published_table(self):
        self.assertEqual((len(KEYS), len(self.phrases)), (22, 7))
        lines = []
        pairs = []
        for phrase, group in self.phrases.items():
            local = list(combinations(group.values(), 2))
            pairs.extend(local)
            depth, roots = optimal(group)
            winners, checked = fixed(local, 1)
            self.assertEqual((depth, checked), (1, 23))
            self.assertEqual(winners, {frozenset([k]) for k in roots})
            keys = ", ".join(k for k in KEYS if k in roots)
            lines.append(f"| {phrase} | {depth} | {len(next(iter(winners)))} | {keys} |")
        self.assertEqual(len(pairs), 11)
        self.assertEqual(fixed(pairs, 2),
                         ({frozenset(("553", k)) for k in ("681", "2014")}, 254))
        path = RESEARCH / "minimal-questions.md"
        self.assertTrue(path.is_file(), path)
        paper = path.read_text(encoding="utf-8")
        self.assertEqual([s for s in paper.splitlines() if s.startswith("| ")][2:], lines)
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_minimal_questions", paper)
        self.assertIn("](minimal-questions.md) | One question for a known phrase. "
                      "For a hidden claim, three adaptive questions or five fixed. "
                      "| [Exhaustive check](../../tests/test_inquiry_minimal_questions.py)",
                      (RESEARCH / "README.md").read_text(encoding="utf-8"))

    def test_hidden_claim_and_label_collision(self):
        self.assertEqual(sum(map(len, self.phrases.values())), 16)
        self.assertEqual(self.phrases["one nature"], self.phrases["one incarnate nature"])
        self.assertEqual(len(self.rows), 13)
        self.assertEqual({a for row in self.rows.values() for a in row.values()},
                         {"open", "opposed", "supported"})
        self.assertEqual(optimal(self.rows), (3, {"553", "2014"}))
        pairs = list(combinations(self.rows.values(), 2))
        winners, checked = fixed(pairs, 5)
        self.assertEqual((len(pairs), len(winners), checked), (78, 8, 35443))
        self.assertIn(frozenset(("362", "Tert25", "553", "681", "2014")), winners)

        # Independent upper bound. Each prefix prescribes its next question.
        ask = {(): "553", ("open",): "681", ("open", "open"): "2014",
               ("opposed",): "362", ("opposed", "open"): "2014",
               ("opposed", "opposed"): "Tert25", ("supported",): "362",
               ("supported", "open"): "2014", ("supported", "supported"): "Tert25"}
        leaves = {}
        for claim, row in self.rows.items():
            path = ()
            while path in ask:
                path += (row[ask[path]],)
            self.assertNotIn(path, leaves)
            leaves[path] = claim
        self.assertEqual(max(map(len, leaves)), 3)
        self.assertEqual(leaves["supported", "supported", "open"], "count(hypostases,three)")

        # Independent fixed lower bound. Three forced keys, then no common fourth.
        def separates(a, b):
            return {k for k in KEYS if self.rows[a][k] != self.rows[b][k]}

        self.assertEqual(separates("count(essences,one)", "count(hypostases,three)"), {"Tert25"})
        self.assertEqual(separates("count(naturalwills,one)", "count(personalwills,two)"), {"681"})
        self.assertEqual(separates("count(personalwills,one)", "count(personalwills,two)"), {"2014"})
        extra = [separates("count(hypostases,one)", "count(hypostases,three)"),
                 separates("count(personalwills,one)", "united"),
                 separates("count(hypostases,three)", "suffered(word,human)")]
        self.assertTrue(set.union(*extra).isdisjoint({"Tert25", "681", "2014"}))
        self.assertEqual(extra[0] & extra[1], {"553"})
        self.assertNotIn("553", extra[2])

    def test_withholding_the_essence_count(self):
        self.assertEqual(set(dialogue.DOCS["Tert25"].claims), {"count(essences,one)"})
        empty = dialogue.close()
        trial = {c: dict(row, Tert25=dialogue.status(empty, c)) for c, row in self.rows.items()}
        self.assertEqual(optimal(trial), (inf, set()))
        self.assertEqual({frozenset((a, b)) for a, b in combinations(trial, 2)
                          if trial[a] == trial[b]}, {
            frozenset(("count(essences,one)", "count(hypostases,three)")),
            frozenset(("count(essences,three)", "count(hypostases,one)")),
        })
        for group in self.phrases.values():
            self.assertEqual(optimal({c: trial[c] for c in group})[0], 1)
