"""Recover ordered recipients or a specified target of editorial choices."""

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

    def test_target_recovery(self):
        root = Path(__file__).resolve().parents[1]
        proof = root / "agda/Recovery.agda"
        article = root / "docs/laws/Patterns.md"
        for path in (proof, article):
            self.assertTrue(path.is_file())
        _, marker, body = proof.read_text(encoding="utf-8").partition("module TargetRecovery ")
        self.assertTrue(marker, "missing decision for target recovery")
        guide = article.read_text(encoding="utf-8")
        for name in ("decode", "correct", "targetCriterion", "decideRecovery",
                     "signedObservation", "oppositeObservation", "omissionDecoded",
                     "unreachable", "noObservation", "hiddenConvention"):
            self.assertRegex(body, rf"(?m)^ +{name} : ")
        self.assertIn("decideRecovery n with decideDepth n", body)
        for name in ("TargetRecovery", "decideRecovery", "signedObservation", "cyril-birth"):
            self.assertIn(f"`{name}`", guide)
        self.assertIn("GrantSupports.inside", body)
        self.assertIn("GrantSupports.rebuild", body)

    def test_cyril_title_conventions(self):
        from functools import cache
        from casaubon import dialogue
        from casaubon.corpus import DOCS, RULES

        grants = dict(zip("IGBDOUSFC", (
            "sameperson(child,word)", "god(word)", "born(child,mary,human)",
            "!born(word,mary,divine)", "!originates(mary,divine)", "union",
            "suffered(child,human)", "!suffered(word,divine)", "count(subjects,one)",
        ), strict=True))
        self.assertEqual(set(grants.values()), DOCS["431"].claims.keys())
        title = "theotokos(mary)"
        routes = {}
        for rule in RULES.values():
            routes.setdefault(rule.conclusion, []).append(rule.premises)

        def close(direct, *lost):
            seeds = {g for key, g in grants.items() if key not in lost}
            if direct:
                seeds.add(title)
            known = dialogue.close(local=dict.fromkeys(seeds, "C"))

            # Every derivable sign is a seed or a rule head. Absence of
            # both signs thus encodes OPEN without enumerating ground atoms.
            @cache
            def derives(sign):
                return sign in seeds or any(all(map(derives, body))
                                            for body in routes.get(sign, ()))

            self.assertEqual(known.keys(), {s for s in seeds | routes.keys() if derives(s)})
            return frozenset(known)

        baseline = close(False)
        self.assertEqual(len(baseline), 14)
        self.assertEqual(baseline, close(True))
        records = {(key, direct): close(direct, key)
                   for key in grants for direct in (False, True)}
        self.assertEqual(len(records), 18)
        self.assertEqual(len(set(records.values())), 12)
        collisions = {(x, y) for x, y in combinations(records, 2) if records[x] == records[y]}
        self.assertEqual(collisions, {((k, False), (k, True)) for k in "DOUSFC"})
        for (lost, direct), record in records.items():
            self.assertEqual(set(grants.values()) - record, {grants[lost]})
            self.assertEqual(title in record, direct or lost not in "IGB")

        for withdrawal in grants:
            extended = set()
            for (lost, direct), record in records.items():
                after = close(direct, lost, withdrawal)
                verdict = dialogue.status(after, title)
                survives = direct or (lost not in "IGB" and withdrawal not in "IGB")
                self.assertEqual(verdict, "supported" if survives else "open")
                extended.add((record, verdict))
            self.assertEqual(len(extended), 18 if withdrawal in "IGB" else 12)

    def test_withdrawal_criterion(self):
        root = Path(__file__).resolve().parents[1]
        proof = root / "agda/Recovery.agda"
        guide = root / "docs/laws/Patterns.md"
        for path in (proof, guide):
            self.assertTrue(path.is_file())
        _, marker, body = proof.read_text(encoding="utf-8").partition("module BudgetWithdrawal ")
        self.assertTrue(marker, "missing bounded withdrawal criterion")
        for name in ("separate", "distinguish", "withdrawalCriterion"):
            self.assertRegex(body, rf"(?m)^ +{name} : ")
        self.assertIn("`withdrawalCriterion`", guide.read_text(encoding="utf-8"))

    def test_competing_birth_routes(self):
        from casaubon import certify, dialogue
        from casaubon.corpus import DOCS

        grants = dict(zip("IGBH", ("sameperson(child,word)", "god(word)",
                                   "born(child,mary,human)", "born(word,mary,human)"),
                          strict=True))
        title = "theotokos(mary)"
        registered = DOCS["431"].claims.keys()
        self.assertEqual(set(grants.values()) & registered, {grants[k] for k in "IGB"})
        self.assertNotIn(title, registered)

        def observe(withdrawn, direct):
            seeds = [g for k, g in grants.items() if k not in withdrawn]
            if direct:
                seeds.append(title)
            known = dialogue.close(local=dict.fromkeys(seeds, "C"))
            scope = certify._Scope("Trial", (), seeds)
            for sign in (title, "!" + title):
                self.assertEqual(sign in known, scope.proof(sign)[0])
            self.assertNotIn("!" + title, known)
            return dialogue.status(known, title)

        for eligible, expected, count in (("IGBH", {"G"}, 11),
                                          ("IBH", {"IH", "BH"}, 3),
                                          ("IB", set(), 0)):
            outcomes = {}
            for size in range(len(eligible) + 1):
                for lost in combinations(eligible, size):
                    pair = observe(lost, False), observe(lost, True)
                    outcomes["".join(lost)] = pair
                    survives = "G" not in lost and ("H" not in lost or not set(lost) & {"I", "B"})
                    self.assertEqual(pair, ("supported" if survives else "open", "supported"))
            self.assertEqual(len(outcomes), 2 ** len(eligible))
            self.assertEqual(outcomes[""], ("supported", "supported"))
            wins = [w for w, (a, b) in outcomes.items() if a != b]
            self.assertEqual(len(wins), count)
            cost = min(map(len, wins), default=None)
            self.assertEqual({w for w in wins if len(w) == cost}, expected)
