"""Compare complete dialogue rows and columns with an explicit private code."""

import unittest
from collections import Counter
from itertools import combinations, product

from casaubon.dialogue import run
from casaubon.registry import ROOT


RESEARCH = ROOT / "docs/research"
MOVES = {
    "C": "+ born(child,mary,human)",
    "I": "+ sameperson(child,word)",
    "D": "+ god(word)",
    "W": "+ born(word,mary,human)",
    "N": "- theotokos(mary)",
}
VERDICTS = ("open", "supported", "opposed", "both")


def pool(a, b):
    lines = ["use none", "A uses none", "B uses none"]
    for voice, grants in zip("AB", (a, b)):
        lines.extend(f"{voice} {MOVES[key]}" for key in grants)
    lines.append("A&B ? theotokos(mary)")
    return run(lines, quiet=True).samples[-1][3]


def message(grants):
    return frozenset(grants.replace("W", "CI"))


def decode(a, b):
    union = a | b
    return VERDICTS[(set("CID") <= union) + 2 * ("N" in union)]


class MinimalPoolTests(unittest.TestCase):
    def test_complete_tables_and_separating_completions(self):
        rows = [
            "| Inputs | States each | Pairs | Messages each | OPEN | SUPPORTED | OPPOSED | BOTH |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for keys, size, totals in (
            ("CID", 8, (37, 27, 0, 0)),
            ("CIDN", 16, (37, 27, 111, 81)),
            ("CIDW", 8, (85, 171, 0, 0)),
            ("CIDWN", 16, (85, 171, 255, 513)),
        ):
            states = ["".join(s) for k in range(len(keys) + 1)
                      for s in combinations(keys, k)]
            matrix = {(a, b): pool(a, b) for a, b in product(states, repeat=2)}
            counts = Counter(matrix.values())
            self.assertEqual(counts, Counter(dict(zip(VERDICTS, totals))))
            for (a, b), verdict in matrix.items():
                self.assertEqual(decode(message(a), message(b)), verdict, (a, b))

            for voice in "AB":
                def profile(x):
                    return tuple(matrix[x, y] if voice == "A" else matrix[y, x]
                                 for y in states)

                profiles = {x: profile(x) for x in states}
                self.assertEqual(len(set(profiles.values())), size)
                for x, y in combinations(states, 2):
                    diff = message(x) ^ message(y)
                    self.assertEqual(profiles[x] != profiles[y], bool(diff))
                    for key in diff:
                        probe = states.index("CID".replace(key, ""))
                        self.assertNotEqual(profiles[x][probe], profiles[y][probe],
                                            (keys, voice, x, y, key))
            rows.append(f"| {keys} | {len(states)} | {len(matrix)} | {size} | "
                        + " | ".join(str(counts[v]) for v in VERDICTS) + " |")

        paper = RESEARCH / "minimal-pool.md"
        self.assertTrue(paper.is_file(), "Missing case 10 message study")
        self.assertIn("\n".join(rows), paper.read_text(encoding="utf-8"))
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        table = index.partition("## Investigations")[2].strip().partition("\n\n")[0]
        self.assertRegex(table, r"\]\(minimal-pool\.md\).*8.*16.*"
                                r"\(\.\./\.\./tests/test_inquiry_minimal_pool\.py\)")

    def test_equal_solo_verdicts_and_grant_counts_can_mislead(self):
        # C and I each contribute one grant, but only C completes ID.
        original = (ROOT / "sources/10-premises/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        reduced = [original[n - 1] for n in (3, 4, 8, 9, 10, 11)]
        for key, expected in (("C", "supported"), ("I", "open")):
            trial = [f"A {MOVES[key]}", *reduced[1:]]
            samples = run(trial, quiet=True).samples
            self.assertEqual([s[3] for s in samples[-3:]], ["open", "open", expected])
        self.assertEqual(pool("", "D"), "open")
        self.assertEqual(pool("W", "D"), "supported")
        paper = RESEARCH / "minimal-pool.md"
        self.assertTrue(paper.is_file(), paper)
        self.assertIn("\n".join(reduced), paper.read_text(encoding="utf-8"))
