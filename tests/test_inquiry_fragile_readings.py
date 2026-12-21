"""Minimum grant and passage withdrawals for equal, unpooled records."""
from functools import cache
from itertools import combinations, product
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES
from casaubon.language import parse_phrase
from casaubon.registry import ROOT


RESEARCH = ROOT / "docs/research"
PAPER = RESEARCH / "fragile-readings.md"
PASSAGES = "## What changes when a whole passage is withheld?"


@cache
def proofs(key, sign):
    """All sets of direct leaves, by last step on the acyclic rules."""
    leaves = {frozenset([sign])} if sign in DOCS[key].claims else set()
    for rule in RULES.values():
        if rule.conclusion == sign:
            for branch in product(*(proofs(key, p) for p in rule.premises)):
                leaves.add(frozenset().union(*branch))
    return leaves


def cut(family):
    """Minimum number of leaves hitting every proof, including alternatives."""
    leaves = sorted(set().union(*family))
    for size in range(len(leaves) + 1):
        for removed in combinations(leaves, size):
            if all(not support.isdisjoint(removed) for support in family):
                return size
    raise AssertionError("Unconditional proof")


def trials(key):
    grants = DOCS[key].claims
    for size in range(3):
        for removed in combinations(grants, size):
            yield size, dialogue.close(local=dict.fromkeys(grants.keys() - set(removed), key))


def passage_trials(key):
    claims = DOCS[key].claims
    locators = tuple(dict.fromkeys(claims.values()))
    for size in range(len(locators) + 1):
        for removed in combinations(locators, size):
            yield removed, dialogue.close(local={
                g: key for g, locator in claims.items() if locator not in removed
            })


def passage_supports(key, family):
    """Project each proof separately, including alternative proofs."""
    return {frozenset(DOCS[key].claims[g] for g in support) for support in family}


