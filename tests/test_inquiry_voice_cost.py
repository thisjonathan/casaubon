"""Compare exhaustive attribution records with connectivity after sharing."""
from collections import Counter, defaultdict
from itertools import combinations, product
import unittest

from casaubon import catalog, dialogue
from casaubon.compare import compare
from casaubon.registry import DOCS, ROOT


PAPER = ROOT / "docs/research/voice-cost.md"
P, N, R, M, H = GRANTS = ("priorabsence(word)", "!priorabsence(word)",
                        "requires(intellect)", "!mind(word)", "healed(intellect)")
DENIAL = "!" + H
PAIRS = tuple(pair for pair in combinations(GRANTS, 2) if pair != (R, M))


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def components(private, edges):
    groups = [{g} for g in private]
    for x, y in edges:
        if x in private and y in private:
            joined = set().union(*(s for s in groups if x in s or y in s))
            groups = [s for s in groups if s.isdisjoint(joined)] + [joined]
    return groups


class VoiceCostTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.paper = PAPER.read_text(encoding="utf-8")

    def test_witnesses_and_reductions(self):
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("| [How many speaker choices identify a clash?](voice-cost.md) | "
                      "Three fixed pair questions suffice with exclusive grants, nine with sharing. "
                      "| [Exhaustive check](../../tests/test_inquiry_voice_cost.py) |", index)
        records = {p.id: p for p in catalog.load()}
        for pid, key, grant in (("arius-before", "Arius", P), ("nicaea-before", "325", N),
                                ("gregory-healing", "Gregory101", R)):
            entry = records[pid]
            self.assertEqual((entry.document, entry.grants), (key, (grant,)))
            self.assertIn(grant, DOCS[key].claims)
            self.assertIn(f"[{key}]({entry.url})", self.paper)
            self.assertIn(entry.locator, self.paper)
            self.assertIn(entry.excerpt, self.paper)
        self.assertTrue({M, H, DENIAL}.isdisjoint(DOCS["Gregory101"].claims))
        for case, keep, question, expected in (
            ("01-nicaea", {"Reader uses Arius", "Defender uses 325",
                           "Reader&Defender ? " + P}, P, ["supported", "opposed", "both"]),
            ("12-gregory", {"Reader + " + R, "Reader + " + H, "push", "Reader - mind(word)",
                            "Reader ? " + H, "pop"}, H, ["both", "supported", "open"]),
        ):
            source = f"sources/{case}/dialogue.txt"
            self.assertIn("../../" + source, self.paper)
            lines = (ROOT / source).read_text(encoding="utf-8").splitlines()
            reduced = [line for line in lines if line in keep]
            self.assertEqual(set(reduced), keep)
            self.assertIn("\n".join(reduced), self.paper)
            retained = expected[-1:] if question == P else expected[:2]
            for script, answers in ((lines, expected), (reduced, retained)):
                session = dialogue.Session()
                actual = []
                for line in script:
                    reply = session.turn(line)
                    if line.endswith("? " + question):
                        actual.append(reply[0].split()[0].lower())
                self.assertFalse(session.stack)
                self.assertEqual(actual, answers)

    def test_all_panels(self):
        # A record contains common and pooled consequences, local availability
        # of the denial, then the answers to the selected questions.
        rows = defaultdict(list)
        for owners in product(("A", "B", "AB"), repeat=5):
            a, b = (frozenset(g for g, who in zip(GRANTS, owners) if side in who)
                    for side in "AB")
            result = compare(dialogue.Speaker(claims=dict.fromkeys(a, "A")),
                             dialogue.Speaker(claims=dict.fromkeys(b, "B")))
            left, right, pool = (frozenset(result[k]) for k in ("left", "right", "pooled"))
            for grants, closed in ((a, left), (b, right), (a | b, pool)):
                self.assertEqual(closed, grants | ({DENIAL} if {R, M} <= grants else set()))
            common = frozenset(result["common"])
            self.assertEqual(common, left & right)
            base = (common, pool, DENIAL in left | right)
            pairs = {edge for edge in PAIRS if set(edge) <= left or set(edge) <= right}
            rows[a & b].append((base, pairs, a, b))
        self.assertEqual(sum(map(len, rows.values())), 243)
        self.assertEqual(len(rows), 32)
        exclusive = rows[frozenset()]
        self.assertEqual(len({base[:2] for base, *_ in exclusive}), 1)
        self.assertEqual(Counter(base[2] for base, *_ in exclusive), {True: 16, False: 16})

        # Explicit collision even after every edge of the star at P.
        star = {e for e in PAIRS if P in e}
        sample = {a: (base, pairs & star) for base, pairs, a, b in rows[frozenset({P})]}
        self.assertEqual(sample[frozenset({P, N})], sample[frozenset({P, N, H})])
        self.assertNotEqual(sample[frozenset({P, N})], sample[frozenset({P, R})])
        self.assertEqual([dialogue.status(dialogue.close(local=dict.fromkeys(grants, "B")), H)
                          for grants in ((P, R, M, H), (P, R, M))], ["both", "opposed"])
        self.assertIn("PN / PRMH", self.paper)
        self.assertIn("PNH / PRM", self.paper)

        counts = [Counter() for _ in range(6)]
        after_disclosure = {}
        for named, options in ((False, PAIRS), (True, GRANTS)):
            for selection in subsets(options):
                panel = set(selection)
                first_failure = 6
                for shared, block in rows.items():
                    # Independent prediction from deletion of shared vertices.
                    edges = {(R, M)} if named else panel | {(R, M)}
                    groups = components(set(GRANTS) - shared, edges)
                    if named:
                        free = sum(group.isdisjoint(panel) for group in groups)
                        records = Counter((base, frozenset(a & panel)) for base, _, a, b in block)
                        target = len(block)
                    else:
                        free = len(groups)
                        records = Counter((base, frozenset(pairs & panel))
                                          for base, pairs, a, b in block)
                        target = len({frozenset((a, b)) for _, _, a, b in block})
                        if len(records) == target:
                            after_disclosure.setdefault(shared, len(panel))
                    self.assertEqual(set(records.values()), {2 ** free}, (panel, shared))
                    if len(records) != target:
                        first_failure = min(first_failure, len(shared))
                for cap in range(first_failure):
                    counts[cap][named, len(panel)] += 1
        self.assertEqual(len(after_disclosure), 32)
        self.assertEqual(max(after_disclosure.values()), 3)

        table = ["| Shared at most | Assignments | Base records | Up to swap | Pairs | Named |",
                 "| ---: | ---: | ---: | ---: | ---: | ---: |"]
        for cap, totals in enumerate(counts):
            domain = [row for shared, block in rows.items() if len(shared) <= cap for row in block]
            bases = len({row[0] for row in domain})
            orbits = len({frozenset((a, b)) for _, _, a, b in domain})
            cells = []
            for named in (False, True):
                size = min(k for flag, k in totals if flag == named)
                cells.append(f"{size} ({totals[named, size]})")
            table.append(f"| {cap} | {len(domain)} | {bases} | {orbits} | {cells[0]} | {cells[1]} |")
        self.assertIn("\n".join(table), self.paper.split("\n\n"))
