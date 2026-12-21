"""Minimum withdrawals to equalize records or separate local answers."""
from collections import Counter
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


def coordinates(key, query, units):
    """Proof supports for the question and its opposite under one mapping."""
    return tuple({frozenset(units[g] for g in support)
                  for support in proofs(key, sign) if support <= units.keys()}
                 for sign in (query, dialogue.flip(query)))


def separating_sets(left, right, allowed):
    """Protect one proof while cutting all competing proofs of that coordinate."""
    return {removed
            for a, b in zip(left, right, strict=True)
            for keep, cut_all in ((a, b), (b, a))
            for support in keep
            for removed in allowed
            if support.isdisjoint(removed) and all(removed & t for t in cut_all)}


def cheapest(choices):
    cost = min(map(len, choices), default=None)
    return cost, {r for r in choices if len(r) == cost}


def minimizing_passages(tables, readings, pair, sides):
    """Combine all cheapest local withdrawals for one side or a shared account."""
    x, y = (str(readings[s]) for s in pair)
    queries = [str(readings[s]) for s in sides]
    choices = []
    for key, table in tables.items():
        full = table[0][1]
        if dialogue.status(full, x) == dialogue.status(full, y):
            continue
        # At a difference the only possible tie is OPEN. One side may
        # already be OPEN, in which case its cheapest withdrawal is empty.
        cuts = [{(key, loc) for loc in removed} for removed, c in table
                if all(dialogue.status(c, q) == "open" for q in queries)]
        minimum = min(map(len, cuts))
        choices.append([cut for cut in cuts if len(cut) == minimum])
    return {frozenset().union(*parts) for parts in product(*choices)}


