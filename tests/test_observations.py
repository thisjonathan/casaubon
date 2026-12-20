"""Independent finite checks of the observation and mapping study."""

from collections import Counter
from itertools import combinations, product
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES
from casaubon.language import parse_phrase
from casaubon.observations import assess, distinctions, meet, realizations


def derive(grants):
    """Synchronous rounds over signed rules, independent of dialogue.close."""
    known = set(grants)
    while True:
        heads = {r.conclusion for r in RULES.values() if known.issuperset(r.premises)}
        if heads <= known:
            return known
        known.update(heads)


def observed(known, signs):
    for phrase in dialogue.PHRASES:
        readings = parse_phrase(phrase).readings
        for a, b in combinations(readings, 2):
            if any((sign + str(readings[a]) in known) != (sign + str(readings[b]) in known)
                   for sign in signs):
                yield phrase, a, b


class ObservationTests(unittest.TestCase):
    def test_two_readings_of_augustine(self):
        family = {"count": ["count(principles,one)"], "context": DOCS["Augustine5"].claims}
        self.assertTrue(assess("count(principles,one)", family).robust)
        self.assertTrue(assess("!count(principles,two)", family).robust)
        result = assess("proceeds(spirit,word)", family)
        self.assertEqual(result.verdicts, {"count": "open", "context": "supported"})
        self.assertEqual(result.supporters, {"context"})
        self.assertTrue(result.possible)
        self.assertFalse(result.robust or result.contested or result.underdetermined)
        self.assertTrue(assess("created(spirit)", family).underdetermined)
        self.assertEqual(len(DOCS["Augustine5"].claims), 2)

    def test_both_and_distinct_mappings(self):
        query = "mind(word)"
        conflict = [query, "!" + query]
        one = assess(query, {"alone": conflict})
        self.assertTrue(one.robust)
        self.assertFalse(one.contested)
        two = assess(query, {"a": conflict, "b": [query]})
        self.assertTrue(two.robust and two.contested)
        self.assertEqual(two.attainable, {"both", "supported"})
        self.assertEqual(two.opponents, {"a"})
        split = assess("theotokos(mary)", {"a": ["born(word,mary,human)"], "b": ["god(word)"]})
        self.assertTrue(split.underdetermined)

    def test_exact_unions_and_shortest_representatives(self):
        for mode, signs, size, n in (("full", ("", "!"), 20, 11), ("positive", ("",), 30, 9),
                                     ("negative", ("!",), 44, 11)):
            expected = {k: frozenset(observed(derive(doc.claims), signs))
                        for k, doc in DOCS.items()}
            rows = distinctions(coordinate=mode)
            self.assertEqual(rows, expected)
            # Every duplicate generator can be dropped without changing the union.
            distinct = set(expected.values()) - {frozenset()}
            minima = {}
            for length in range(len(distinct) + 1):
                for group in combinations(distinct, length):
                    minima.setdefault(frozenset().union(*group), length)
            best = realizations(rows)
            self.assertEqual(len(best), size)
            self.assertEqual(max(map(len, best)), n)
            self.assertEqual({u: len(g) for u, g in best.items()}, minima)
            for u, group in best.items():
                self.assertEqual(u, frozenset().union(*(rows[k] for k in group)))
        self.assertEqual({k for k, v in distinctions().items() if not v},
                         {"325", "Arius", "381", "1994", "787", "1439",
                          "John1526", "Quicumque", "Augustine5"})

    def test_internal_meet_and_failure_of_distributivity(self):
        rows = distinctions()
        lattice = realizations(rows)
        for a, b in product(lattice, repeat=2):
            m = meet(rows, a, b)
            self.assertIn(a | b, lattice)
            self.assertIn(m, lattice)
            self.assertTrue(m <= a & b)
            self.assertTrue(all(c <= m for c in lattice if c <= a & b))
        x, y, z = rows["451"], rows["431"], rows["Vincent14"] | rows["681"]
        self.assertTrue(x & z)
        self.assertFalse(meet(rows, x, z))
        self.assertEqual(meet(rows, x, y | z), x)
        self.assertEqual(meet(rows, x, y) | meet(rows, x, z), y)
        self.assertLess(y, x)
        positive = set(realizations(distinctions(coordinate="positive")))
        self.assertTrue(all(a & b in positive for a, b in product(positive, repeat=2)))

    def test_one_editorial_omission(self):
        baseline = distinctions()
        target = frozenset().union(*baseline.values())
        grants = set(DOCS["553"].claims)
        self.assertEqual(len(grants), 15)
        trials = {None: baseline}
        for grant in grants:
            replacement = grants - {grant}
            trial = distinctions(replacements={"553": replacement})
            self.assertEqual(trial["553"], frozenset(observed(derive(replacement), ("", "!"))))
            trials[grant] = trial
        self.assertEqual(Counter(len(realizations(w)[target]) for w in trials.values()),
                         {2: 15, 3: 1})
        self.assertEqual(len(realizations(trials["crucified(word,human)"])[target]), 3)
        for n, expected in enumerate((0, 0, 0, 28)):
            winners = [g for g in combinations(baseline, n)
                       if all(frozenset().union(*(w[k] for k in g)) == target
                              for w in trials.values())]
            self.assertEqual(len(winners), expected)
        self.assertEqual(sum("553" in g for g in winners), 7)
        self.assertIn(("362", "451", "681"), winners)
        # A possible tie is not transitive across alternative assignments.
        guaranteed = baseline["553"] & trials["!fusion"]["553"]
        self.assertEqual({(a, b) for p, a, b in guaranteed if p == "one nature"},
                         {("union", "number")})
        self.assertNotIn(("one nature", "fusion", "number"), baseline["553"])
        self.assertNotIn(("one nature", "union", "fusion"), trials["!fusion"]["553"])

    def test_bounds_and_validation(self):
        for bad in ({}, {" ": []}, {"literal": ["mind(icon)"]}):
            with self.assertRaises(ValueError):
                assess("mind(word)", bad)
        with self.assertRaises(ValueError):
            distinctions(replacements={"not-a-document": []})
        self.assertFalse(distinctions(replacements={"553": []})["553"])
        with self.assertRaises(ValueError):
            distinctions(coordinate="missing")
        with self.assertRaises(ValueError):
            realizations(distinctions(), max_states=19)
        self.assertEqual(len(realizations(distinctions(), max_states=20)), 20)
        self.assertEqual(realizations({}), {frozenset(): ()})
