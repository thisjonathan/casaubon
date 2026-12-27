"""A local rule criterion, plus experiments in which the rule itself is at issue."""
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import agreement, dialogue, standpoints, theory, visualize
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.standpoints import Reader

P, T, M = visualize.PASSION, visualize.TITLE, visualize.MIND
K = "crucified(word,human)"
G = {k: frozenset(d.claims) for k, d in DOCS.items()}


def subsets(xs):
    for n in range(len(xs) + 1):
        for group in combinations(xs, n):
            yield frozenset(group)


def faces(facets):
    return {f for facet in facets for f in subsets(facet) if f}


class Presentations(unittest.TestCase):
    def test_rule_test_against_every_pair_of_inputs(self):
        # All Horn programs over two signs, including cycles and empty bodies.
        inputs = list(subsets("pq"))
        rules = [Rule(tuple(sorted(s)), q, "") for q, s in product("pq", inputs)]
        for names in subsets(range(len(rules))):
            program = {i: rules[i] for i in names}
            c = {s: theory.closure(s, program) for s in inputs}
            equal = [(a, b) for a, b in combinations(inputs, 2) if c[a] == c[b]]
            for x in inputs:
                self.assertTrue(all(c[a | x] == c[b | x] for a, b in equal))
                self.assertEqual(not theory.intersection_failures(x, program),
                                 all(c[a & x] == c[b & x] for a, b in equal))

    def test_all_retained_fragments(self):
        failed = {k: theory.intersection_failures(s) for k, s in G.items()}
        self.assertEqual({k for k, d in failed.items() if d},
                         {"381", "1994", "Cyril12", "553", "681", "Gregory101",
                          "John1526", "Quicumque"})
        self.assertIn("cross", failed["Gregory101"])
        for k, rules in failed.items():
            for rule in rules.values():
                a = frozenset(rule.premises)
                b = a | {rule.conclusion}
                def close(xs):
                    return set(dialogue.close([], dict.fromkeys(xs, "test")))
                self.assertEqual(close(a), close(b))
                self.assertNotEqual(close(a & G[k]), close(b & G[k]))
        # A retained premise may suffice via a different path.
        program = {"long": Rule(("a", "b"), "c", ""),
                   "short": Rule(("a",), "c", "")}
        self.assertFalse(theory.intersection_failures({"a", "c"}, program))

    def test_rule_acceptance_is_an_input(self):
        before = RULES.copy()
        both = Reader([K, P], ["cross"])
        short = Reader([K], ["cross"])
        strict = Reader([K], [])
        self.assertEqual(standpoints.compare(short, strict, P),
                         dict(editor="supported", left="supported", right="open", shared="open"))
        # One derives the sign and one grants it. The intersection has neither route.
        self.assertEqual(standpoints.compare(short, Reader(both.grants, []), P),
                         dict(editor="supported", left="supported", right="supported", shared="open"))
        self.assertEqual(standpoints.grounds([P, K], ["cross"], P),
                         {Reader([P], []), Reader([K], ["cross"])})
        self.assertEqual(standpoints.grounds([K], [], P), {Reader([K], [])})
        self.assertEqual(standpoints.grounds([K], ["cross"], "!" + P), set())
        with self.assertRaises(ValueError):
            Reader(["accept:cross"], [])
        with self.assertRaises(ValueError):
            Reader([], ["typo"])
        self.assertEqual(RULES, before)

    def test_multistep_permissions_match_deleting_rules(self):
        grants = {"god(word)", "sameperson(child,word)", "born(child,mary,human)",
                  "born(word,mary,human)", T}
        disputed = {"birth", "title"}
        supports = standpoints.grounds(grants, disputed, T)
        self.assertEqual(len(supports), 3)
        for xs, accepted in product(subsets(grants), subsets(disputed)):
            enabled = RULES.keys() - (disputed - accepted)
            self.assertEqual(T in Reader(xs, enabled).closure(),
                             any(s.grants <= xs and s.accepts <= accepted for s in supports))


