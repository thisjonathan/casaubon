"""Rebuild the two-skeleton from common grants, without the atlas support index."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import unittest

from casaubon import agreement, dialogue, theory, visualize
from casaubon.corpus import DOCS

GRANTS = {k: frozenset(d.claims) for k, d in DOCS.items()}
P, T, M = "suffered(word,human)", "theotokos(mary)", "mind(word)"
CYCLE = set(combinations(sorted(("Gregory101", "Cyril12", "553")), 2))


@cache
def close(grants):
    return frozenset(dialogue.close([], dict.fromkeys(grants, "topology check")))


def skeleton(grants, verdicts=False):
    result = defaultdict(set)
    for size in (1, 2, 3):
        for face in combinations(sorted(grants), size):
            raw = [grants[k] for k in face]
            shared = (frozenset.intersection(*map(close, raw)) if verdicts
                      else close(frozenset.intersection(*raw)))
            for q in shared:
                result[q].add(face)
    return {q: frozenset(faces) for q, faces in result.items()}


def dimension(columns):
    """Reduce binary vectors stored as integers, starting at the low bit."""
    basis = {}
    for x in columns:
        while x:
            i = x & -x
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


@cache
def measure(faces):
    vertices, edges, triangles = [[f for f in faces if len(f) == n] for n in (1, 2, 3)]
    def vector(row, indices):
        return sum(1 << indices.index(i) for i in row)

    d1 = [vector(combinations(e, 1), vertices) for e in edges]
    d2 = [vector(combinations(t, 2), edges) for t in triangles]
    rank = dimension(d2)
    cycle = "absent"
    if CYCLE <= faces:
        cycle = ("boundary" if dimension([*d2, vector(CYCLE, edges)]) == rank else "nonzero")
    return len(edges) - dimension(d1) - rank, cycle


def image_rank(small, large):
    """Rank on H₁ for an inclusion of two-skeleta, over the two-element field."""
    if not small <= large:
        raise ValueError("The map must include every face")
    edges = {f for f in small if len(f) == 2}
    cycles = len(edges) - agreement.rank(map(set, edges))
    # Project large boundaries to the edges missing from small. The kernel
    # consists exactly of large boundaries that are cycles in small.
    boundaries = agreement.boundaries(large)
    return cycles - agreement.rank(boundaries) + agreement.rank(b - edges for b in boundaries)


class PresentationTriples(unittest.TestCase):
    birth = "born(child,mary,human)"
    spirit = ("sameessence(word,father)", "!created(spirit)", "proceeds(spirit,father)")

    def test_triples_and_least_presentations(self):
        least = {}
        for k, grants in GRANTS.items():
            closed = close(grants)
            least[k] = closed - {rule.conclusion for rule in dialogue.RULES.values()
                                 if closed.issuperset(rule.premises)}
            self.assertLessEqual(least[k], grants)
            self.assertEqual(close(least[k]), closed)
        self.assertEqual(sum(len(close(GRANTS[k]) - least[k]) for k in least), 66)
        roots, direct, full = skeleton(least), skeleton(GRANTS), skeleton(GRANTS, True)
        self.assertEqual(len(full), 65)
        for q in full:
            self.assertLessEqual(roots[q], direct[q])
            self.assertLessEqual(direct[q], full[q])
        spirit_roots, spirit_full = (frozenset().union(*(s[q] for q in self.spirit))
                                     for s in (roots, full))
        self.assertEqual(image_rank(spirit_roots, spirit_full), 1)
        self.assertEqual(agreement.triangle_class(spirit_roots, ("381", "382", "Quicumque")),
                         "nonzero")

        counts, patterns = Counter(), Counter()
        replaced = []
        for a, b, c in combinations(sorted(full), 3):
            g = direct[a] | direct[b] | direct[c]
            v = full[a] | full[b] | full[c]
            source, target = measure(g)[0], measure(v)[0]
            rank = image_rank(g, v) if source and target else 0
            counts[source, target, rank] += 1
            if source and target and not rank:
                replaced.append((a, b, c))
            # The inclusion from the least presentation factors through g.
            if rank and image_rank(roots[a] | roots[b] | roots[c], v):
                pairs = [tuple(sorted(d for d in GRANTS if (d,) in full[x] & full[y]))
                         for x, y in combinations((a, b, c), 2)]
                patterns[tuple(sorted(pairs))] += 1
        self.assertEqual(counts, {(0, 0, 0): 43266, (1, 1, 1): 246, (1, 0, 0): 144,
                                  (0, 1, 0): 23, (1, 1, 0): 1})
        self.assertEqual(replaced, [(self.birth, M, P)])
        self.assertEqual(sum(patterns.values()), 213)
        self.assertEqual(sorted(patterns.values()), [1, 4, 4, 6, 78, 120])
        self.assertEqual(patterns[(("381",), ("382",), ("Quicumque",))], 1)

    def test_the_two_triangles(self):
        for gregory, cyril in ((False, False), (True, False), (False, True), (True, True)):
            trial = GRANTS.copy()
            if gregory:
                trial["Gregory101"] |= {"crucified(word,human)"}
            if cyril:
                trial["431"] |= {M}
            g, v = (s[self.birth] | s[M] | s[P] for s in
                    (skeleton(trial), skeleton(trial, True)))
            self.assertEqual((measure(g)[0], measure(v)[0]), (1 - gregory, 1 - cyril))
            if not (gregory or cyril):
                old = ("Gregory101", "Cyril12", "553")
                new = ("431", "451", "553")
                self.assertEqual([agreement.triangle_class(s, old) for s in (g, v)],
                                 ["nonzero", "boundary"])
                self.assertEqual([agreement.triangle_class(s, new) for s in (g, v)],
                                 ["absent", "nonzero"])

    def test_reverse_birth_as_an_additional_rule(self):
        # One new head suffices. Reclose under the old rules after adding it.
        extended = {k: close(grants) for k, grants in GRANTS.items()}
        for k, facts in extended.items():
            if {"sameperson(child,word)", "born(word,mary,human)"} <= facts:
                extended[k] = close(facts | {self.birth})
        changes = {k: facts - close(GRANTS[k]) for k, facts in extended.items()
                   if facts != close(GRANTS[k])}
        self.assertEqual(changes, {"553": {self.birth}})
        v = skeleton(extended, True)
        union = v[self.birth] | v[M] | v[P]
        self.assertIn(("431", "451", "553"), v[self.birth])
        self.assertEqual(measure(union)[0], 0)

    def test_widening_the_quicumque(self):
        trial = GRANTS.copy()
        for expected in ("nonzero", "boundary"):
            for faces in (skeleton(trial), skeleton(trial, True)):
                union = frozenset().union(*(faces[q] for q in self.spirit))
                self.assertEqual(agreement.triangle_class(union, ["381", "382", "Quicumque"]),
                                 expected)
                self.assertEqual(measure(union)[0], int(expected == "nonzero"))
            trial["Quicumque"] |= {self.spirit[0]}


class SimultaneousAgreement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = visualize.build_data("topology")["topology"]

    def check_layer(self, layer, faces):
        self.assertEqual(len(faces), 65)
        self.assertFalse(any(measure(xs)[0] for xs in faces.values()))
        census = []
        for p, q in combinations(sorted(faces), 2):
            n, _ = measure(faces[p] | faces[q])
            if n:
                census.append(dict(claims=[p, q], betti1=n))
        self.assertEqual(layer["nonzero"], census)
        for ex, diagram in zip(self.model["examples"], layer["diagrams"], strict=True):
            p, q = ex["claims"]
            union = faces[p] | faces[q]
            n, cycle = measure(union)
            self.assertEqual(n, diagram["betti1"])
            self.assertEqual(n, diagram["kernel"])
            if "triangle" in diagram:
                self.assertEqual(cycle, diagram["triangle"])
            local = frozenset(f for f in union if set(f) <= set(ex["witnesses"]))
            self.assertEqual(measure(local)[0], diagram["local"])
        n, cycle = measure(faces[P] | faces[T] | faces[M])
        self.assertEqual(layer["triple"], dict(betti1=n, triangle=cycle))

    def test_census_accepts_one_shot_families_and_facets(self):
        basis = theory.supports(frozenset.union(*GRANTS.values())).requirements
        families = {q: faces for q, supports in basis.items()
                    if (faces := agreement.complex_data(GRANTS, supports)["facets"])}
        self.assertEqual(len(families), 65)
        expected = [{"claims": [M, P], "betti1": 1}, {"claims": [P, T], "betti1": 1}]
        self.assertEqual(agreement.census(families), expected)
        for constructor in (lambda fs: list(map(iter, fs)), iter, lambda fs: map(iter, fs)):
            self.assertEqual(agreement.census({q: constructor(f) for q, f in families.items()}),
                             expected)

    def test_full_census_under_all_edits(self):
        self.assertEqual(self.model["pairs"], 2080)
        self.assertEqual(len(self.model["trials"]), 64)
        edits = [("553", T), ("Cyril12", P), ("1994", T), ("Gregory101", P)]
        self.assertEqual(list(self.model["withdrawals"]), edits)
        self.assertEqual(self.model["addition"], ("Cyril12", T))
        self.assertEqual(self.model["council"], ("553", P))
        checked = set()
        for mask, trial in enumerate(self.model["trials"]):
            with self.subTest(mask=mask):
                grants = GRANTS.copy()
                for i, (key, sign) in enumerate(edits):
                    if mask & (1 << i):
                        grants[key] -= {sign}
                if mask & 16:
                    grants["Cyril12"] |= {T}
                if mask & 32:
                    grants["553"] |= {P}
                changes = {k: sorted(close(xs) ^ close(GRANTS[k])) for k, xs in grants.items()
                           if close(xs) != close(GRANTS[k])}
                expected = {}
                if mask & 8:
                    expected["Gregory101"] = [P]
                if mask & 16:
                    expected["Cyril12"] = [T]
                self.assertEqual(changes, expected)
                self.assertEqual(trial["changes"], changes)
                self.check_layer(trial["proofs"], skeleton(grants))
                layer = self.model["verdicts"][trial["verdicts"]]
                self.assertFalse(layer["nonzero"])
                if mask & 24 not in checked:
                    self.check_layer(layer, skeleton(grants, True))
                    checked.add(mask & 24)
                self.assertEqual(trial["verdicts"], self.model["trials"][mask & 24]["verdicts"])

    def test_cyril_and_gregory(self):
        layers = [t["proofs"] for t in self.model["trials"]]
        self.assertEqual([len(x["nonzero"]) for x in layers[:8]], [2, 6, 0, 4, 2, 1, 0, 0])
        self.assertEqual(layers[0]["nonzero"], [dict(claims=[M, P], betti1=1),
                                                dict(claims=[P, T], betti1=1)])
        self.assertEqual(layers[0]["triple"], dict(betti1=1, triangle="nonzero"))
        self.assertEqual([r["triangle"] for r in layers[0]["diagrams"][:2]], ["nonzero"] * 2)
        self.assertEqual(layers[1]["diagrams"][0]["triangle"], "absent")
        self.assertEqual(layers[1]["diagrams"][0]["local"], 1)
        self.assertFalse(layers[8]["nonzero"])
        self.assertEqual(layers[16]["nonzero"], [dict(claims=[M, P], betti1=1)])
        self.assertEqual(layers[16]["triple"], dict(betti1=0, triangle="boundary"))

    def test_same_verdicts_broken_side_or_filled_face(self):
        for i, status, rank in ((0, "nonzero", 1), (2, "absent", 0), (32, "boundary", 0)):
            trial = self.model["trials"][i]
            self.assertEqual(trial["changes"], {})
            for diagram in trial["proofs"]["diagrams"][:2]:
                self.assertEqual((diagram["triangle"], diagram["betti1"]), (status, rank))
                self.assertEqual(any(set(visualize.TRIANGLE) <= set(face)
                                     for face in diagram["facets"][0]), i == 32)

    def test_which_single_witness_fills_the_old_cycle(self):
        # The vocabulary comes from supports. Reconstruct the faces independently
        # by closing intersections, then test the original boundary vector.
        basis = theory.supports(frozenset.union(*GRANTS.values())).requirements
        leaves = sorted(set().union(*(s for q in (P, T, M) for s in basis[q])))
        self.assertEqual(len(leaves), 9)
        cross = "crucified(word,human)"
        fillings = {T: 0, M: 0}
        for n in range(len(leaves) + 1):
            for selected in combinations(leaves, n):
                extra = frozenset(selected)
                faces = skeleton(dict(GRANTS, extra=extra))
                for q in (T, M):
                    _, cycle = measure(faces[P] | faces[q])
                    fills = {P, cross, q} <= extra
                    self.assertEqual(cycle, "boundary" if fills else "nonzero", (q, selected))
                    fillings[q] += fills
        self.assertEqual(fillings, {T: 64, M: 64})

    def test_fill_through_another_vertex(self):
        rim = (("a", "b"), ("b", "c"), ("a", "c"))
        cone = tuple((*e, "d") for e in rim)
        self.assertEqual(agreement.triangle_class(rim, "abc"), "nonzero")
        self.assertEqual(agreement.triangle_class(cone, "abc"), "boundary")
        self.assertEqual(agreement.triangle_class(rim, iter("cba")), "nonzero")
        self.assertEqual(agreement.triangle_class(iter(cone), iter("abc")), "boundary")
        self.assertEqual(agreement.triangle_class(iter(rim), iter("abd")), "absent")
        with self.assertRaises(ValueError):
            agreement.triangle_class(rim, iter("aba"))
        with self.assertRaises(ValueError):
            agreement.census({"p": rim, "q": cone})
        # Four intersection components with no parallel columns still give a cycle.
        self.assertEqual(agreement.incidence((("a", "b"), ("c", "d")),
                                             (("b", "c"), ("a", "d")))["kernel"], 1)
