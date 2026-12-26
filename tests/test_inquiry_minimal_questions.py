"""Recompute the decision costs and replay an explicit tree on every claim."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import inf
import unittest

from casaubon import dialogue
from casaubon.readings import reading_table
from casaubon.registry import ROOT
from tests.test_observations import derive


KEYS = tuple(dialogue.DOCS)
RESEARCH = ROOT / "docs/research"
SYMBOL = {"open": ".", "opposed": "-", "supported": "+", "both": "*"}
FIRST_SIX = ("362", "431", "451", "Vincent14", "553", "2014")
ASK_382 = ("....+.", "-...+.", "++..+.", "+...-.")


def differences(rows):
    return {frozenset((a, b)): {k for k in KEYS if rows[a][k] != rows[b][k]}
            for a, b in combinations(rows, 2)}


def fixed_with_error(required, bound):
    """A list must hit each required difference set at least three times."""
    forced = set().union(*(s for s in required if len(s) == 3))
    optional = sorted(set().union(*required) - forced)
    for size in range(len(forced), bound + 1):
        winners = set()
        for extra in combinations(optional, size - len(forced)):
            keys = forced.union(extra)
            if all(len(keys & s) >= 3 for s in required):
                winners.add(frozenset(keys))
        if winners:
            return winners
    return set()


def adaptive_with_error(rows, required):
    """Decide depth feasibility, sharing subproblems across candidate sets."""
    bits = {c: 1 << i for i, c in enumerate(rows)}
    pairs = [bits[a] | bits[b] for a, b in required]
    columns = tuple(tuple(sum(bits[c] for c, row in rows.items() if row[k] == v)
                          for v in SYMBOL) for k in KEYS)

    @cache
    def possible(clean, spent, remaining, depth):
        live = clean | spent
        # A pair can fit the same path if the remaining questions do
        # not outnumber the errors the two candidates can still spend.
        unresolved = [pair for pair in pairs if live & pair == pair]
        if not unresolved:
            return True
        if depth <= 2 and any(depth <= (clean & pair).bit_count() for pair in unresolved):
            return False
        for i, column in enumerate(remaining):
            if any(live & group == live for group in column):
                continue  # A truthful reply leaves the state unchanged.
            rest = remaining[:i] + remaining[i + 1:]
            if all(possible(clean & group, (spent & group) | (clean & ~group),
                            rest, depth - 1) for group in column):
                return True
        return False

    def feasible(claims, depth):
        return possible(sum(bits[c] for c in claims), 0, columns, depth)

    return feasible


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

    def test_one_error_distances_and_tree(self):
        diff = differences(self.rows)
        self.assertEqual(len(diff), 78)
        histogram = (5, 4, 6, 17, 17, 16, 9, 4)
        self.assertEqual(Counter(map(len, diff.values())), dict(enumerate(histogram, 1)))
        n1, n2 = "count(naturalwills,one)", "count(naturalwills,two)"
        p1, p2 = "count(personalwills,one)", "count(personalwills,two)"
        near = {
            ("Tert25",): [("count(essences,one)", "count(hypostases,three)"),
                          ("count(essences,three)", "count(hypostases,one)")],
            ("681",): [(n1, p2), (p1, n2)],
            ("2014",): [(p1, p2)],
            ("681", "2014"): [(n1, p1), (n1, n2), (n2, p2)],
            ("451", "553"): [(p1, "united")],
        }
        self.assertEqual({p: s for p, s in diff.items() if len(s) < 3},
                         {frozenset(p): set(keys) for keys, pairs in near.items() for p in pairs})

        paths = {}
        records = 0
        for claim, row in self.rows.items():
            clean = {k: SYMBOL[v] for k, v in row.items()}
            copies = [clean] + [clean | {k: v} for k in KEYS
                                for v in SYMBOL.values() if v != clean[k]]
            for copy in copies:
                prefix = "".join(copy[k] for k in FIRST_SIX)
                last = "382" if prefix in ASK_382 else "681"
                path = prefix + copy[last]
                paths.setdefault(path, set()).add(claim)
                records += 1
        self.assertEqual((records, len(paths)), (871, 226))
        tied = set()
        for path, candidates in paths.items():
            last = "382" if path[:6] in ASK_382 else "681"
            keys = FIRST_SIX + (last,)
            self.assertEqual(len(set(keys)), 7)
            observed = dict(zip(keys, path, strict=True))
            self.assertEqual(candidates, {
                c for c, row in self.rows.items()
                if sum(SYMBOL[row[k]] != v for k, v in observed.items()) <= 1
            })
            tied.update(map(frozenset, combinations(candidates, 2)))
        self.assertEqual(len(tied), 9)
        self.assertEqual(tied, {p for p, s in diff.items() if len(s) < 3})

    def test_one_error_optima(self):
        required = {p: s for p, s in differences(self.rows).items() if len(s) >= 3}
        self.assertEqual(len(required), 69)
        feasible = adaptive_with_error(self.rows, required)
        self.assertFalse(feasible(self.rows, 6))
        self.assertTrue(feasible(self.rows, 7))
        core = {"362", "382", "451", "Vincent14", "553", "681", "2014"}
        self.assertEqual(fixed_with_error(required.values(), 8),
                         {frozenset(core | {k}) for k in ("431", "Gregory101")})

        exact = {frozenset(g) for n in range(1, len(self.rows) + 1)
                 for g in combinations(self.rows, n)
                 if all(frozenset(p) in required for p in combinations(g, 2))}
        maximal = [g for g in exact if not any(g | {c} in exact for c in self.rows.keys() - g)]
        self.assertEqual(Counter(map(len, maximal)), {7: 4, 8: 12})
        for group in maximal:
            with self.subTest(group=group):
                self.assertFalse(feasible(group, 6))
                self.assertTrue(feasible(group, 7))
                lists = fixed_with_error([s for p, s in required.items() if p <= group], 8)
                self.assertEqual({len(keys) for keys in lists}, {8})

    def test_four_targets_with_and_without_a_promise(self):
        diff = differences(self.rows)
        nearest = {c: min(len(s) for p, s in diff.items() if c in p) for c in self.rows}
        targets = {c for c, distance in nearest.items() if distance >= 3}
        self.assertEqual({c: nearest[c] for c in targets}, {
            "fusion": 3, "count(natures,one)": 3,
            "suffered(word,human)": 6, "suffered(word,divine)": 5,
        })
        # Outsiders may share a leaf with one another, never with a target.
        required = {p: s for p, s in diff.items() if p & targets}
        number = "count(natures,one)"
        forcing = required[frozenset((number, "fusion"))]
        will = required[frozenset((number, "count(naturalwills,one)"))]
        self.assertEqual(forcing, {"Vincent14", "681", "2014"})
        self.assertEqual(will, {"451", "553", "2014"})
        suffering = required[frozenset(("count(essences,one)", "suffered(word,human)"))]
        self.assertTrue(suffering.isdisjoint(forcing | will))

        feasible = adaptive_with_error(self.rows, required)
        for candidates, pairs, depth in (
            (targets, 6, 5),
            (targets | {"count(essences,one)", "count(essences,three)",
                        "count(naturalwills,one)"}, 18, 7),
            (self.rows.keys(), 42, 7),
        ):
            with self.subTest(candidates=len(candidates)):
                local = [s for p, s in required.items() if p <= candidates]
                self.assertEqual(len(local), pairs)
                self.assertFalse(feasible(candidates, depth - 1))
                self.assertTrue(feasible(candidates, depth))
                winners = fixed_with_error(local, depth + 1)
                self.assertEqual({len(keys) for keys in winners}, {depth + 1})

        paper = " ".join((RESEARCH / "minimal-questions.md").read_text(encoding="utf-8").split())
        self.assertIn("### What if only four claims matter?", paper)
        self.assertIn("six pairs take five adaptive questions or six fixed", paper)
        self.assertIn("42 pairs still require seven adaptive questions or eight fixed", paper)
        self.assertIn("](minimal-questions.md#what-if-only-four-claims-matter)",
                      (RESEARCH / "README.md").read_text(encoding="utf-8"))

    def test_one_error_vincent_trial(self):
        grants = dict(dialogue.DOCS["Vincent14"].claims)
        self.assertEqual(set(grants), {"union", "!changed", "!fusion"})
        del grants["!fusion"]
        known = dialogue.close(local=grants)
        trial = {c: dict(row, Vincent14=dialogue.status(known, c))
                 for c, row in self.rows.items()}
        before, after = differences(self.rows), differences(trial)
        required = {p: s for p, s in after.items() if len(s) >= 3}
        self.assertEqual(len(required), 67)
        self.assertEqual({p: (before[p], after[p]) for p in before
                          if (len(before[p]) >= 3) != (p in required)}, {
            frozenset(("fusion", "count(natures,one)")):
                ({"Vincent14", "681", "2014"}, {"681", "2014"}),
            frozenset(("fusion", "count(personalwills,two)")):
                ({"451", "Vincent14", "553"}, {"451", "553"}),
        })
        feasible = adaptive_with_error(trial, required)
        self.assertFalse(feasible(trial, 5))
        self.assertTrue(feasible(trial, 6))
        self.assertEqual({len(keys) for keys in fixed_with_error(required.values(), 7)}, {7})

    def test_published_one_error_strategy(self):
        paper = " ".join((RESEARCH / "minimal-questions.md").read_text(encoding="utf-8").split())
        self.assertIn("Seven adaptive questions or eight fixed preserve all 69 robust pairs.", paper)
        self.assertIn(", ".join(f"`{k}`" for k in FIRST_SIX), paper)
        prefixes = ", ".join(f"`{s}`" for s in ASK_382)
        self.assertIn(prefixes + " lead to `382`. Every other prefix leads to `681`.", paper)
        self.assertIn("](minimal-questions.md#one-wrong-verdict)",
                      (RESEARCH / "README.md").read_text(encoding="utf-8"))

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

    def test_family_partitions_and_published_optima(self):
        families = {}
        for phrase, (family, _) in dialogue.PHRASES.items():
            claims = {dialogue.elaborate(phrase, {family: sense})
                      for sense in dialogue.READINGS[family]}
            self.assertEqual(claims, set(self.phrases[phrase]))
            families.setdefault(family, set()).update(claims)
        self.assertEqual(families, {
            "hypostasis": {"count(essences,one)", "count(essences,three)",
                           "count(hypostases,one)", "count(hypostases,three)"},
            "will": {"count(naturalwills,one)", "count(naturalwills,two)",
                     "count(personalwills,one)", "count(personalwills,two)"},
            "nature": {"united", "fusion", "count(natures,one)"},
            "suffering": {"suffered(word,human)", "suffered(word,divine)"},
        })
        self.assertEqual({f: len(group) for f, group in families.items()},
                         {"hypostasis": 4, "will": 4, "nature": 3, "suffering": 2})
        self.assertEqual({p for p, (f, _) in dialogue.PHRASES.items() if f == "nature"},
                         {"one nature", "one incarnate nature"})
        for alias in ("one nature", "one incarnate nature"):
            self.assertEqual(dialogue.PHRASES[alias], ("nature", "one"))
            self.assertEqual(set(self.phrases[alias]), families["nature"])

        # Recompute in rounds from the grants without using reading_table or close.
        closures = {}
        for key in KEYS:
            known = set(dialogue.DOCS[key].claims)
            while True:
                heads = {rule.conclusion for rule in dialogue.RULES.values()
                         if known.issuperset(rule.premises)}
                if heads <= known:
                    break
                known.update(heads)
            closures[key] = known
        verdict = {(False, False): "open", (True, False): "supported",
                   (False, True): "opposed", (True, True): "both"}
        rows = {c: {key: verdict[c in known, "!" + c in known]
                    for key, known in closures.items()} for c in set.union(*families.values())}
        self.assertEqual(rows, self.rows)
        suffering = ("431", "Nestorius", "Cyril12", "Leo28", "451", "553", "Gregory101")
        expected = {
            "hypostasis": (2, {"362", "Tert25", "382", "553"},
                           {frozenset(("Tert25", k)) for k in ("362", "382", "553")}),
            "will": (2, {"681", "2014"}, {frozenset(("681", "2014"))}),
            "nature": (1, {"2014"}, {frozenset(["2014"])}),
            "suffering": (1, set(suffering), {frozenset([k]) for k in suffering}),
        }
        lines = []
        pairs = []
        empty = dialogue.close()
        for family, (cost, first, lists) in expected.items():
            group = {c: rows[c] for c in families[family]}
            local = list(combinations(group.values(), 2))
            pairs.extend(local)
            depth, roots = optimal(group)
            winners, checked = fixed(local, cost)
            self.assertEqual((depth, roots, winners), (cost, first, lists))
            self.assertEqual(checked, 254 if cost == 2 else 23)
            size, = {len(w) for w in winners}
            self.assertEqual(size, depth)
            self.assertLess(3 ** (depth - 1), len(group))
            if size == 2:
                # A different second key may work on each unresolved branch.
                # A fixed pair needs one key common to all those branches.
                adaptive, shared = set(), set()
                for root in KEYS:
                    branches = {}
                    for row in group.values():
                        branches.setdefault(row[root], []).append(row)
                    choices = [{k for k in KEYS if len({r[k] for r in branch}) == len(branch)}
                               for branch in branches.values() if len(branch) > 1]
                    self.assertTrue(choices, root)
                    if all(choices):
                        adaptive.add(root)
                    shared.update(frozenset((root, k)) for k in set.intersection(*choices))
                self.assertEqual(adaptive, roots)
                self.assertEqual(shared, winners)
            keys = ", ".join(k for k in KEYS if k in roots)
            choices = " / ".join(" + ".join(g) for g in combinations(KEYS, size)
                                 if frozenset(g) in winners)
            lines.append(f"{family} | {len(group)} | {depth} | {size} | {keys} | {choices}")

            trial = {c: dict(row, Tert25=dialogue.status(empty, c))
                     for c, row in group.items()}
            if family == "hypostasis":
                self.assertEqual(optimal(trial), (inf, set()))
                self.assertEqual({frozenset((a, b)) for a, b in combinations(trial, 2)
                                  if trial[a] == trial[b]}, {
                    frozenset(("count(essences,one)", "count(hypostases,three)")),
                    frozenset(("count(essences,three)", "count(hypostases,one)")),
                })
            else:
                self.assertEqual(optimal(trial), (depth, roots))
                self.assertEqual(fixed(list(combinations(trial.values(), 2)), size),
                                 (winners, checked))

        # One list committed before disclosure must cover all within-family pairs.
        self.assertEqual(len(pairs), 16)
        common = ("Tert25", "553", "681", "2014")
        self.assertEqual(fixed(pairs, 4), ({frozenset(common)}, 9109))
        for claim in ("count(hypostases,three)", "suffered(word,human)"):
            self.assertEqual([rows[claim][k] for k in common],
                             ["open", "supported", "open", "open"])
        path = RESEARCH / "minimal-questions.md"
        self.assertTrue(path.is_file(), path)
        paper = path.read_text(encoding="utf-8")
        self.assertEqual([line for line in paper.splitlines()
                          if line.partition(" | ")[0] in families], lines)
        self.assertIn("The only minimum list is " + ", ".join(f"`{k}`" for k in common), paper)
        self.assertIn("](minimal-questions.md#when-only-the-family-is-known)",
                      (RESEARCH / "README.md").read_text(encoding="utf-8"))

    def test_family_reduction_and_index(self):
        paper = " ".join((RESEARCH / "minimal-questions.md").read_text(encoding="utf-8").split())
        guide = " ".join((RESEARCH / "README.md").read_text(encoding="utf-8").split())
        self.assertIn("## When only the family is known", paper)
        section = paper.split("## When only the family is known")[1].split("## A tree for")[0]
        with self.subTest("reduction"):
            self.assertIn("If a minimum fixed list has size at most two", section)
            self.assertIn("one key must work on every unresolved branch", section)
        with self.subTest("index"):
            self.assertIn("](minimal-questions.md#when-only-the-family-is-known), "
                          "two consultations suffice for hypostasis or will and one for nature "
                          "or suffering", guide)
            self.assertIn("Withholding the count at `Tert25` leaves two pairs tied "
                          "in hypostasis alone.", guide)

    def test_editorial_disclosure_after_one_erasure(self):
        # Only the fragment losing a grant changes its signed closure.
        base = {k: derive(doc.claims) for k, doc in dialogue.DOCS.items()}
        tables = {None: base}
        for key, doc in dialogue.DOCS.items():
            for grant in doc.claims:
                tables[key, grant] = base | {key: derive(set(doc.claims) - {grant})}
        self.assertEqual((len(base), len(tables) - 1), (22, 114))

        def records(claim):
            return {choice: {k: (claim in signs, "!" + claim in signs)
                             for k, signs in table.items()}
                    for choice, table in tables.items()}

        union, fusion, number = "united", "fusion", "count(natures,one)"
        nature = {c: records(c) for c in (union, fusion, number)}
        self.assertEqual(nature.keys(), self.phrases["one nature"].keys())
        pivot = ("681", "count(natures,two)")
        conflicts = set()
        full, bit = set(), set()
        counts = Counter()
        for a, b in combinations(nature, 2):
            for x, y in product(tables, repeat=2):
                left, right = nature[a][x], nature[b][y]
                diff = frozenset(k for k in KEYS if left[k] != right[k])
                counts[a, b] += 1
                if len(diff) <= 1:
                    conflicts.add((a, b, x, y, diff))
                # Retain every distinct constraint on a list fixed before disclosure.
                if x == y:
                    full.add(diff)
                if (x == pivot) == (y == pivot):
                    bit.add(diff)
        self.assertEqual(counts, {pair: 13225 for pair in combinations(nature, 2)})
        self.assertEqual(conflicts, {
            (fusion, number, (key, "!fusion"), pivot, frozenset([lost]))
            for key, lost in (("Vincent14", "2014"), ("2014", "Vincent14"))
        })
        self.assertEqual(min(map(len, bit)), 2)
        core = ("Vincent14", "681", "2014")
        self.assertEqual({diff for diff in full if len(diff) == 2},
                         {frozenset(pair) for pair in combinations(core, 2)})
        without_vincent = ("Vincent14", "!fusion")
        self.assertEqual({k for k in KEYS if nature[union][without_vincent][k]
                          != nature[fusion][without_vincent][k]}, {"451", "553", "2014"})
        winners = {frozenset((*core, k)) for k in ("451", "553")}
        for constraints in (full, bit):
            valid = {frozenset(keys) for size in range(5) for keys in combinations(KEYS, size)
                     if all(len(diff.intersection(keys)) >= 2 for diff in constraints)}
            self.assertEqual(valid, winners)

        # Same disclosure on both sides, even when the entire choice is named.
        shared = ("681", "count(naturalwills,two)")
        natural, personal = (records(c) for c in self.phrases["one will"])
        self.assertEqual({k for k in KEYS if natural[None][k] != personal[None][k]},
                         {"681", "2014"})
        left, right = natural[shared], personal[shared]
        self.assertEqual((left["2014"], right["2014"]), ((False, True), (True, False)))
        self.assertEqual([left[k] for k in KEYS if k != "2014"],
                         [right[k] for k in KEYS if k != "2014"])

        paper = " ".join((RESEARCH / "minimal-questions.md").read_text(encoding="utf-8").split())
        guide = " ".join((RESEARCH / "README.md").read_text(encoding="utf-8").split())
        self.assertIn("## How much must the editor disclose?", paper)
        self.assertIn(f"{counts[fusion, number]:,} ordered pairs", paper)
        self.assertIn("e + 2t", paper)
        self.assertIn("self-loop", paper)
        for _, _, (key, grant), (council, count), (lost,) in conflicts:
            self.assertIn(f"`{key}` · `{grant}` | `{council}` · `{count}` | `{lost}`", paper)
        for article in (paper, guide):
            self.assertIn("whether `681` lost `count(natures,two)`", article)
            self.assertIn(", ".join(f"`{k}`" for k in core) + " and either `451` or `553`", article)
            self.assertIn("`count(naturalwills,two)`", article)
        self.assertIn("](minimal-questions.md#how-much-must-the-editor-disclose)", guide)

    def test_family_tree_leaves(self):
        def leaves(family, root, follow):
            paths = {}
            for name, (key, _) in dialogue.PHRASES.items():
                if key != family:
                    continue
                for claim, row in self.phrases[name].items():
                    first = row[root]
                    paths[claim] = (first, row[follow[first]]) if first in follow else (first,)
            return paths

        self.assertEqual(leaves("hypostasis", "362",
                                {"supported": "Tert25", "opposed": "Tert25"}), {
            "count(essences,one)": ("supported", "supported"),
            "count(hypostases,three)": ("supported", "open"),
            "count(essences,three)": ("opposed", "opposed"),
            "count(hypostases,one)": ("opposed", "open"),
        })
        self.assertEqual(leaves("will", "681", {"open": "2014"}), {
            "count(naturalwills,one)": ("opposed",),
            "count(naturalwills,two)": ("supported",),
            "count(personalwills,one)": ("open", "supported"),
            "count(personalwills,two)": ("open", "opposed"),
        })
        self.assertEqual(leaves("nature", "2014", {}), {
            "united": ("supported",), "fusion": ("opposed",), "count(natures,one)": ("open",),
        })
        self.assertEqual(leaves("suffering", "431", {}), {
            "suffered(word,human)": ("supported",), "suffered(word,divine)": ("opposed",),
        })