class Dowker(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atlas = visualize.build_data("passage")
        cls.topo = cls.atlas["topology"]

    def test_edition_and_comparison(self):
        article = Path(__file__).resolve().parents[1] / "docs" / "atlas.html"
        self.assertEqual(article.read_bytes(), visualize.render(self.atlas).encode())
        full, short = self.atlas["passage"]["records"]
        for op in ("closure", "pooled"):
            self.assertEqual(full[op], short[op])
        self.assertEqual((full["common"], short["common"]), ([P], []))
        self.assertEqual((full["editorial"]["shared"], short["editorial"]["shared"]),
                         ("supported", "open"))

    def test_two_labels_on_the_same_support(self):
        basis = {"p": [{"a"}], "q": [{"a"}, {"b"}]}
        d = agreement.dowker({"x": {"a"}}, basis, ("p", "q"))
        self.assertEqual([c["claim"] for c in d["columns"]], ["p", "q"])
        self.assertEqual(d["dual"], ((0, 1),))
        self.assertEqual(d["nerve"], ((0,),))

    def test_incidence_and_replay_every_collapse(self):
        for d in self.topo["duals"]:
            columns = [set(c["witnesses"]) for c in d["columns"]]
            self.assertEqual({frozenset(columns[i]) for i in d["cover"]},
                             {frozenset(x) for x in columns if not any(x < y for y in columns)})
            for key, indices in (("dual", range(len(columns))), ("nerve", d["cover"])):
                expected = {s for s in subsets(range(len(indices)))
                            if s and set.intersection(*(columns[indices[i]] for i in s))}
                self.assertEqual(expected, faces(d[key]))
            remaining = faces(d["nerve"])
            for small, big in d["steps"]:
                f, g = frozenset(small), frozenset(big)
                self.assertIn(f, remaining)
                self.assertEqual(len(g), len(f) + 1)
                self.assertEqual({t for t in remaining if f < t}, {g})
                remaining -= {f, g}
            self.assertEqual(remaining, faces(d["remainder"]))

    def test_same_triangle_and_a_separate_point(self):
        row = self.topo["trials"][0]
        for i in row["supports"][:2]:
            d = self.topo["duals"][i]
            self.assertEqual(d["nerve"], ((0,), (1, 2), (1, 3), (2, 3)))
        d = self.topo["duals"][row["triple_supports"]]
        self.assertEqual(d["nerve"], ((0, 4), (1, 2), (1, 3, 4), (2, 3, 4)))
        self.assertEqual(d["remainder"], ((1, 2), (1, 4), (2, 4)))
        for row in self.topo["trials"]:
            for index, diagram in zip(row["supports"], row["proofs"]["diagrams"], strict=True):
                self.assertEqual(self.topo["duals"][index]["betti1"], diagram["betti1"])
            self.assertEqual(self.topo["duals"][row["triple_supports"]]["betti1"],
                             row["proofs"]["triple"]["betti1"])

    def test_documentary_scale(self):
        scale = self.atlas["passage"]["scale"]
        expected = {"clauses": [0, 0, 0], "xii": [1, 1, 1], "separate": [1, 1, 1],
                    "together": [0, 1, 0], "letter": [1, 1, 2],
                    "john4": [0, 1, 0], "chapters": [0, 1, 0], "john": [0, 0, 0]}
        self.assertEqual({k: v["ranks"] for k, v in scale.items()}, expected)
        # Compute faces from intersections without calling the support finder.
        for unit, ranks in expected.items():
            grants = G.copy()
            if unit == "clauses":
                grants["Cyril12"] = frozenset({P})
                grants["cross"] = frozenset({K})
            if unit == "separate":
                grants["first"] = frozenset({T})
            if unit == "together":
                grants["Cyril12"] |= {T}
            if unit == "letter":
                grants["Cyril12"] |= grants.pop("431")
            if unit in ("john4", "chapters", "john"):
                grants["IV.7"] = frozenset({P, K, T})
            if unit == "chapters":
                grants["III.6"] = frozenset({P, M})
            if unit == "john":
                grants["IV.7"] |= {P, M}
            self.assertEqual(len(grants), scale[unit]["count"])
            groups = ((P, T), (P, M), (P, T, M))
            families = [[] for _ in groups]
            for n in range(1, 4):
                for group in combinations(sorted(grants), n):
                    raw = frozenset.intersection(*(grants[k] for k in group))
                    consequences = dialogue.close([], dict.fromkeys(raw, "test"))
                    for family, qs in zip(families, groups):
                        if set(qs).intersection(consequences):
                            family.append(group)
            self.assertEqual([agreement.betti1(tuple(f)) for f in families], ranks)
