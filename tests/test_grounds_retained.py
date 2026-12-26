"""Compare the support criterion with direct comparison of equal closures."""

from itertools import combinations
import unittest

from casaubon import dialogue, theory
from casaubon.corpus import DOCS, Rule


def subsets(items):
    return [frozenset(xs) for n in range(len(items) + 1)
            for xs in combinations(items, n)]


class RetainedGrounds(unittest.TestCase):
    def test_admissible_attributions_in_cyrils_second_letter(self):
        self.assertTrue(hasattr(theory.Basis, "admissible_query_failures"))
        i, h = "sameperson(child,word)", "born(child,mary,human)"
        d, s = "god(word)", "suffered(child,human)"
        w, p = "born(word,mary,human)", "suffered(word,human)"
        title = "theotokos(mary)"
        a = frozenset({i, h, d, s})
        birth, passion = a | {w}, a | {p}
        records = {birth, passion}
        v = birth | passion
        self.assertEqual(v & DOCS["431"].claims.keys(), a)
        basis = theory.supports(v)
        x, y = DOCS["1994"].claims.keys(), DOCS["Gregory101"].claims.keys()

        def close(record):
            return dialogue.close(local=dict.fromkeys(record, "trial"))

        for record in (birth, passion, v):
            self.assertEqual(close(record).keys(), close(a).keys())
        self.assertEqual(close(a).keys() & v, v)
        self.assertNotIn(v, records)
        for witness, query, loser, winner, short in (
                (x, title, passion, birth, a - {s}),
                (y, p, birth, passion, a - {h, d})):
            self.assertEqual(basis.query_failures(witness, query), {short: short | (winner - a)})
            self.assertNotIn(short, records)
            self.assertEqual(dialogue.status(close(loser & witness), query), "open")
            self.assertEqual(dialogue.status(close(winner & witness), query), "supported")
            self.assertEqual(basis.admissible_query_failures(records, witness, query),
                             {(loser, winner)})
        self.assertEqual(dialogue.status(close(a & x), title), "open")
        self.assertFalse(basis.admissible_query_failures([a, passion], x, title))
        with self.assertRaises(ValueError):
            basis.admissible_query_failures([a, {title}], x, title)

    def test_admissible_queries_against_every_pair_in_every_family(self):
        self.assertTrue(hasattr(theory.Basis, "admissible_query_failures"))
        rules = {"c": Rule(("a",), "c", ""), "b": Rule(("c",), "b", ""),
                 "deny": Rule(("b",), "!d", "")}
        v = ("a", "b", "c")
        basis = theory.supports(v, rules)
        records = subsets(v)

        # Evaluate the chain directly, without the support basis.
        def close(r):
            if "a" in r:
                r = r | {"c"}
            if "c" in r:
                r = r | {"b"}
            return r | {"!d"} if "b" in r else r

        for family in subsets(records):
            for x in records:
                for q in (*v, "!d", "d"):
                    pairs = {(a, b) for a in family for b in family
                             if close(a) == close(b)
                             and q not in close(a & x) and q in close(b & x)}
                    actual = basis.admissible_query_failures(iter(family), iter(x), q)
                    self.assertLessEqual(actual, pairs)
                    self.assertEqual({close(a) for a, b in actual},
                                     {close(a) for a, b in pairs})
                    self.assertEqual(len(actual), len({close(a) for a, b in pairs}))
                    for a, b in actual:
                        self.assertFalse(any(close(r) == close(a) and (r < a or b < r)
                                             for r in family))

    def test_title_against_1994(self):
        self.assertTrue(hasattr(theory.Basis, "query_failures"))
        i, c = "sameperson(child,word)", "born(child,mary,human)"
        d, w = "god(word)", "born(word,mary,human)"
        title = "theotokos(mary)"
        trial = frozenset({i, c, d})
        partner = trial | {w}
        witness = set(DOCS["1994"].claims)
        self.assertEqual(partner & DOCS["431"].claims.keys(), trial)
        self.assertEqual(partner & witness, {d, w})
        self.assertIn(title, witness)
        basis = theory.supports(partner)
        self.assertEqual(basis.intersection_failures(witness), {w: {frozenset({i, c})}})
        self.assertEqual(basis.query_failures(witness, title), {trial: partner})
        self.assertEqual(basis.query_failures(witness, d), {})

        def close(record):
            return dialogue.close(local=dict.fromkeys(record, "trial"))

        self.assertEqual(close(trial).keys(), close(partner).keys())
        self.assertEqual(dialogue.status(close(trial & witness), title), "open")
        self.assertEqual(dialogue.status(close(partner & witness), title), "supported")

    def test_query_failures_against_all_equal_pairs(self):
        self.assertTrue(hasattr(theory.Basis, "query_failures"))

        def check(signs, rules):
            # Intersect all satisfying supersets, independently of forward search.
            states = subsets(signs)
            models = [s for s in states
                      if all(not s.issuperset(r.premises) or r.conclusion in s
                             for r in rules)]
            closed = {a: frozenset.intersection(*(m for m in models if a <= m))
                      for a in states}
            for v in states:
                basis = theory.supports(v, dict(enumerate(rules)))
                pairs = [(a, b) for a, b in combinations(subsets(v), 2)
                         if closed[a] == closed[b]]
                for x in states:
                    for q in signs:
                        losing = set()
                        for a, b in pairs:
                            if (q in closed[a & x]) != (q in closed[b & x]):
                                losing.add(b if q in closed[a & x] else a)
                        expected = {m: closed[m] & v for m in losing
                                    if not any(n < m for n in losing)}
                        self.assertEqual(basis.query_failures(x, q), expected,
                                         (rules, v, x, q))

        signs = ("p", "!p")
        options = [Rule(tuple(body), q, "") for body in subsets(signs) for q in signs]
        for indices in subsets(range(len(options))):
            check(signs, [options[j] for j in sorted(indices)])
        # !d can be observed without being eligible. Either a or c can supply b.
        check(("a", "b", "c", "!d"), [
            Rule(("a",), "b", ""), Rule(("c",), "b", ""), Rule(("b",), "!d", "")])
        # Shared evidence for two premises makes mixed expansions nonminimal.
        check(("a", "b", "c", "!d"), [
            Rule(("a",), "b", ""), Rule(("a",), "c", ""), Rule(("b", "c"), "!d", "")])

    def test_cyril_and_gregory(self):
        self.assertTrue(hasattr(theory.Basis, "intersection_failures"))
        k, p = "crucified(word,human)", "suffered(word,human)"
        i, s = "sameperson(child,word)", "suffered(child,human)"
        xii = set(DOCS["Cyril12"].claims)
        gregory = set(DOCS["Gregory101"].claims)
        self.assertEqual(xii, {k, p})
        self.assertTrue({i, s} <= DOCS["431"].claims.keys())
        self.assertEqual(set(theory.intersection_failures(xii)), {"passion"})
        narrow = theory.supports(xii | {i})
        self.assertEqual(narrow.intersection_failures(xii), {})
        self.assertEqual(narrow.intersection_failures(gregory),
                         {p: {frozenset({k})}})
        self.assertEqual(narrow.intersection_failures(gregory - {p}), {})
        wide = theory.supports(xii | {i, s})
        self.assertEqual(wide.intersection_failures(xii), {p: {frozenset({i, s})}})
        self.assertEqual(wide.intersection_failures(gregory),
                         {p: {frozenset({i, s}), frozenset({k})}})

        def close(grants):
            return dialogue.close(local=dict.fromkeys(grants, "trial"))

        # Independently compare every distinct equal-closure pair in each stock.
        for basis, expected in ((narrow, (2, 0, 2, 0)), (wide, (5, 1, 5, 0))):
            states = subsets(basis.vocabulary)
            closed = {a: close(a).keys() for a in states}
            pairs = [(a, b) for a, b in combinations(states, 2) if closed[a] == closed[b]]
            losses = [sum(closed[a & x] != closed[b & x] for a, b in pairs)
                      for x in (xii, gregory, gregory - {p})]
            self.assertEqual((len(pairs), *losses), expected)

        for witness, a in ((xii, {i, s}), (gregory, {k})):
            b = a | {p}
            self.assertEqual(close(a).keys(), close(b).keys())
            self.assertEqual(dialogue.status(close(a & witness), p), "open")
            self.assertEqual(dialogue.status(close(b & witness), p), "supported")

    def test_hidden_intermediate_and_ineligible_head(self):
        self.assertTrue(hasattr(theory.Basis, "intersection_failures"))
        rules = {"start": Rule(("a",), "b", ""),
                 "end": Rule(("b", "c"), "!d", "")}
        # b remains derivable even when it cannot be entered directly.
        basis = theory.supports({"a", "c", "!d"}, rules)
        self.assertEqual(basis.intersection_failures({"!d", "b", "c"}),
                         {"!d": {frozenset({"a", "c"})}})
        self.assertEqual(basis.intersection_failures({"a", "c", "!d"}), {})
        self.assertEqual(theory.supports({"a", "c"}, rules).intersection_failures({"!d"}), {})

    def test_every_two_sign_program_vocabulary_and_witness(self):
        self.assertTrue(hasattr(theory.Basis, "intersection_failures"))
        inputs = subsets(("p", "!p"))
        rules = [Rule(tuple(body), head, "") for body in inputs for head in ("p", "!p")]
        for names in subsets(range(len(rules))):
            program = {i: rules[i] for i in names}
            closed = {a: theory.closure(a, program) for a in inputs}
            for vocabulary in inputs:
                basis = theory.supports(vocabulary, program)
                pairs = [(a, b) for a, b in combinations(subsets(vocabulary), 2)
                         if closed[a] == closed[b]]
                for x in inputs:
                    failures = basis.intersection_failures(x)
                    self.assertEqual(not failures,
                                     all(closed[a & x] == closed[b & x] for a, b in pairs))
                    for q, family in failures.items():
                        for m in family:
                            self.assertLessEqual(m | {q}, vocabulary)
                            self.assertEqual(closed[m], closed[m | {q}])
                            self.assertNotIn(q, closed[m & x])
                            self.assertIn(q, closed[(m | {q}) & x])
