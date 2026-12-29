"""Check labelled failures independently by backward proof search."""
from functools import cache
from itertools import combinations
import unittest

from casaubon import dialogue, supports
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.theory import audit


GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
SPIRIT = "sameessence(spirit,father)"
BODY = ("coworship(spirit)", "!created(spirit)", "count(essences,one)")


def independent_row(keys, rules):
    grants = frozenset().union(*(GRANTS[key] for key in keys))

    @cache
    def proves(sign):
        return sign in grants or any(
            all(proves(p) for p in rule.premises)
            for rule in rules.values() if rule.conclusion == sign)

    return grants.union(r.conclusion for r in rules.values() if proves(r.conclusion))


class WarrantSupportTests(unittest.TestCase):
    def global_minima(self, docs, rules):
        search = getattr(supports, "global_minimum_supplier_failures", None)
        self.assertTrue(callable(search))
        return search(docs, rules)

    def test_global_minimum_across_spirit_and_title(self):
        order = ("381", "Quicumque", "362", "Vincent14")
        docs = {k: GRANTS[k] for k in order}
        trial = dict(RULES, strict=Rule(BODY, SPIRIT, "trial"),
                     incarnation=Rule(("union",), "born(word,mary,human)", "trial"))
        triple = order[:3]
        pair = ("381", "Vincent14")
        self.assertEqual(self.minima(docs, trial), (("strict", triple, triple),))
        for rules in (trial, RULES):
            rows = {k: independent_row([k], rules) for k in docs}
            failures = []
            for size in range(len(order) + 1):
                for keys in combinations(order, size):
                    individual = frozenset().union(*(rows[k] for k in keys))
                    gained = independent_row(keys, rules) - individual
                    expected = set()
                    if rules is trial:
                        if set(pair) <= set(keys):
                            expected.add("theotokos(mary)")
                        if set(triple) <= set(keys):
                            expected.add(SPIRIT)
                    self.assertEqual(gained, expected, keys)
                    if gained:
                        failures.append(keys)

            results = self.global_minima(docs, rules)
            least = min(map(len, failures), default=None)
            self.assertEqual({pool for _, pool, _ in results},
                             {keys for keys in failures if len(keys) == least})
            self.assertEqual(results, (("title", pair, pair[::-1]),) if rules is trial else ())

        # Reading Verbum Deus as a direct grant lets Vincent prove the title alone.
        docs["Vincent14"] |= {"god(word)"}
        self.assertEqual(self.global_minima(docs, trial), (("strict", triple, triple),))

    def test_global_ties_exclude_steps_requiring_a_pooled_premise(self):
        docs = {"A": {"a"}, "B": {"b"}, "C": {"c"}, "D": {"q"}}
        rules = {"first": Rule(("a", "b"), "q", "trial"),
                 "later": Rule(("q", "a"), "r", "trial"),
                 "other": Rule(("a", "c"), "s", "trial"),
                 "also": Rule(("b", "a"), "s", "trial")}
        # A+B also gains r, but only A+D can supply q and a individually.
        self.assertCountEqual(self.global_minima(docs, rules), [
            ("first", ("A", "B"), ("A", "B")),
            ("later", ("A", "D"), ("D", "A")),
            ("other", ("A", "C"), ("A", "C")),
            ("also", ("A", "B"), ("B", "A")),
        ])
        rules["cycle"] = Rule(("r",), "a", "invalid")
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.global_minima(docs, rules)

    def minima(self, docs, rules):
        self.assertTrue(hasattr(supports, "minimum_supplier_failures"))
        return supports.minimum_supplier_failures(docs, rules)

    def test_minimum_across_document_orders_and_final_rules(self):
        latin = ("381", "Quicumque", "362", "382")
        letter = ("381", "382", "362", "Quicumque")
        strict = dict(RULES, strict=Rule(BODY, SPIRIT, "trial"))
        both = dict(strict, short=Rule(BODY[:2], SPIRIT, "trial"))
        pair = letter[:2]
        smallest = ("strict", pair, ("381", "382", "382"))
        for order, greedy in ((latin, ("strict", latin[:3], latin[:3])),
                              (letter, smallest)):
            docs = {k: GRANTS[k] for k in order}
            self.assertEqual(self.diagnose(docs, strict), greedy)
            self.assertEqual(self.minima(docs, RULES), ())
            for rules in (strict, both):
                rows = {k: independent_row([k], rules) for k in docs}
                latin_route = set(latin[:2] if rules is both else latin[:3])
                failures = []
                for size in range(5):
                    for keys in combinations(order, size):
                        pooled = independent_row(keys, rules)
                        individual = frozenset().union(*(rows[k] for k in keys))
                        self.assertEqual(individual, set(dialogue.close(keys)))
                        self.assertNotIn(SPIRIT, individual)
                        self.assertEqual(SPIRIT in pooled,
                                         set(pair) <= set(keys) or latin_route <= set(keys))
                        if pooled != individual:
                            self.assertEqual(pooled, individual | {SPIRIT})
                            failures.append(keys)

                results = self.minima(docs, rules)
                expected = [smallest]
                if rules is both:
                    expected.extend([("short", pair, pair),
                                     ("short", latin[:2], latin[:2])])
                self.assertCountEqual(results, expected)
                least = min(map(len, failures))
                self.assertEqual({pool for _, pool, _ in results},
                                 {keys for keys in failures if len(keys) == least})
                for label, pool, witnesses in results:
                    self.assertEqual(set(pool), set(witnesses))
                    for p, key in zip(rules[label].premises, witnesses, strict=True):
                        self.assertIn(p, rows[key])

    def test_minimum_compares_routes_only_at_first_failure(self):
        rules = {"a": Rule(("a", "b", "c"), "q", "three suppliers"),
                 "b": Rule(("a", "x"), "q", "two suppliers"),
                 "c": Rule(("q", "c"), "r", "later")}
        docs = {"A": {"a"}, "B": {"b"}, "C": {"c"}, "X": {"x"},
                "Y": {"a", "b", "q"}}
        pair = ("A", "X")
        self.assertEqual(self.minima(docs, rules), (("b", pair, pair),))
        rules["cycle"] = Rule(("r",), "a", "invalid")
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.minima(docs, rules)

    def diagnose(self, docs, rules):
        self.assertTrue(hasattr(supports, "first_supplier_failure"))
        return supports.first_supplier_failure(docs, rules)

    def test_shared_supplier_replaces_redundant_witness(self):
        self.assertEqual((len(GRANTS), len(RULES)), (22, 61))
        strict = dict(RULES, strict=Rule(BODY, SPIRIT, "trial"))
        for key in GRANTS:
            self.assertEqual(independent_row([key], strict), set(dialogue.close([key])), key)
        self.assertEqual(audit(GRANTS, strict)["strict"].counterexample,
                         ("381", "382", "362"))
        self.assertIsNone(self.diagnose(GRANTS, RULES))
        pair = ("381", "382")
        self.assertEqual(self.diagnose(GRANTS, strict),
                         ("strict", pair, ("381", "382", "382")))
        for size in range(3):
            for keys in combinations(pair, size):
                self.assertEqual(dialogue.status(dialogue.close(keys), SPIRIT), "open")
                self.assertEqual(dialogue.status(independent_row(keys, strict), SPIRIT),
                                 "supported" if keys == pair else "open")

    def test_alternative_last_step_changes_the_label(self):
        docs = {k: GRANTS[k] for k in ("381", "Quicumque", "362")}
        strict = dict(RULES, first=Rule(BODY, SPIRIT, "trial"))
        both = dict(strict, second=Rule(BODY[:2], SPIRIT, "trial"))
        triple = tuple(docs)
        pair = triple[:2]
        self.assertEqual(self.diagnose(docs, strict), ("first", triple, triple))
        self.assertEqual(self.diagnose(docs, both), ("second", pair, pair))
        for size in range(4):
            for keys in combinations(triple, size):
                self.assertEqual(SPIRIT in independent_row(keys, strict), keys == triple)
                self.assertEqual(SPIRIT in independent_row(keys, both), set(pair) <= set(keys))

    def test_earlier_failure_precedes_alphabetical_label(self):
        rules = {"a": Rule(("q", "c"), "r", "later"),
                 "z": Rule(("a", "b"), "q", "earlier")}
        docs = {"A": {"a"}, "B": {"b"}, "C": {"c"}, "D": {"q"}}
        self.assertEqual(self.diagnose(docs, rules), ("z", ("A", "B"), ("A", "B")))
        rules["cycle"] = Rule(("r",), "a", "invalid")
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.diagnose(docs, rules)

    def test_guarded_trial_breaks_registered_rule(self):
        pair = ("Vincent14", "325")
        docs = {k: GRANTS[k] for k in pair}
        birth = "born(word,mary,human)"
        trial = dict(RULES, incarnation=Rule(("union",), birth, "trial"))
        self.assertEqual(self.diagnose(docs, trial), ("title", pair, pair))
        title = "theotokos(mary)"
        for key in pair:
            self.assertNotIn(title, independent_row([key], trial))
        self.assertIn(title, independent_row(pair, trial))
        docs["Vincent14"] |= {"god(word)"}
        self.assertIsNone(self.diagnose(docs, trial))
