"""Recover the two ordered targets of the source-only fork."""

import unittest
from itertools import combinations, permutations, product
from pathlib import Path


class SeparatingQuestionsTests(unittest.TestCase):
    def test_fork_questions(self):
        edges = {("a", "b"), ("a", "c")}
        targets = sorted(y for x, y in edges if x == "a")
        rows = {(y, z): (y, z, y == z) for y, z in product(targets, repeat=2)}
        self.assertEqual(len(rows), 4)
        mixed = [o for o in rows if o[0] != o[1]]
        self.assertEqual(mixed, [("b", "c"), ("c", "b")])
        self.assertEqual({rows[o][2] for o in mixed}, {False})
        self.assertEqual({o[0] for o in mixed}, {"b", "c"})
        down = {"a": "root", "b": "leaf", "c": "leaf"}
        self.assertEqual({down[o[0]] for o in mixed}, {"leaf"})
        for size in range(4):
            for keys in combinations(range(3), size):
                observed = {o: tuple(row[k] for k in keys) for o, row in rows.items()}
                records = sorted(set(observed.values()))
                self.assertEqual(len(records) == len(rows), size >= 2)
                if size < 2:
                    # Even unrestricted functions of reachable records fail.
                    for outputs in product(rows, repeat=len(records)):
                        decode = dict(zip(records, outputs))
                        self.assertTrue(any(decode[r] != o for o, r in observed.items()))
                    continue

                for order in permutations(rows):
                    for origin, record in observed.items():
                        candidate = order[0]
                        for other in order[1:]:
                            i = next(i for i in range(size)
                                     if observed[candidate][i] != observed[other][i])
                            if record[i] != observed[candidate][i]:
                                candidate = other
                        self.assertEqual(candidate, origin)

    def test_article_and_checked_statement(self):
        root = Path(__file__).resolve().parents[1]
        proof = root / "agda/Recovery.agda"
        article = root / "docs/laws/Patterns.md"
        imports = root / "agda/All.agda"
        for path in (proof, article, imports):
            self.assertTrue(path.is_file())
        self.assertIn("import Recovery", imports.read_text(encoding="utf-8").splitlines())
        _, marker, body = proof.read_text(encoding="utf-8").partition("module SeparatingQuestions ")
        self.assertTrue(marker, "missing bounded origin decoder")
        guide = article.read_text(encoding="utf-8")
        self.assertIn("Separation.ResilientObservations", body)
        law = "(Separates → Decoder) × (Decoder → Separates)"
        self.assertIn(law, " ".join(body.split()))
        self.assertIn(law, guide)
        self.assertIn("plan : Plan (length xs)", body)
        self.assertIn("module MixedRecipients where", body)
        self.assertIn("run SourceFork.down tt", body)
        for name in ("boundedRecovery", "indistinguishable", "ordered", "merged"):
            self.assertRegex(body, rf"(?m)^ +{name} : ")
            self.assertIn(f"`{name}`", guide)

        _, marker, adaptive = body.partition("module AdaptiveQuestions ")
        self.assertTrue(marker, "missing bounded pair decision")
        for name in ("Tree", "SamePath", "Solution", "decideDepth"):
            self.assertRegex(adaptive, rf"(?m)^ +(?:data |record )?{name} : ")
            self.assertIn(f"`{name}`", guide)
        self.assertIn("Decide (Solution budget)", adaptive)
        self.assertIn("module AdaptiveFork where", adaptive)
        for name in ("oneFails", "twoSuffice", "partialSuffices"):
            self.assertRegex(adaptive, rf"(?m)^  {name} : succeeds ")
        self.assertIn("`AdaptiveFork`", guide)
        self.assertIn("four distinct paths", " ".join(guide.split()))

    def test_checked_fork_answers(self):
        proof = Path(__file__).resolve().parents[1] / "agda/Recovery.agda"
        self.assertTrue(proof.is_file())
        _, marker, fork = proof.read_text(encoding="utf-8").partition("module AdaptiveFork where")
        self.assertTrue(marker)
        lines = [line.strip() for line in fork.splitlines()]
        self.assertIn("row x = answer firstB x , answer bothB x , answer firstCsecondB x", lines)
        for origin, answers in (("bb", "true , true , false"),
                                ("bc", "true , false , false"),
                                ("cb", "false , false , true"),
                                ("cc", "false , false , false")):
            self.assertIn(f"{origin}Answers : row {origin} ≡ ({answers})", lines)
            self.assertIn(f"{origin}Answers = refl", lines)
        self.assertIn("module Both = Trial ((bb , bc) ∷ (bb , cb) ∷ [])", lines)
        self.assertIn("bothSuffices : succeeds (Both.decideDepth 1) ≡ true", lines)
        self.assertIn("bothSuffices = refl", lines)

    def test_adaptive_fork(self):
        origins = tuple(product("bc", repeat=2))
        pairs = tuple(combinations(origins, 2))
        keys = range(3)

        def answers(y, z, b="b", c="c"):
            return y == b, y == z == b, y == c and z == b

        rows = {o: answers(*o) for o in origins}
        for i, j in combinations(keys, 2):
            self.assertEqual(len({(r[i], r[j]) for r in rows.values()}), 3)

        def possible(table, required, depth):
            if not required:
                return True
            if not depth:
                return False
            return any(all(possible(table, [(x, y) for x, y in required
                                            if table[x][k] == table[y][k] == bit],
                                    depth - 1)
                           for bit in (False, True)) for k in keys)

        # Enumerate syntax independently of the obligations, including early
        # leaves, repeated questions and branches reached by no origin.
        def trees(depth):
            yield None
            if depth:
                children = tuple(trees(depth - 1))
                yield from product(keys, children, children)

        def path(tree, row):
            if tree is None:
                return ()
            k, low, high = tree
            bit = row[k]
            return (bit,) + path(high if bit else low, row)

        witness = (0, (2, None, None), (1, None, None))
        self.assertEqual([path(witness, r) for r in rows.values()],
                         [(True, True), (True, False), (False, True), (False, False)])
        self.assertFalse(possible(rows, pairs, 1))
        self.assertTrue(possible(rows, pairs, 2))
        # bb and bc can share a leaf even though both must differ from cb.
        bb, bc, cb, _ = origins
        partial = [(bb, cb), (cb, bc)]
        self.assertTrue(possible(rows, partial, 1))
        self.assertFalse(possible(rows, partial + [(bb, bc)], 1))

        # Only the conjunction separates bb from both neighbours in one step.
        neighbours = [(bb, bc), (bb, cb)]
        self.assertTrue(possible(rows, neighbours, 1))
        unrestricted = {(y, z): (first, z == "b", third)
                        for (y, z), (first, _, third) in rows.items()}
        self.assertFalse(possible(unrestricted, neighbours, 1))

        down = {"b": "leaf", "c": "leaf"}
        projected = {(y, z): answers(down[y], down[z], down["b"], down["c"])
                     for y, z in origins}
        self.assertEqual(set(projected.values()), {(True, True, True)})
        self.assertFalse(possible(projected, [(bc, cb)], 2))
        for table in (rows, projected):
            for depth, count in enumerate((1, 4, 49)):
                paths = [{o: path(t, r) for o, r in table.items()} for t in trees(depth)]
                self.assertEqual(len(paths), count)
                for size in range(len(pairs) + 1):
                    for required in combinations(pairs, size):
                        expected = any(all(p[x] != p[y] for x, y in required) for p in paths)
                        self.assertEqual(possible(table, required, depth), expected,
                                         (table, required, depth))
