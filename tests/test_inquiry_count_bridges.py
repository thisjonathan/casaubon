"""Compare direct function search with bounds from splitting and merging classes."""
from itertools import product
import unittest

from casaubon.dialogue import close, iter_history, status
from casaubon.registry import DOCS, ROOT


def partitions(n):
    # Remove only renamings of values, keeping every slot in place.
    for word in product(range(n), repeat=n):
        if tuple(dict.fromkeys(word)) == tuple(range(len(set(word)))):
            yield word


def possibilities(p, q, direction):
    """All sets of requirements met by individual total functions."""
    for values in product(sorted(set(q)), repeat=len(set(p))):
        met = {direction + str(i) for i, x in enumerate(p) if values[x] == q[i]}
        if set(values) == set(q):
            met.add(direction + "*")
        yield met


def subsets(items):
    return [frozenset(x for x, keep in zip(items, bits) if keep)
            for bits in product((False, True), repeat=len(items))]


def interval(p, requirements):
    a = len(set(p))
    forward = [x for i, x in enumerate(p) if f"F{i}" in requirements]
    reverse = {x for i, x in enumerate(p) if f"R{i}" in requirements}
    low = a if "R*" in requirements else max(1, len(reverse))
    high = a if "F*" in requirements else len(p) - len(forward) + len(set(forward))
    return set(range(low, high + 1))


def minimal(family):
    return {s for s in family if not any(t < s for t in family)}


class CountBridges(unittest.TestCase):
    def test_all_assignments(self):
        for n, size, expected in ((2, 2, 80), (3, 5, 618)):
            words = list(partitions(n))
            self.assertEqual(len(words), size)
            trials = subsets([d + x for d in "FR" for x in "*" + "012"[:n]])
            self.assertEqual(len(trials), 4 ** (n + 1))
            forcing = {}
            for p in words:
                joint = [(len(set(q)), f | r) for q in words
                         for f in possibilities(p, q, "F")
                         for r in possibilities(q, p, "R")]
                forcing[p] = set()
                for trial in trials:
                    counts = {b for b, met in joint if trial <= met}
                    self.assertEqual(counts, interval(p, trial), (p, trial))
                    if counts == {len(set(p))}:
                        forcing[p].add(trial)
            self.assertEqual(sum(map(len, forcing.values())), expected)
            for a in range(1, n + 1):
                common = set.intersection(*(sets for p, sets in forcing.items()
                                            if len(set(p)) == a))
                def choices(d, needed):
                    if not needed:
                        return [frozenset()]
                    return [frozenset([d + "*"]), frozenset(d + str(i) for i in range(n))]

                self.assertEqual(minimal(common),
                                 {f | r for f in choices("F", a < n)
                                  for r in choices("R", a > 1)})
            if n == 3:
                self.assertEqual(minimal(forcing[0, 0, 1]),
                                 {frozenset((f + " " + r).split())
                                  for f in ("F*", "F0 F1")
                                  for r in ("R*", "R0 R2", "R1 R2")})

    def test_onto_does_not_preserve_origins(self):
        p, q = (0, 0, 1), (0, 1, 0)
        for source, target in ((p, q), (q, p)):
            maps = list(possibilities(source, target, "F"))
            self.assertEqual(sum("F*" in met for met in maps), 2)
            self.assertFalse(any({"F0", "F1", "F2"} <= met for met in maps))

    def test_witness_and_omissions(self):
        lines = (ROOT / "sources/07-wills/dialogue.txt").read_text().splitlines()
        for script, indices in ((lines, (3, 5, 11, 14)),
                                ([lines[i-1] for i in (2, 3, 4, 5, 10, 11, 13, 14)],
                                 (2, 4, 6, 8))):
            replies = {m.line: m.reply[0].split()[0] for m in iter_history(script)}
            self.assertEqual([replies[i] for i in indices],
                             ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
        claims = DOCS["681"].claims
        self.assertIn("count(subjects,one)", claims)
        for axis in ("naturalwills", "operations"):
            two = f"count({axis},two)"
            one = f"count({axis},one)"
            self.assertIn(two, claims)
            self.assertEqual(status(close(["681"]), one), "opposed")
            trial = close(local={k: v for k, v in claims.items() if k != two})
            self.assertEqual([status(trial, q) for q in (one, two)], ["open", "open"])

    def test_published_intervals(self):
        directory = ROOT / "docs/research"
        paper = directory / "count-bridges.md"
        self.assertTrue(paper.is_file(), str(paper))
        index = (directory / "README.md").read_text(encoding="utf-8")
        self.assertTrue(any("](count-bridges.md)" in line and
                            "](../../tests/test_inquiry_count_bridges.py)" in line
                            for line in index.splitlines()))
        rows = []
        p = (0, 0, 1)
        for f, r in (("–", "–"), ("01", "–"), ("–", "02"), ("01", "02"),
                     ("*", "*"), ("02", "01")):
            wanted = {d + i for d, mask in zip("FR", (f, r)) for i in mask if i != "–"}
            targets = [q for q in partitions(3)
                       if any(wanted <= x | y for x in possibilities(p, q, "F")
                              for y in possibilities(q, p, "R"))]
            counts = ", ".join(map(str, sorted({len(set(q)) for q in targets})))
            rows.append(f"| {f} | {r} | {counts} | {len(targets)} |")
        self.assertEqual([line for line in paper.read_text(encoding="utf-8").splitlines()
                          if line.startswith("| ") and line.split()[1] in {"–", "01", "02", "*"}],
                         rows)
