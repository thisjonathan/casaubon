"""Independent checks for the general results in docs/research/theory.md."""

from itertools import combinations, product
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.counting import Count, CountFrame
from casaubon.observations import assess
from casaubon.terms import Term
from casaubon.theory import audit, closure, compatible, lattice_test, obstruction, supports

C = "born(child,mary,human)"
I = "sameperson(child,word)"
D = "god(word)"
W = "born(word,mary,human)"
Q = "theotokos(mary)"
N = "!" + Q
DOC = {k: doc.claims for k, doc in DOCS.items()}


def subsets(grants):
    return [frozenset(g) for n in range(len(grants) + 1) for g in combinations(grants, n)]


class ClosureTests(unittest.TestCase):
    def test_all_rule_guards(self):
        results = audit(DOC)
        singles = {k: set(dialogue.close([k])) for k in DOC}
        self.assertEqual(len(results), 61)
        self.assertEqual(sum(map(len, singles.values())), 177)
        self.assertEqual(sum(bool(row.absent) for row in results.values()), 36)
        self.assertEqual({k for k, row in results.items()
                          if not row.absent and len(RULES[k].premises) > 1},
                         {"title", "birth", "passion", "united", "honour"})
        for key, rule in RULES.items():
            self.assertIsNone(results[key].counterexample)
            self.assertEqual(results[key].guards, tuple(p for p in rule.premises if
                             all(p not in facts or rule.conclusion in facts
                                 for facts in singles.values())))
        self.assertEqual(results["title"].guards, (W,))

    def test_mixed_unions_and_intersections(self):
        signs = set(dialogue.close(list(DOC)))
        self.assertEqual(len(signs), 65)
        results = {q: lattice_test(DOC, q) for q in signs}
        self.assertEqual({q for q, r in results.items() if not r.exact}, {
            W, Q, "suffered(word,human)", "proceeds(spirit,word)", "proceeds(spirit,father)"})
        self.assertFalse(any(r.outside_proves for r in results.values()))
        self.assertEqual(sum(r.exact and q not in r.coordinates for q, r in results.items()), 19)
        for q, result in results.items():
            if result.exact:
                self.assertTrue(result.coordinates)
        denial = "!count(principles,two)"
        count = "count(principles,one)"
        joint = "jointorigin(spirit,father,word)"
        self.assertEqual(results[denial].coordinates, {count, joint})
        self.assertTrue({denial, denial[1:]}.isdisjoint(closure({joint})))
        self.assertIn(denial, closure({count}))
        narrow = lattice_test(dict(DOC, Augustine5={count}), denial)
        self.assertTrue(narrow.exact)
        self.assertEqual(narrow.coordinates, {count})

    def test_extremes_against_all_expressions_on_three_documents(self):
        # Close pairs of (input, reported bit) under both operations until stable.
        # Every possible document has just two grants available in this trial.
        for premises in [(("p", "r"),), (("p",), ("r",)), ((),)]:
            rules = {i: Rule(body, "q", "") for i, body in enumerate(premises)}
            for rows in product(subsets(("p", "r")), repeat=3):
                states = {(s, "q" in closure(s, rules)) for s in rows} | {(frozenset(), False)}
                while True:
                    updates = set()
                    for (a, x), (b, y) in product(states, repeat=2):
                        updates.update(((a | b, x or y), (a & b, x and y)))
                    if updates <= states:
                        break
                    states.update(updates)
                exact = all(bit == ("q" in closure(s, rules)) for s, bit in states)
                self.assertEqual(lattice_test(dict(enumerate(rows)), "q", rules).exact, exact)

    def test_experimental_bridge_changes_no_singleton(self):
        head = "sameessence(spirit,father)"
        bridge = Rule(("coworship(spirit)", "!created(spirit)"), head, "trial only")
        rules = dict(RULES, bridge=bridge)
        changes = {k: r.counterexample for k, r in audit(DOC, rules).items()
                   if r.counterexample is not None}
        self.assertEqual(changes, {"bridge": ("381", "382")})
        self.assertNotIn("bridge", RULES)
        for k, grants in DOC.items():
            self.assertEqual(closure(grants, rules), set(dialogue.close([k])))
        winners = set()
        for a, b in combinations(DOC, 2):
            original = set(dialogue.close([a, b]))
            delta = closure(set(DOC[a]) | set(DOC[b]), rules) - original
            if delta:
                self.assertEqual(delta, {head})
                winners.add(frozenset((a, b)))
        self.assertEqual(winners, {frozenset(("381", k)) for k in ("382", "Quicumque")})

    def test_equivalence_including_cycles_and_empty_bodies(self):
        rules = {"cycle": Rule(("q",), "p", ""), "back": Rule(("p",), "q", ""),
                 "pair": Rule(("q", "!p"), "r", "")}
        for a, b in product(subsets(("p", "q", "!p", "r")), repeat=2):
            result = audit({"A": a, "B": b}, rules)
            self.assertEqual(all(x.counterexample is None for x in result.values()),
                             closure(a | b, rules) == closure(a, rules) | closure(b, rules))
        rules["fact"] = Rule((), "q", "")
        self.assertEqual(audit({}, rules)["fact"].counterexample, ())
        self.assertEqual(closure([], rules), {"p", "q"})
        basis = supports(("p", "!p"), rules)
        self.assertEqual(basis.requirements["r"], {frozenset({"!p"})})
        self.assertEqual(basis.report(["p"], ["q"]), basis.report([], ["q"]))


