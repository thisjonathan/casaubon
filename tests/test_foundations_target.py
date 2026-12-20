"""Check the Vincent comparison against every subset of the four adverbs and count."""
from itertools import combinations
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT

GUIDE = ROOT / "docs/research/observations.md"


def subsets(items):
    for size in range(len(items) + 1):
        for group in combinations(items, size):
            yield frozenset(group)


class VincentTests(unittest.TestCase):
    def test_guaranteed_distinctions(self):
        entries = {p.id: p for p in catalog.load()}
        pool = dict(f="!fusion", d="!divided", t="count(natures,two)",
                    c="!changed", s="!separated")
        self.assertEqual(set(entries["chalcedon-natures"].grants), set(pool.values()))
        base = set(DOCS["Vincent14"].claims)
        self.assertEqual(base, {"union", "!fusion", "!changed"})
        family = {str(i): base - omitted
                  for i, omitted in enumerate(subsets(("!fusion", "!changed")))}
        queries = [dialogue.elaborate("one nature", {"nature": sense})
                   for sense in ("union", "fusion", "number")]
        self.assertEqual(queries, ["united", "fusion", "count(natures,one)"])
        targets = {"U–F": (0, 1), "U–N": (0, 2), "F–N": (1, 2), "All three": (0, 1, 2)}
        winners = {name: set() for name in targets}
        for offer in subsets(pool):
            additions = {pool[key] for key in offer}
            trial = {key: grants | additions for key, grants in family.items()}
            columns = [assess(q, trial).verdicts for q in queries]
            rows = []
            for key, grants in trial.items():
                row = tuple(column[key] for column in columns)
                # Direct calculation for this vocabulary, independent of closure.
                self.assertEqual(row, (
                    "supported" if {"union", "!fusion", "!divided"} <= grants else "open",
                    "opposed" if "!fusion" in grants else "open",
                    "opposed" if "count(natures,two)" in grants else "open",
                ), (key, offer))
                rows.append(row)
            for name, indices in targets.items():
                if all(len({row[i] for i in indices}) == len(indices) for row in rows):
                    winners[name].add(offer)

        self.assertEqual(winners["All three"],
                         {frozenset("fd") | extra for extra in subsets("cs")})
        self.assertNotIn(frozenset("fs"), winners["All three"])
        self.assertNotIn(frozenset("fdt"), winners["F–N"])
        guide = GUIDE.read_text(encoding="utf-8")
        table = []
        for name, successes in winners.items():
            minima = [s for s in successes if not any(other < s for other in successes)]
            labels = sorted(("".join(k for k in pool if k in s) for s in minima),
                            key=lambda label: (len(label), label))
            table.append(f"| {name} | {', '.join(labels)} | {len(successes)} |")
        self.assertIn("\n".join(table), guide)
        self.assertEqual(dict(re.findall(r"^\| ([fdtcs]) \| [^|]+ \| `([^`]+)` \|$",
                                         guide, re.M)), pool)

    def test_count_erases_the_distinction(self):
        guide = GUIDE.read_text(encoding="utf-8")
        section = guide.partition("### Can the distinction disappear in one move?")[2]
        blocks = re.findall(r"```text\n(.*?)\n```", section.partition("\n## ")[0], re.S)
        self.assertEqual(len(blocks), 2)
        original, reduced = [[line.partition("#")[0].strip() for line in block.splitlines()]
                             for block in blocks]
        self.assertEqual(reduced, original[3:4] + original[5:])
        before_after = [("fusion", "opposed"), ("count(natures,one)", "open"),
                        ("fusion", "opposed"), ("count(natures,one)", "opposed")]
        for moves, prefix in ((original, [("united", "open"), ("united", "supported")]),
                              (reduced, [])):
            samples = dialogue.run(moves, quiet=True).samples
            self.assertEqual(len(samples), len(moves))
            self.assertEqual([sample[2:4] for move, sample in zip(moves, samples)
                              if move.startswith("T ? ")], prefix + before_after)