class FragileReadingsTests(unittest.TestCase):
    def test_minima(self):
        tables = {key: list(trials(key)) for key in DOCS}
        self.assertEqual((len(tables), sum(map(len, tables.values()))), (22, 539))
        self.assertEqual(sum(len(d.claims) for d in DOCS.values()), 114)
        rows = self.compare(tables)
        self.assertTrue(PAPER.is_file(), PAPER)
        paper = PAPER.read_text(encoding="utf-8").partition(PASSAGES)[0]
        self.assertEqual([line for line in paper.splitlines() if line.startswith("| ")][2:], rows)

    def compare(self, tables, *, passages=False):
        rows = []
        minima = {}
        for phrase in dialogue.PHRASES:
            readings = parse_phrase(phrase).readings
            for a, b in combinations(readings, 2):
                x, y = str(readings[a]), str(readings[b])
                distance = left = right = shared = 0
                for key, table in tables.items():
                    answers = [(n, dialogue.status(c, x), dialogue.status(c, y))
                               for n, c in table]
                    _, u, v = answers[0]
                    if u == v:
                        continue
                    distance += 1
                    self.assertEqual({u, v} - {"open", "supported", "opposed"}, set())
                    common = min(n for n, i, j in answers if i == j)
                    # Independently vary the two retained contexts.
                    costs = {(n, m) for n, i, _ in answers for m, _, j in answers if i == j}
                    l, r = min(n for n, m in costs), min(m for n, m in costs)
                    self.assertIn((l, r), costs)
                    p = proofs(key, x) | proofs(key, "!" + x)
                    q = proofs(key, y) | proofs(key, "!" + y)
                    if passages:
                        p, q = passage_supports(key, p), passage_supports(key, q)
                        self.assertEqual(common, 1, (phrase, a, b, key))
                        self.assertTrue(any(n == 1 and i == j == "open"
                                            for n, i, j in answers), (phrase, a, b, key))
                    self.assertEqual((l, r, common), (cut(p), cut(q), cut(p | q)),
                                     (phrase, a, b, key))
                    left += l
                    right += r
                    shared += common
                minima[phrase, a, b] = left, right, shared
                rows.append(f"| {phrase} | {a} / {b} | {distance} | {left}, {right} | "
                            f"{max(left, right)} | {left + right} | {shared} |")
        self.assertEqual((len(dialogue.PHRASES), len(rows)), (7, 11))
        if passages:
            self.assertEqual([s for _, _, s in minima.values()],
                             [4, 4, 2, 2, 4, 4, 3, 4, 4, 3, 7])
            for phrase in ("one will", "two wills"):
                self.assertEqual(minima[phrase, "natural", "personal"][:2], (2, 1))
            for phrase in ("one nature", "one incarnate nature"):
                self.assertEqual(minima[phrase, "fusion", "number"][:2], (2, 1))
            self.assertEqual(minima["god suffered", "flesh", "divinity"][:2], (5, 4))
        return rows

    def test_passage_minima(self):
        groups = {(key, locator) for key, doc in DOCS.items() for locator in doc.claims.values()}
        self.assertEqual(len(groups), 37)
        tables = {key: [(len(removed), c) for removed, c in passage_trials(key)]
                  for key in DOCS}
        self.assertEqual(sum(map(len, tables.values())), 128)
        for key, table in tables.items():
            self.assertEqual(set(table[0][1]), set(dialogue.close([key])))
        rows = self.compare(tables, passages=True)
        self.assertTrue(PAPER.is_file(), PAPER)
        paper = PAPER.read_text(encoding="utf-8")
        self.assertIn(PASSAGES, paper)
        paper = paper.partition(PASSAGES)[2]
        self.assertIn("Cairo §8", paper)
        self.assertIn("Withholding anathema 12 removes both proofs", " ".join(paper.split()))
        self.assertEqual([line for line in paper.splitlines() if line.startswith("| ")][2:], rows)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        entry = next(line for line in index.splitlines() if "](fragile-readings.md)" in line)
        self.assertIn("Cairo §8", entry)
        self.assertIn("passages", entry)

    def test_single_grant_and_whole_passage(self):
        def answers(key, queries, locator, grants):
            def statuses(c):
                return tuple(dialogue.status(c, q) for q in queries)

            self.assertEqual({DOCS[key].claims[g] for g in grants}, {locator})
            singles = [statuses(dialogue.close(local={
                g: key for g in DOCS[key].claims if g != omitted
            })) for omitted in grants]
            whole = dict(passage_trials(key))[(locator,)]
            self.assertEqual(statuses(whole), ("open",) * len(queries))
            return singles

        personal = "count(personalwills,one)"
        for count, natural_status, personal_status in [
            ("one", "opposed", "supported"), ("two", "supported", "opposed")
        ]:
            queries = (f"count(naturalwills,{count})", f"count(personalwills,{count})")
            self.assertEqual(answers("2014", queries, "§8, natural faculties and personal will",
                                     ("count(naturalwills,two)", personal)),
                             [("open", personal_status), (natural_status, "open")])
        flesh = "suffered(word,human)"
        self.assertEqual(answers("Cyril12", (flesh,), "Twelve Anathemas, 12",
                                 (flesh, "crucified(word,human)")),
                         [("supported",), ("supported",)])

    def test_cairo_and_vincent(self):
        natural = "count(naturalwills,two)"
        personal = "count(personalwills,one)"

        def record(query, omitted):
            return tuple(dialogue.status(dialogue.close(local={
                g: k for g in doc.claims if (k, g) not in omitted
            }), query) for k, doc in DOCS.items())

        both = {("681", natural), ("2014", natural)}
        one = {("2014", personal)}
        for query, removed in [("count(naturalwills,one)", both), (personal, one)]:
            self.assertEqual(record(query, removed), ("open",) * 22)
        self.assertNotEqual(record("count(naturalwills,one)", both), record(personal, both))
        # Vincent alone cannot erase the other two differences.
        vincent = {("Vincent14", "!fusion")}
        number = "count(natures,one)"
        differences = [k for k, x, y in zip(DOCS, record("fusion", vincent),
                                             record(number, vincent), strict=True) if x != y]
        self.assertEqual(differences, ["681", "2014"])
        fusion = record("fusion", vincent | {("2014", "!fusion")})
        self.assertEqual(fusion, record(number, {("681", "count(natures,two)")}))
        self.assertEqual(fusion, tuple("opposed" if k in {"451", "553"} else "open"
                                       for k in DOCS))
        self.assertTrue(PAPER.is_file(), PAPER)
        paper = PAPER.read_text(encoding="utf-8")
        self.assertIn("non confundendo", paper)
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_fragile_readings", paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("](fragile-readings.md) |", index)
        self.assertIn("](../../tests/test_inquiry_fragile_readings.py)", index)
