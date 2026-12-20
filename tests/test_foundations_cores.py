"""Finite checks of the source-only fork in docs/laws/Patterns.md."""

import unittest
from itertools import product
from pathlib import Path

from casaubon.explore import Model, core


class QueryLawTests(unittest.TestCase):
    root = Path(__file__).resolve().parents[1]

    def test_witness_laws_and_inequality_boundary(self):
        module = self.root / "agda/Patterns.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        _, schema, body = source.partition("\nmodule Conjunctive ")
        self.assertTrue(schema, "missing Conjunctive query schema")
        laws, example, fork = body.partition("\nmodule SourceFork where")
        self.assertTrue(example, "missing SourceFork model")
        laws = " ".join(laws.split())
        fork = " ".join(fork.split())
        self.assertIn("Holds M ρ (p ∧ q) = Holds M ρ p × Holds M ρ q", laws)
        self.assertIn("transport : (M ⇒ N) → {q : Query} → Witness M q → Witness N q", laws)
        self.assertIn("equivalent : ProductRetract.Retract N M → (q : Query) → "
                      "(Witness M q → Witness N q) × (Witness N q → Witness M q)", laws)
        self.assertIn("returns : (k : ProductRetract.Retract N M) {q : Query} "
                      "(w : Witness N q) → ∀ s x → assign (transport (project k) "
                      "(transport (include k) w)) s x ≡ assign w s x", laws)
        self.assertIn("fork = named tt x ∧ atom tt (ends x y) ∧ atom tt (ends x z)", fork)
        self.assertIn("merged : Witness small (fork ∧ equal {tt} y z)", fork)
        self.assertIn("distinct : assign original tt y ≢ assign original tt z", fork)
        self.assertIn("no-distinct : (w : Witness small fork) → "
                      "assign w tt y ≢ assign w tt z → ⊥", fork)
        self.assertIn("lost : assign (transport up compressed) tt z ≢ assign original tt z", fork)

    def test_documented_query_client(self):
        guide = self.root / "docs/laws/Patterns.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        intro, heading, section = article.partition("## Do two recipient variables require two recipients?")
        self.assertTrue(heading, "missing two-recipient example")
        self.assertIn("(#do-two-recipient-variables-require-two-recipients)", intro)
        self.assertIn("(../../tests/test_foundations_cores.py)", section)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_cores", section)
        self.assertIn("agda --no-libraries --safe --without-K Recipients.agda", section)
        _, start, rest = section.partition("```agda\n")
        self.assertTrue(start)
        client, end, _ = rest.partition("```")
        self.assertTrue(end)
        self.assertIn("module Recipients where", client)
        self.assertIn("back = transport up merged", client)
        self.assertIn("same = snd (valid back)", client)
        self.assertIn("returned = returns (ProductRetract.from-core core) merged tt", client)
        self.assertIn("failure = no-distinct", client)


def witnesses(model):
    """One environment for x = source, E(x,y) and E(x,z)."""
    edges = model.relations["E"]
    return {(x, y, z) for x, y, z in product(model.vertices, repeat=3)
            if x == model.names["source"] and (x, y) in edges and (x, z) in edges}


def homs(left, right):
    for images in product(right.vertices, repeat=len(left.vertices)):
        f = dict(zip(left.vertices, images))
        if all(f[v] == right.names[n] for n, v in left.names.items()) and all(
            (f[x], f[y]) in right.relations["E"] for x, y in left.relations["E"]
        ):
            yield f


class SourceForkTests(unittest.TestCase):
    def setUp(self):
        self.fork = Model(tuple("abc"), {"E": {("a", "b"), ("a", "c")}}, {"source": "a"})
        self.edge = Model(tuple("ab"), {"E": {("a", "b")}}, {"source": "a"})

    def test_transport_and_retraction(self):
        large, small = self.fork, self.edge
        self.assertEqual(witnesses(large), {("a", y, z) for y in "bc" for z in "bc"})
        self.assertEqual(witnesses(small), {("a", "b", "b")})
        self.assertEqual({w for w in witnesses(large) if w[1] == w[2]},
                         {("a", "b", "b"), ("a", "c", "c")})
        for left, right, count in ((large, large, 4), (large, small, 1),
                                   (small, large, 2), (small, small, 1)):
            maps = list(homs(left, right))
            self.assertEqual(len(maps), count)
            for f in maps:
                for x, y, z in witnesses(left):
                    self.assertIn((f[x], f[y], f[z]), witnesses(right))
                    if y == z:
                        self.assertEqual(f[y], f[z])

        down, = homs(large, small)
        self.assertEqual(down, {"a": "a", "b": "b", "c": "b"})
        self.assertEqual(core(large), (small, down))
        for up in homs(small, large):
            self.assertEqual([down[up[v]] for v in small.vertices], list(small.vertices))
        self.assertEqual(list(homs(small, small)), [{"a": "a", "b": "b"}])

    def test_inequality_and_recipient_names(self):
        def distinct(model):
            return {(x, y, z) for x, y, z in witnesses(model) if y != z}

        self.assertEqual(distinct(self.fork), {("a", "b", "c"), ("a", "c", "b")})
        self.assertEqual(distinct(self.edge), set())
        # Holding both recipients fixed prevents the same collapse.
        named = Model(self.fork.vertices, self.fork.relations,
                      {"source": "a", "son": "b", "spirit": "c"})
        self.assertEqual(list(homs(named, named)), [{"a": "a", "b": "b", "c": "c"}])
        self.assertEqual(distinct(core(named)[0]), distinct(self.fork))

        # Keeping the two predicates separate also forces each target.
        separate = Model(self.fork.vertices, {"G": {("a", "b")}, "P": {("a", "c")}},
                         self.fork.names)
        self.assertEqual(core(separate), (separate, {v: v for v in separate.vertices}))
