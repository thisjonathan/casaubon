"""Which reports recover all minimal additions to the OPEN rows?"""
from collections import Counter, defaultdict
from itertools import combinations
from math import prod
import unittest

from casaubon.completions import analyze
from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, flip, iter_history, status
from casaubon.registry import ROOT
from casaubon.theory import residual, supports


PAPER = ROOT / "docs/research/unknown-reasons.md"
HEADS = {r.conclusion for r in RULES.values()}
QUESTIONS = HEADS | {flip(q) for q in HEADS}
MENU = {p for r in RULES.values() for p in r.premises}
DIRECT = {p for doc in DOCS.values() for p in doc.claims}
PASSION = "suffered(word,human)"
CROSS = "crucified(word,human)"
CHILD = "suffered(child,human)"
IDENTITY = "sameperson(child,word)"


def restrict(routes, menu):
    return frozenset(route for route in routes if route <= menu)


def reason(routes):
    if not routes:
        return "Unavailable"
    if len(routes) > 1:
        return "Several routes"
    return "Last premise" if len(next(iter(routes))) == 1 else "One bundle"


def components(families):
    # Alternatives in the same row interact even when their grants are disjoint.
    adjacent = {p: set() for p in MENU}
    for routes in families:
        row = set().union(*routes)
        for p in row:
            adjacent[p].update(row)
    unseen = MENU.copy()
    while unseen:
        part = {unseen.pop()}
        pending = list(part)
        while pending:
            new = adjacent[pending.pop()] & unseen
            unseen -= new
            part.update(new)
            pending.extend(new)
        yield part


class UnknownReasons(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), "missing investigation of OPEN")
        self.paper = PAPER.read_text(encoding="utf-8")

    def test_register_and_hidden_menus(self):
        self.assertEqual((len(DOCS), len(HEADS), len(QUESTIONS), len(MENU),
                          len(MENU & DIRECT)), (22, 35, 68, 39, 21))
        basis = supports(MENU | DIRECT)
        register = {}
        checked = 0
        for key, doc in DOCS.items():
            known = close([key])
            for q in sorted(QUESTIONS):
                if status(known, q) != "open":
                    continue
                # Forward subset trials versus products of minimal supports.
                report = analyze(q, MENU, docs=[key], max_checks=15)
                self.assertFalse(report["truncated"])
                self.assertEqual(report["checked"], 2 ** len(report["eligible"]) - 1)
                checked += report["checked"]
                routes = frozenset(frozenset(s["add"]) for s in report["solutions"])
                proofs = (m for m in basis.requirements.get(q, ()) if q not in m)
                self.assertEqual(routes, residual(proofs, doc.claims), (key, q))
                self.assertEqual(bool(routes), q in HEADS)
                register[key, q] = routes
        self.assertEqual((len(register), checked), (1296, 2133))
        totals = [Counter("No rule" if q not in HEADS else reason(restrict(f, menu))
                          for (_, q), f in register.items()) for menu in (MENU, MENU & DIRECT)]
        expected = {"No rule": (629, 629), "Unavailable": (0, 214),
                    "Last premise": (80, 363), "One bundle": (78, 57),
                    "Several routes": (509, 33)}
        for name, (a, b) in expected.items():
            self.assertEqual((totals[0][name], totals[1][name]), (a, b))
            self.assertIn(f"| {name} | {a} | {b} |", self.paper)

        # A full vector determines each of its projections. Check the converse
        # by grouping the full vectors under each projected report.
        witness = register["Nestorius", PASSION]
        families = set(register.values()) - {frozenset()}
        counts = []
        trials = 0
        for part in components(families):
            rows = [f for f in families if set().union(*f) & part]
            self.assertTrue(all(set().union(*f) <= part for f in rows))
            self.assertLessEqual(len(part), 6)
            coarse = defaultdict(set)
            enriched = defaultdict(set)
            kinds = defaultdict(set)
            for size in range(len(part) + 1):
                for choice in combinations(sorted(part), size):
                    trials += 1
                    menu = set(choice)
                    full = tuple(restrict(f, menu) for f in rows)
                    numbers = tuple(map(len, full))
                    bit = any(len(x) == 1 for x in restrict(witness, menu))
                    coarse[numbers].add(full)
                    enriched[numbers, bit].add(full)
                    kinds[tuple(map(reason, full))].add(full)
            self.assertTrue(all(len(group) == 1 for group in enriched.values()))
            self.assertTrue(all(len(group) == 1 for group in kinds.values()))
            counts.append((len(part), len(coarse), len(enriched)))
        self.assertEqual(Counter(counts), Counter({(3, 8, 8): 8, (2, 4, 4): 1,
                                                  (2, 3, 3): 1, (2, 2, 2): 1,
                                                  (3, 4, 4): 1, (6, 27, 34): 1}))
        self.assertEqual(trials, 148)
        for column, expected_size in [(1, 43_486_543_872), (2, 54_760_833_024)]:
            self.assertEqual(prod(row[column] for row in counts), expected_size)
            self.assertIn(f"{expected_size:,}", self.paper)

        left, right = {IDENTITY, CROSS}, {IDENTITY, CHILD}
        for f in families:
            self.assertEqual(len(restrict(f, left)), len(restrict(f, right)))
        self.assertEqual(reason(restrict(witness, left)), "Last premise")
        self.assertEqual(reason(restrict(witness, right)), "One bundle")
        # If choices vary by row, even the enriched record can collide.
        other = register["451", PASSION]
        self.assertEqual(reason(restrict(other, left)), reason(restrict(other, right)))
        self.assertNotEqual(restrict(other, left), restrict(other, right))

    def test_witness_and_index(self):
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        self.assertTrue(any("(unknown-reasons.md)" in line and
                            "test_inquiry_unknown_reasons.py" in line
                            for line in index.splitlines()))
        self.assertEqual(set(DOCS["Nestorius"].claims), {
            "god(word)", "!suffered(word,divine)", "!born(word,mary,divine)",
            "christotokos(mary)"})
        for additions, expected in [((), "OPEN"), ((CROSS,), "SUPPORTED"),
                                    ((CHILD,), "OPEN"), ((IDENTITY,), "OPEN"),
                                    ((IDENTITY, CHILD), "SUPPORTED")]:
            moves = ["N uses Nestorius", *(f"N + {p}" for p in additions),
                     f"N ? {PASSION}"]
            answer = list(iter_history(moves))[-1].reply[0].split()[0]
            self.assertEqual(answer, expected)
        self.assertIn("N ? suffered(word,human)", self.paper)
        self.assertEqual(status(close(["Nestorius"]), "suffered(word,divine)"), "opposed")
        self.assertEqual(status(close(["Vincent14"]), "united"), "open")
        self.assertEqual(status(close(["Vincent14"], {"!divided": "trial"}), "united"),
                         "supported")