class PoolingTests(unittest.TestCase):
    def test_residuals_are_exactly_the_rows(self):
        for grants, expected in [((C, I, D), 8), ((C, I, D, N), 16),
                                 ((C, I, D, W), 8), ((C, I, D, W, N), 16)]:
            states = subsets(grants)
            basis = supports(grants)
            known = {s: dialogue.close(local=dict.fromkeys(s, "trial")) for s in states}
            sizes = []
            for queries in ((Q,), (Q, C), (Q, C, I)):
                # Compare partitions, not only the number of classes.
                messages = {s: basis.report(s, queries) for s in states}
                rows = {s: tuple(dialogue.status(known[s | x], q)
                                 for x in states for q in queries) for s in states}
                for a, b in product(states, repeat=2):
                    self.assertEqual(messages[a] == messages[b], rows[a] == rows[b])
                sizes.append(len(set(messages.values())))
            self.assertEqual(sizes[0], expected)
            if len(grants) == 5:
                self.assertEqual(sizes, [16, 20, 28])
                self.assertEqual(basis.requirements[Q], {frozenset((D, W)), frozenset((C, I, D))})
                self.assertRaises(ValueError, basis.report, ["unavailable"], [Q])


class EditorialTests(unittest.TestCase):
    def test_shared_convention_separates_even_when_local_ties_exist(self):
        count = "count(principles,one)"
        joint = "jointorigin(spirit,father,word)"
        local = {
            "Augustine5": {"narrow": {count}, "collective": set(DOC["Augustine5"])},
            "Quicumque": {"narrow": set(DOC["Quicumque"]), "collective": set(DOC["Quicumque"]) | {joint}},
        }
        ties = {}
        for key, mappings in local.items():
            a, b = (assess(q, mappings).verdicts for q in (count, joint))
            ties[key] = [{"policy": k} for k in mappings if a[k] == b[k]]
        self.assertEqual(ties, {"Augustine5": [{"policy": "collective"}],
                                "Quicumque": [{"policy": "narrow"}]})
        self.assertEqual(obstruction(ties), tuple(ties))
        independent = [[{key: option["policy"]} for option in family] for key, family in ties.items()]
        self.assertEqual(len(compatible(independent)), 1)

    def test_pairwise_compatible_no_global_assignment(self):
        constraints = {
            "creed": [{"contributors": 2}],
            "count": [{"principles": 1}],
            "editor": [{"contributors": n, "principles": n} for n in (1, 2)],
        }
        for pair in combinations(constraints.values(), 2):
            self.assertTrue(compatible(pair))
        self.assertEqual(obstruction({**constraints, "irrelevant": [{}]}), tuple(constraints))
        constraints["editor"].append({"contributors": 2, "principles": 1})
        self.assertIsNone(obstruction(constraints))
        self.assertEqual(compatible([]), {frozenset()})
        self.assertFalse(compatible([[]]))

    def test_counting_relative_to_a_criterion(self):
        father, son, spirit = map(Term, ("father", "word", "spirit"))
        participants = frozenset((father, son))
        axis = Term("principles")
        frame = CountFrame(axis, spirit, "eternal procession", participants)
        personal = Count(frame, [{father}, {son}])
        common = Count(frame, [participants])
        self.assertEqual((personal.number, common.number), (2, 1))
        self.assertTrue(personal.refines(common))
        self.assertFalse(common.refines(personal))
        self.assertTrue(common.certifies([father]) and common.certifies([son]))
        self.assertTrue(personal.certifies([father, son]))
        self.assertFalse(personal.certifies([son, son]))
        self.assertFalse(common.certifies([spirit]))
        for malformed in ([set(), participants], [{father}], [participants, {son}]):
            self.assertRaises(ValueError, Count, frame, malformed)
        mission = CountFrame(axis, spirit, "temporal mission", participants)
        self.assertRaises(ValueError, personal.refines, Count(mission, [participants]))
        self.assertRaises(ValueError, CountFrame, father, spirit, "trial", participants)
        self.assertRaises(ValueError, CountFrame, axis, spirit, "trial", {father, Term("divine")})
        self.assertTrue(Count(CountFrame(axis, spirit, "trial", set()), []).certifies([]))
