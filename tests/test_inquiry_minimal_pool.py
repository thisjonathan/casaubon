"""Compare complete dialogue rows and columns with an explicit private code."""

import unittest
from collections import Counter
from itertools import combinations, product

from casaubon.dialogue import close, iter_history, run
from casaubon.provenance import explore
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


def transcript(a, b):
    lines = ["use none", "A uses none", "B uses none"]
    for voice, grants in zip("AB", (a, b)):
        lines.extend(f"{voice} {MOVES[key]}" for key in grants)
    lines.append("A&B ? theotokos(mary)")
    return lines


def pool(a, b):
    return run(transcript(a, b), quiet=True).samples[-1][3]


def solo_and_pool(a, b):
    lines = transcript(a, b)
    lines[-1:-1] = ["A ? theotokos(mary)", "B ? theotokos(mary)"]
    return tuple(s[3] for s in run(lines, quiet=True).samples[-3:])


def message(grants):
    return frozenset(grants.replace("W", "CI"))


def decode(a, b):
    union = a | b
    return VERDICTS[(set("CID") <= union) + 2 * ("N" in union)]


class MinimalPoolTests(unittest.TestCase):
    def test_birth_route_study(self):
        paper = RESEARCH / "minimal-pool.md"
        index = RESEARCH / "README.md"
        for path in (paper, index):
            self.assertTrue(path.is_file(), path)
        section = paper.read_text(encoding="utf-8").partition(
            "## Which birth proof survives in the report?")[2].partition("\n## ")[0]
        table = index.read_text(encoding="utf-8").partition(
            "## Investigations")[2].strip().partition("\n\n")[0]
        with self.subTest(document="study"):
            self.assertIn("| Verdict | 8 |", section)
            self.assertIn("| Displayed birth route | 10 |", section)
            self.assertIn("| All available birth routes | 16 |", section)
        with self.subTest(document="investigations"):
            self.assertRegex(table, r"\]\(minimal-pool\.md\).*8.*verdict.*10.*displayed"
                                    r".*16.*available.*test_inquiry_minimal_pool\.py")

    def test_positive_birth_routes(self):
        states = ["".join(s) for k in range(5) for s in combinations("CIDW", k)]
        matrix = {}
        for a, b in product(states, repeat=2):
            move = list(iter_history(transcript(a, b)))[-1]
            docs, local = move.post_context()
            _, _, query, verdict, _ = move.samples[-1]
            proof = close(docs, local).get(query)
            displayed = None
            if proof:
                self.assertEqual(move.reply[1:], tuple(proof.lines(1)))
                birth, deity = proof.premises
                self.assertEqual((birth.claim, deity.claim),
                                 ("born(word,mary,human)", "god(word)"))
                displayed = "CI" if birth.premises else "W"

            report = explore(query, docs, local, limit=2)
            self.assertEqual(report["status"], verdict)
            for side in report["signs"].values():
                self.assertFalse(side["truncated"], (a, b))
            routes = []
            for tree in report["signs"][query]["proofs"]:
                birth, deity = tree["premises"]
                self.assertEqual(birth["claim"], "born(word,mary,human)")
                step = report["graph"][birth["claim"]][birth["choice"]]
                if "local" in step:
                    routes.append("W")
                else:
                    self.assertEqual(step["rule"], "birth")
                    routes.append("CI")
            available = "+".join(sorted(routes, reverse=True))
            union = set(a + b)
            expected = [r for r in ("W", "CI") if set(r + "D") <= union]
            self.assertCountEqual(routes, expected, (a, b))
            self.assertEqual(displayed, expected[0] if expected else None)
            self.assertEqual(verdict, "supported" if expected else "open")
            matrix[a, b] = verdict, displayed, available

        self.assertEqual(len(matrix), 256)
        self.assertEqual(Counter(matrix.values()), {
            ("open", None, ""): 85, ("supported", "W", "W"): 63,
            ("supported", "CI", "CI"): 27, ("supported", "W", "W+CI"): 81,
        })
        for voice in "AB":
            def observe(x, y):
                return matrix[x, y] if voice == "A" else matrix[y, x]

            for target, size in enumerate((8, 10, 16)):
                profiles = {tuple(observe(x, y)[target] for y in states) for x in states}
                self.assertEqual(len(profiles), size, (voice, target))
            for d in ("", "D"):
                for x, signature in (
                    ("W", ("W", "W", "W")),
                    ("CI", ("CI", "CI", "CI")),
                    ("CW", ("W", "W+CI", "W")),
                    ("IW", ("W", "W", "W+CI")),
                    ("CIW", ("W+CI", "W+CI", "W+CI")),
                ):
                    private = "".join(k for k in "CIDW" if k in x + d)
                    self.assertEqual(tuple(observe(private, y)[2] for y in ("D", "ID", "CD")),
                                     signature, (voice, private))
                    self.assertEqual(observe(private, "D")[1], "CI" if x == "CI" else "W")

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

    def test_two_open_answers_and_public_counts(self):
        for keys, total, opened, supported, minimum in (
            ("CID", 49, 37, 12, 3), ("CIDW", 121, 85, 36, 4),
        ):
            states = ["".join(s) for k in range(len(keys) + 1)
                      for s in combinations(keys, k)]
            matrix = {}
            for a, b in product(states, repeat=2):
                left, right, verdict = solo_and_pool(a, b)
                if left == right == "open":
                    matrix[a, b] = verdict
                    self.assertEqual(decode(message(a), message(b)), verdict, (a, b))
            self.assertEqual(len(matrix), total)
            self.assertEqual(Counter(matrix.values()),
                             {"open": opened, "supported": supported})

            def dimensions(rows, columns):
                return (len({tuple(matrix[a, b] for b in columns) for a in rows}),
                        len({tuple(matrix[a, b] for a in rows) for b in columns}))

            legal = [a for a in states if (a, a) in matrix]
            self.assertEqual(set(matrix), set(product(legal, repeat=2)))
            self.assertEqual(dimensions(legal, legal), (7, 7))
            groups = {n: [a for a in legal if len(a) == n] for n in set(map(len, legal))}
            self.assertEqual(max(len({message(a) for a in group}) for group in groups.values()),
                             minimum)
            blocks = {(i, j): dimensions(rows, columns)
                      for i, rows in groups.items() for j, columns in groups.items()}
            self.assertEqual(tuple(map(max, zip(*blocks.values()))), (minimum, minimum))
            self.assertEqual(blocks[1, 2], (minimum, 3))
            self.assertEqual(blocks[2, 1], (3, minimum))
            expected = {"C": {"ID"}, "I": {"CD"}, "D": {"CI"}, "W": {"CD", "ID"}}
            for key in keys:
                for partner in ("CI", "CD", "ID"):
                    answer = "supported" if partner in expected[key] else "open"
                    self.assertEqual(matrix[key, partner], answer)
                    self.assertEqual(matrix[partner, key], answer)

    def test_two_open_study(self):
        paper = RESEARCH / "minimal-pool.md"
        index = RESEARCH / "README.md"
        for path in (paper, index):
            self.assertTrue(path.is_file(), path)
        section = paper.read_text(encoding="utf-8").partition(
            "## What if neither speaker can prove the title?")[2].partition("\n## ")[0]
        table = index.read_text(encoding="utf-8").partition(
            "## Investigations")[2].strip().partition("\n\n")[0]
        with self.subTest(document="study"):
            self.assertIn("| CID | 49 | 37 | 12 | 7 | 3 |", section)
            self.assertIn("| CIDW | 121 | 85 | 36 | 7 | 4 |", section)
        with self.subTest(document="investigations"):
            self.assertRegex(table, r"\]\(minimal-pool\.md\).*both.*OPEN.*7.*public.*3.*CID.*4.*CIDW")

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
        self.assertEqual(solo_and_pool("W", "D"), ("open", "open", "supported"))
        self.assertEqual(solo_and_pool("C", "D"), ("open", "open", "open"))
        paper = RESEARCH / "minimal-pool.md"
        self.assertTrue(paper.is_file(), paper)
        self.assertIn("\n".join(reduced), paper.read_text(encoding="utf-8"))