class FragileReadingsTests(unittest.TestCase):
    def test_separating_passages(self):
        queries = {str(q) for phrase in dialogue.PHRASES
                   for q in parse_phrase(phrase).readings.values()}
        queries = sorted(queries | {dialogue.flip(q) for q in queries})
        self.assertEqual(len(queries), 26)
        counts = Counter()
        shapes = Counter()
        contexts = 0
        for key, doc in DOCS.items():
            table = {frozenset(r): c for r, c in passage_trials(key)}
            contexts += len(table)
            families = {q: coordinates(key, q, doc.claims) for q in queries}
            shapes.update(tuple(sorted(map(len, positive))) for positive, _ in families.values())
            answers = {q: {r: dialogue.status(c, q) for r, c in table.items()}
                       for q in queries}
            for x, y in combinations(queries, 2):
                predicted = separating_sets(families[x], families[y], table)
                actual = {r for r in table if answers[x][r] != answers[y][r]}
                self.assertEqual(predicted, actual, (key, x, y))
                # passage_trials visits the full baseline first, then each
                # size in order. Collect the entire first separating layer.
                cost = next((len(r) for r in table if r in actual), None)
                witnesses = {r for r in actual if len(r) == cost}
                self.assertEqual(cheapest(predicted), (cost, witnesses), (key, x, y))
                counts[cost, len(witnesses)] += 1
        self.assertEqual(contexts, 128)
        self.assertEqual(shapes, {(): 533, (1,): 37, (2,): 2})
        self.assertEqual(counts, {(0, 1): 1509, (None, 0): 5571,
                                  (1, 1): 6, (1, 2): 54, (1, 3): 10})

    def test_agreeing_signed_questions(self):
        for key, x, y, split, clear in [
            ("431", "suffered(word,human)", "!suffered(word,divine)",
             "Cyril II, union and birth", "Cyril II, suffering"),
            ("553", "united", "!count(natures,one)", "Anathemas 4–5", "Anathemas 7–8"),
        ]:
            for flip, verdict in [(False, "supported"), (True, "opposed")]:
                a, b = (dialogue.flip(x), dialogue.flip(y)) if flip else (x, y)
                rows = {frozenset(r): (dialogue.status(c, a), dialogue.status(c, b))
                        for r, c in passage_trials(key)}
                self.assertEqual(rows[frozenset()], (verdict, verdict))
                self.assertEqual(rows[frozenset([split])], ("open", verdict))
                self.assertEqual(rows[frozenset([clear])], ("open", "open"))
                self.assertEqual(cheapest({r for r, (u, v) in rows.items() if u != v}),
                                 (1, {frozenset([split])}))

    def test_editorial_alternatives(self):
        flesh = "suffered(word,human)"
        cross = "crucified(word,human)"

        def compare(key, alternative, *, by_grant=False):
            full = {g: g if by_grant else loc for g, loc in DOCS[key].claims.items()}
            trial = {g: full[g] for g in alternative}
            units = sorted(set(full.values()))
            rows = {}
            for size in range(len(units) + 1):
                for r in combinations(units, size):
                    rows[frozenset(r)] = tuple(dialogue.status(dialogue.close(local={
                        g: key for g, unit in side.items() if unit not in r
                    }), flesh) for side in (full, trial))
            predicted = separating_sets(coordinates(key, flesh, full),
                                        coordinates(key, flesh, trial), rows)
            self.assertEqual(predicted, {r for r, (a, b) in rows.items() if a != b})
            return rows, cheapest(predicted)

        empty = frozenset()
        supported = ("supported", "supported")
        opened = ("open", "open")
        split = ("supported", "open")
        self.assertEqual(compare("Cyril12", [cross]),
                         ({empty: supported, frozenset(["Twelve Anathemas, 12"]): opened},
                          (None, set())))
        self.assertEqual(compare("Cyril12", [cross], by_grant=True),
                         ({empty: supported, frozenset([cross]): split,
                           frozenset([flesh]): supported, frozenset([cross, flesh]): opened},
                          (1, {frozenset([cross])})))
        leo = frozenset(["Letter 28 to Flavian, V, opening paragraph"])
        self.assertEqual(compare("Leo28", []), ({empty: split, leo: opened}, (0, {empty})))

    def test_separation_in_study(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        paper = " ".join(PAPER.read_text(encoding="utf-8").split())
        self.assertIn("## When can a withdrawal expose a difference?", paper)
        self.assertIn("!suffered(word,divine)", paper)
        self.assertIn("!count(natures,one)", paper)
        self.assertIn("crucifixion alone", paper)
        self.assertIn("report alone", paper)
        self.assertIn("5,571", paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("fragile-readings.md#when-can-a-withdrawal-expose-a-difference", index)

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
            self.assertEqual([(l, r) for l, r, _ in minima.values()],
                             [(4, 3)] * 2 + [(2, 1)] * 2
                             + [(3, 4), (3, 3), (2, 1)] * 2 + [(5, 4)])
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

    def test_minimizing_passage_sets(self):
        trinity = {("362", "Tomus ad Antiochenos §§5–6, senses agreed"),
                   ("382", "Letter to the western bishops, confession of the Trinity"),
                   ("553", "Anathema 1")}
        cairo = {("2014", "§8, natural faculties and personal will")}
        definition = {("451", "Definition, final confession"), ("553", "Anathemas 7–8")}
        distinction = {("2014", "§§4–5, union and distinction")}
        vincent = {("Vincent14", "XIV, analogy of soul and flesh")}
        synods = {("681", "Exposition, following the five synods")}
        passion = {("431", "Cyril II, suffering"),
                   ("Gregory101", "Ep. CI, attribution of the passion and the Marian title")}
        witnesses = {
            ("essence", "person"): (trinity | {("Tert25", "25.1, gloss on John 10:30")},
                                    trinity),
            ("natural", "personal"): (
                cairo | {("681", "Exposition, natural volitions and action")}, cairo),
            ("union", "fusion"): (definition | distinction, definition | distinction | vincent),
            ("union", "number"): (definition | distinction, definition | synods),
            ("fusion", "number"): (vincent | distinction, synods),
            ("flesh", "divinity"): (
                passion | {("Cyril12", "Twelve Anathemas, 12"),
                           ("Leo28", "Letter 28 to Flavian, V, opening paragraph"),
                           ("553", "Anathema 10")},
                passion | {("Nestorius", "Reply on impassibility and the Marian title"),
                           ("451", "Definition, exclusions")}),
        }
        tables = {key: list(passage_trials(key)) for key in DOCS}
        self.assertEqual(sum(map(len, tables.values())), 128)
        for phrase in dialogue.PHRASES:
            readings = parse_phrase(phrase).readings
            for a, b in combinations(readings, 2):
                left, right = witnesses[a, b]
                for sides, expected in [((a,), left), ((b,), right), ((a, b), left | right)]:
                    with self.subTest(phrase=phrase, pair=(a, b), sides=sides):
                        actual = minimizing_passages(tables, readings, (a, b), sides)
                        wanted = {frozenset(expected)}
                        if sides == ("union",):
                            wanted.add(frozenset(expected - {("553", "Anathemas 7–8")}
                                                 | {("553", "Anathemas 4–5")}))
                        if sides == ("flesh",):
                            wanted.add(frozenset(expected - {("431", "Cyril II, suffering")}
                                                 | {("431", "Cyril II, union and birth")}))
                        self.assertEqual(actual, wanted)

    def test_shared_and_independent_comparison(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        paper = " ".join(PAPER.read_text(encoding="utf-8").split())
        self.assertIn("two passages on one side and one on the other", paper)
        self.assertIn("Cyril II, union and birth", paper)
        self.assertIn("Cyril II, suffering", paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        entry = next(line for line in index.splitlines() if "](fragile-readings.md)" in line)
        self.assertIn("Independent accounts still tie", entry)
        self.assertIn("two passages suffice for will", entry)
        self.assertIn("Cyril12", entry)
        self.assertIn("two proofs of the same answer", entry)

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
