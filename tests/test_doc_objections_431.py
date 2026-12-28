"""Hypothetical objections against the selected Ephesus fragment."""
from collections import Counter
from inspect import signature
from itertools import combinations
import unittest

from casaubon import conflicts
from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import clashes, close, flip


class DocumentObjectionsTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(conflicts, "audit_objections", None)))
        self.audit = conflicts.audit_objections

    def test_all_signed_trials_and_grounds(self):
        report = self.audit("431", max_trials=98)
        self.assertEqual(report["baseline"], [])
        self.assertEqual(report["candidates"], 98)
        self.assertEqual(report["checked"], 98)
        self.assertFalse(report["truncated"])
        trials = report["trials"]
        vocabulary = set(DOCS["431"].claims)
        for rule in RULES.values():
            vocabulary.update(rule.premises)
            vocabulary.add(rule.conclusion)
        self.assertEqual(set(trials), vocabulary | {flip(p) for p in vocabulary})
        self.assertEqual(sum(bool(rows) for rows in trials.values()), 14)
        self.assertEqual(sum(map(len, trials.values())), 16)
        kinds = Counter()
        for literal, rows in trials.items():
            expected = clashes(close(["431"], {literal: "T"}))
            self.assertEqual([r["query"] for r in rows], sorted(expected))
            for row in rows:
                self.assertEqual(row, conflicts.analyze(
                    row["query"], docs=["431"], assumptions=[("T", literal)],
                    max_checks=4, max_pairs=4, explain_pooling=True, full_without=True))
                conflict, = row["conflicts"]
                self.assertFalse(conflict["pairs_truncated"])
                self.assertEqual(len(conflict["pairs"]), 1)
                kinds[conflict["kind"]] += 1
        self.assertEqual(kinds, {"direct": 9, "rule-mediated": 7})

        self.assertEqual([r["query"] for r in trials["count(subjects,two)"]],
                         ["count(subjects,one)", "count(subjects,two)"])
        title, = trials["!theotokos(mary)"]
        self.assertEqual(title["query"], "theotokos(mary)")
        clash, = title["conflicts"]
        self.assertEqual(clash["kind"], "rule-mediated")
        pair, = clash["pairs"]
        self.assertEqual(pair["query"]["proof"]["rule"], "title")
        self.assertEqual(pair["query"]["proof"]["premises"][0]["rule"], "birth")
        self.assertEqual(pair["opposite"]["members"], ["trial:T"])
        self.assertEqual(trials["crucified(word,human)"], [])

    def test_prefix_and_invalid_inputs(self):
        full = self.audit("431", max_trials=100)
        self.assertFalse(full["truncated"])
        prefix = self.audit("431", max_trials=97)
        self.assertEqual(prefix["max_trials"], 97)
        self.assertEqual(prefix["checked"], 97)
        self.assertTrue(prefix["truncated"])
        self.assertEqual(prefix["candidates"], 98)
        self.assertEqual(list(prefix["trials"].items()), list(full["trials"].items())[:97])
        for limit in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                self.audit("431", max_trials=limit)
        with self.assertRaises(ValueError):
            self.audit("unknown", max_trials=1)


class NamedObjectionTests(unittest.TestCase):
    title = "theotokos(mary)"
    birth = "born(word,mary,human)"
    trials = (("A", "!" + title), ("B", "!" + title))

    def setUp(self):
        self.assertIn("withdrawable_assumptions", signature(conflicts.preserving_repairs).parameters)
        self.pool = dict(docs=["431"], assumptions=self.trials, rules=["title"])

    def exhaustive(self, unit):
        # Recompute every closure, including strict supersets of successful cuts.
        grants = {p: ("431", p if unit == "grant" else locator)
                  for p, locator in DOCS["431"].claims.items()}
        keys = sorted(set(grants.values())) + ["title", "A", "B"]
        valid = {self.title: set(), self.birth: set()}
        checked = 0
        for size in range(len(keys) + 1):
            for row in combinations(keys, size):
                checked += 1
                drop = frozenset(row)
                known = {p for p, key in grants.items() if key not in drop}
                known.update(p for name, p in self.trials if name not in drop)
                while True:
                    more = {rule.conclusion for name, rule in RULES.items()
                            if name not in drop and set(rule.premises) <= known}
                    if more <= known:
                        break
                    known.update(more)
                if not any("!" + p in known for p in known):
                    for goal in valid.keys() & known:
                        valid[goal].add(drop)
        self.assertEqual(checked, 4096 if unit == "grant" else 64)
        return {goal: {s for s in cuts if not any(t < s for t in cuts)}
                for goal, cuts in valid.items()}

    def test_independent_denials(self):
        both = ((), (), ("A", "B"))
        rule = ((), ("title",), ())
        divinity = ((("431", "god(word)"),), (), ())
        for unit in ("passage", "grant"):
            oracle = self.exhaustive(unit)
            birth = (rule, divinity, both) if unit == "grant" else (rule, both)
            for goal, expected in ((self.title, (both,)), (self.birth, birth)):
                options = dict(self.pool, unit=unit, preserve=[goal])
                report = conflicts.preserving_repairs(**options, withdrawable_assumptions=["B", "A"])
                self.assertFalse(report["truncated"])
                self.assertEqual(report["baseline"], [self.title])
                self.assertEqual(report["withdrawable_assumptions"], ["A", "B"])
                self.assertEqual(report["repairs"], expected)
                self.assertEqual({frozenset(e + r + a) for e, r, a in report["repairs"]},
                                 oracle[goal])
                fixed = conflicts.preserving_repairs(**options)
                self.assertEqual(fixed, conflicts.preserving_repairs(
                    **options, withdrawable_assumptions=[]))
                self.assertNotIn("withdrawable_assumptions", fixed)
                self.assertEqual(fixed["repairs"], tuple((e, r) for e, r, a in expected if not a))
                only_a = conflicts.preserving_repairs(**options, withdrawable_assumptions=["A"])
                self.assertEqual(only_a["repairs"], tuple(row for row in expected if not row[2]))

    def test_omissions_and_limits(self):
        with self.assertRaises(ValueError):
            conflicts.preserving_repairs(**self.pool, withdrawable_assumptions=["C"])
        for unit in ("passage", "grant"):
            options = dict(self.pool, preserve=[self.birth], unit=unit,
                           withdrawable_assumptions=["A", "B"])
            edited = conflicts.preserving_repairs(**options, omissions=[("431", "god(word)")])
            self.assertEqual(edited["baseline"], [])
            self.assertEqual(edited["repairs"], (((), (), ()),))
            # A trial can restore an omitted grant and share a rule's name.
            restored = conflicts.preserving_repairs(
                **dict(options, assumptions=self.trials + (("title", "god(word)"),),
                       withdrawable_assumptions=["title"]),
                omissions=[("431", "god(word)")])
            self.assertEqual(restored["baseline"], [self.title])
            self.assertEqual(restored["repairs"], (((), (), ("title",)), ((), ("title",), ())))
            full = conflicts.preserving_repairs(**options)
            for budget, count in (("max_requirements", "requirement_checks"),
                                  ("max_combinations", "combination_checks")):
                limit = full[count]
                exact = conflicts.preserving_repairs(**options, **{budget: limit})
                self.assertEqual(exact["repairs"], full["repairs"])
                short = conflicts.preserving_repairs(**options, **{budget: limit - 1})
                self.assertTrue(short["truncated"])
                self.assertIsNone(short["repairs"])


class DocumentaryRepairTests(unittest.TestCase):
    docs = ("431", "Gregory101")
    title = "theotokos(mary)"
    human = "suffered(word,human)"
    identity = ("431", "sameperson(child,word)")
    gregory = ("Gregory101", human)
    omissions = (gregory, ("Gregory101", "!suffered(word,divine)"))

    def setUp(self):
        self.assertIn("preserve_by_document", signature(conflicts.preserving_repairs).parameters)
        self.goals = {doc: (self.title,) for doc in self.docs}
        self.pool = dict(docs=self.docs, assumptions=[("H", "!" + self.human)],
                         withdrawable_assumptions=["H"], rules=["passion"])

    def exhaustive(self, unit, omissions):
        grants = {d: [(p, (d, p if unit == "grant" else locator))
                      for p, locator in DOCS[d].claims.items() if (d, p) not in omissions]
                  for d in self.docs}
        keys = sorted({k for rows in grants.values() for _, k in rows}) + ["H", "passion"]

        def closure(seeds, drop):
            known = set(seeds)
            before = -1
            while len(known) != before:
                before = len(known)
                for name, rule in RULES.items():
                    if name not in drop and known.issuperset(rule.premises):
                        known.add(rule.conclusion)
            return known

        pooled, separate = set(), set()
        checked = 0
        for size in range(len(keys) + 1):
            for row in combinations(keys, size):
                checked += 1
                drop = frozenset(row)
                contexts = [{p for p, k in rows if k not in drop} for rows in grants.values()]
                trials = set() if "H" in drop else {"!" + self.human}
                known = closure(trials.union(*contexts), drop)
                if clashes(known) or self.title not in known:
                    continue
                # Smaller sets have already been checked for both requirements.
                if not any(cut < drop for cut in pooled):
                    pooled.add(drop)
                if all(self.title in closure(context, drop) for context in contexts):
                    if not any(cut < drop for cut in separate):
                        separate.add(drop)
        self.assertEqual(checked, 128 if unit == "passage" else 65536)
        return pooled, separate

    def test_title_survives_in_each_document(self):
        objection = ((), (), ("H",))
        suffering = ("431", "Cyril II, suffering")
        cases = [
            ("passage", (), [objection]),
            ("grant", (), [objection, ((self.gregory,), ("passion",), ()),
                           ((("431", "suffered(child,human)"), self.gregory), (), ())]),
            ("passage", self.omissions, [objection, ((), ("passion",), ()),
                                         ((suffering,), (), ())]),
        ]
        for unit, omitted, expected in cases:
            with self.subTest(unit=unit, omissions=omitted):
                options = dict(self.pool, omissions=omitted, unit=unit)
                pooled = conflicts.preserving_repairs(**options, preserve=[self.title])
                self.assertEqual(pooled, conflicts.preserving_repairs(
                    **options, preserve=[self.title], preserve_by_document={}))
                options["preserve_by_document"] = self.goals
                report = conflicts.preserving_repairs(**options)
                self.assertEqual(report["preserve_by_document"], self.goals)
                self.assertCountEqual(report["repairs"], expected)
                if unit == "passage":
                    self.assertEqual(len(pooled["repairs"]), 4 if omitted else 3)
                else:
                    lost_identity = ((self.identity, self.gregory), (), ())
                    self.assertIn(lost_identity, pooled["repairs"])
                    self.assertNotIn(lost_identity, report["repairs"])
                for result, oracle in zip((pooled, report), self.exhaustive(unit, omitted)):
                    self.assertFalse(result["truncated"])
                    self.assertEqual(result["baseline"], [self.human])
                    self.assertCountEqual([frozenset(e + r + a) for e, r, a in result["repairs"]],
                                          oracle)
                for budget, counter in (("max_requirements", "requirement_checks"),
                                        ("max_combinations", "combination_checks")):
                    limit = report[counter]
                    exact = conflicts.preserving_repairs(**options, **{budget: limit})
                    self.assertEqual(exact["repairs"], report["repairs"])
                    for n in range(limit):
                        short = conflicts.preserving_repairs(**options, **{budget: n})
                        self.assertTrue(short["truncated"])
                        self.assertIsNone(short["repairs"])
                        self.assertLessEqual(short[counter], n)

    def test_documentary_goals_exclude_trials_and_other_documents(self):
        for invalid in ([], {"681": []}, {"431": self.title}, {"431": ["bad"]}):
            with self.assertRaises(ValueError):
                conflicts.preserving_repairs(docs=self.docs, preserve_by_document=invalid)
        options = dict(docs=self.docs, omissions=[self.identity], preserve=[self.title],
                       assumptions=[("T", self.identity[1])])
        for names in ([], ["T"]):
            pooled = conflicts.preserving_repairs(**options, withdrawable_assumptions=names)
            self.assertTrue(pooled["repairs"])
            separate = conflicts.preserving_repairs(
                **options, withdrawable_assumptions=names, preserve_by_document=self.goals)
            self.assertEqual(separate["repairs"], ())
        denial = {"431": [self.title, "!suffered(word,divine)"]}
        self.assertEqual(conflicts.preserving_repairs(
            **self.pool, preserve_by_document=denial, preserve=["!" + self.human],
            omissions=self.omissions, unit="passage")["repairs"], (((), ("passion",), ()),))


class SharedRepairTests(unittest.TestCase):
    human = "suffered(word,human)"
    cross = "crucified(word,human)"
    objection = ((), (), ("H",))

    def setUp(self):
        self.assertIn("preserve_shared", signature(conflicts.preserving_repairs).parameters)
        self.pool = dict(docs=["Cyril12", "Gregory101"], rules=["cross"],
                         assumptions=[("H", "!" + self.cross)], withdrawable_assumptions=["H"])

    def exhaustive(self, docs, unit, omissions):
        # Only these two grants can affect this clash or the shared proof.
        # Keep all other grants unless their entire passage is withdrawn.
        grants = {d: {p: (d, p if unit == "grant" else loc)
                      for p, loc in DOCS[d].claims.items() if (d, p) not in omissions}
                  for d in docs}
        keys = sorted({key for rows in grants.values() for p, key in rows.items()
                       if p in (self.human, self.cross)}) + ["cross", "H"]

        def closure(seeds, drop):
            known = set(seeds)
            while True:
                more = {r.conclusion for name, r in RULES.items()
                        if name not in drop and known.issuperset(r.premises)}
                if more <= known:
                    return known
                known.update(more)

        valid = set()
        for size in range(len(keys) + 1):
            for row in combinations(keys, size):
                drop = frozenset(row)
                contexts = [{p for p, key in rows.items() if key not in drop}
                            for rows in grants.values()]
                trials = set() if "H" in drop else {"!" + self.cross}
                pooled = closure(trials.union(*contexts), drop)
                shared = closure(set.intersection(*contexts), drop)
                if not clashes(pooled) and self.human in shared:
                    valid.add(drop)
        return {s for s in valid if not any(t < s for t in valid)}

    def test_shared_passion_after_withdrawals(self):
        grant = ((("Cyril12", self.cross),), (), ())
        shorter = (("Cyril12", self.human),)
        for unit in ("grant", "passage"):
            for other, omitted, expected in (
                    ("Gregory101", (), (self.objection, grant) if unit == "grant"
                     else (self.objection,)),
                    ("Gregory101", shorter, ()),
                    ("553", shorter, (self.objection,))):
                docs = ["Cyril12", other]
                options = dict(self.pool, docs=docs, omissions=omitted, unit=unit)
                separate = conflicts.preserving_repairs(
                    **options, preserve_by_document={d: [self.human] for d in docs})
                self.assertIn(self.objection, separate["repairs"])
                report = conflicts.preserving_repairs(**options, preserve_shared=[self.human])
                self.assertEqual(report["preserve_shared"], (self.human,))
                self.assertFalse(report["truncated"])
                self.assertEqual(report["baseline"], [self.cross])
                self.assertEqual(report["repairs"], expected)
                self.assertEqual({frozenset(e + r + a) for e, r, a in report["repairs"]},
                                 self.exhaustive(docs, unit, omitted))

    def test_indispensable_passage_before_combination_budget(self):
        options = dict(self.pool, docs=["Cyril12", "553"], preserve_shared=[self.human],
                       assumptions=[("H", "!god(word)")], unit="passage")
        fixed = conflicts.preserving_repairs(
            **dict(options, withdrawable_assumptions=[]), max_combinations=0)
        self.assertFalse(fixed["truncated"])
        self.assertEqual(fixed["repairs"], ())
        self.assertEqual(fixed["combination_checks"], 0)
        self.assertEqual(fixed["requirement_checks"], 10)

        short = conflicts.preserving_repairs(**options, max_combinations=0)
        self.assertTrue(short["truncated"])
        self.assertIsNone(short["repairs"])
        exact = conflicts.preserving_repairs(**options, max_combinations=1)
        self.assertFalse(exact["truncated"])
        self.assertEqual(exact["repairs"], (self.objection,))
        self.assertEqual(exact["combination_checks"], 1)
        self.assertEqual(exact["requirement_checks"], 10)
        self.assertEqual(exact["preserve_shared"], (self.human,))

        grants = conflicts.preserving_repairs(**dict(options, unit="grant"), max_combinations=2)
        self.assertFalse(grants["truncated"])
        self.assertEqual(grants["repairs"], (self.objection, ((("553", "god(word)"),), (), ())))

    def test_indispensable_rule_and_alternative_proofs(self):
        # Both pooled proofs use cross. The shared proof needs both suppliers,
        # leaving the same single withdrawal on each clash route.
        report = conflicts.preserving_repairs(
            **dict(self.pool, docs=["Leo28", "553"], assumptions=[("H", "!" + self.human)]),
            preserve_shared=[self.human], max_combinations=1)
        self.assertEqual(report["combination_checks"], 1)
        self.assertEqual(report["repairs"], (self.objection,))

        # Cyril can lose either proof separately. Clearing a fixed denial
        # would require destroying both, so the final survival check matters.
        options = dict(docs=["Cyril12"], preserve=[self.human], rules=["cross"],
                       assumptions=[("H", "!" + self.human)])
        self.assertTrue(conflicts.preserving_repairs(**options, max_combinations=0)["truncated"])
        self.assertEqual(conflicts.preserving_repairs(**options)["repairs"], ())

    def test_shared_suppliers_rules_and_limits(self):
        docs = ["Cyril12", "553"]
        options = dict(self.pool, docs=docs, unit="passage", preserve_shared=[self.human])
        # Dropping Anathema 10 to lose divinity also loses 553's crucifixion.
        for denial in ("!god(word)", "!" + self.human):
            report = conflicts.preserving_repairs(**dict(options, assumptions=[("H", denial)]))
            self.assertEqual(report["repairs"], (self.objection,))
        # At grant scale dropping Cyril's direct grant and cross clears the
        # suffering clash but disables the only common proof.
        report = conflicts.preserving_repairs(**dict(
            options, unit="grant", assumptions=[("H", "!" + self.human)]))
        self.assertEqual(report["repairs"], (self.objection,))
        full = conflicts.preserving_repairs(**options)
        pooled = conflicts.preserving_repairs(**dict(options, preserve_shared=[]))
        self.assertGreater(full["requirement_checks"], pooled["requirement_checks"])
        for budget, counter in (("max_requirements", "requirement_checks"),
                                ("max_combinations", "combination_checks")):
            limit = full[counter]
            for n in range(limit):
                short = conflicts.preserving_repairs(**options, **{budget: n})
                self.assertTrue(short["truncated"])
                self.assertIsNone(short["repairs"])
                self.assertLessEqual(short[counter], n)
            exact = conflicts.preserving_repairs(**options, **{budget: limit})
            self.assertEqual(exact["repairs"], full["repairs"])

    def test_shared_goals_are_documentary(self):
        for names in ([], ["H"]):
            options = dict(self.pool, withdrawable_assumptions=names,
                           assumptions=[("H", self.human)], omissions=[("Cyril12", self.human)])
            pooled = conflicts.preserving_repairs(**options)
            self.assertEqual(pooled, conflicts.preserving_repairs(**options, preserve_shared=[]))
            self.assertNotIn("preserve_shared", pooled)
            self.assertEqual(pooled["repairs"], (((), (), ()),) if names else (((), ()),))
            self.assertEqual(conflicts.preserving_repairs(
                **options, preserve_shared=[self.human])["repairs"], ())
        for invalid in (self.human, ["bad"]):
            with self.assertRaises(ValueError):
                conflicts.preserving_repairs(**self.pool, preserve_shared=invalid)
        denial = "!suffered(word,divine)"
        self.assertEqual(conflicts.preserving_repairs(
            docs=["431", "Gregory101"], preserve_shared=[denial],
            preserve=["god(word)"], preserve_by_document={"431": [denial]})["repairs"],
            (((), ()),))


class GroupRepairTests(unittest.TestCase):
    human = "suffered(word,human)"
    title = "theotokos(mary)"
    docs = ("Cyril12", "Gregory101", "553")
    objection = ((), (), ("H",))

    def setUp(self):
        self.assertIn("preserve_by_group", signature(conflicts.preserving_repairs).parameters)
        self.groups = {("Cyril12", "Gregory101"): [self.human],
                       ("Cyril12", "553"): [self.human],
                       ("Gregory101", "553"): [self.title]}
        self.pool = dict(docs=self.docs, assumptions=[("H", "!god(word)")],
                         withdrawable_assumptions=["H"], rules=["cross"])

    def exhaustive(self, unit, omissions):
        # Only these grants supply the clash or a common proof. A passage
        # withdrawal also removes every other grant at that locator.
        relevant = {self.human, self.title, "god(word)", "crucified(word,human)"}
        grants = {d: {p: (d, p if unit == "grant" else loc)
                      for p, loc in DOCS[d].claims.items() if (d, p) not in omissions}
                  for d in self.docs}
        keys = sorted({key for rows in grants.values() for p, key in rows.items()
                       if p in relevant}) + ["cross", "H"]

        def closure(seeds, drop):
            known = set(seeds)
            while True:
                before = len(known)
                for name, rule in RULES.items():
                    if name not in drop and known.issuperset(rule.premises):
                        known.add(rule.conclusion)
                if len(known) == before:
                    return known

        valid = set()
        for size in range(len(keys) + 1):
            for row in combinations(keys, size):
                drop = frozenset(row)
                direct = {d: {p for p, key in rows.items() if key not in drop}
                          for d, rows in grants.items()}
                trial = set() if "H" in drop else {"!god(word)"}
                pooled = closure(trial.union(*direct.values()), drop)
                if any(flip(p) in pooled for p in pooled):
                    continue
                if self.human not in pooled or any(
                        self.human not in closure(seeds, drop) for seeds in direct.values()):
                    continue
                if all(closure(direct[a] & direct[b], drop).issuperset(goals)
                       for (a, b), goals in self.groups.items()):
                    valid.add(drop)
        return {s for s in valid if not any(t < s for t in valid)}

    def test_triangle(self):
        grant = ((("553", "god(word)"),), (), ())
        for unit in ("grant", "passage"):
            expected = (self.objection, grant) if unit == "grant" else (self.objection,)
            for omissions in ((), (("Cyril12", self.human),)):
                options = dict(self.pool, unit=unit, omissions=omissions)
                individual = conflicts.preserving_repairs(
                    **options, preserve_by_document={d: [self.human] for d in self.docs})
                self.assertEqual(individual["repairs"], expected)
                self.assertEqual(conflicts.preserving_repairs(
                    **options, preserve_shared=[self.human])["repairs"], ())
                report = conflicts.preserving_repairs(
                    **options, preserve_by_group=self.groups, max_requirements=20)
                self.assertEqual(report["baseline"], ["god(word)"])
                self.assertFalse(report["truncated"])
                self.assertEqual(report["repairs"], () if omissions else expected)
                self.assertEqual({frozenset(e + r + a) for e, r, a in report["repairs"]},
                                 self.exhaustive(unit, omissions))
                expanded = dict(options, preserve_by_group=self.groups, preserve=[self.human],
                                preserve_by_document={d: [self.human] for d in self.docs})
                combined = conflicts.preserving_repairs(**expanded, max_requirements=20)
                self.assertFalse(combined["truncated"])
                self.assertEqual(combined["repairs"], report["repairs"])
                self.assertEqual(combined["requirement_checks"], report["requirement_checks"])
                self.assertEqual(combined["preserve"], (self.human,))
                self.assertEqual(combined["preserve_by_document"],
                                 {d: (self.human,) for d in self.docs})
                self.assertEqual(combined["preserve_by_group"], report["preserve_by_group"])
                if not omissions:
                    self.assertEqual(combined["requirement_checks"], 20)
                    self.assertEqual(combined["combination_checks"], 2 if unit == "grant" else 1)
                for limit in range(combined["requirement_checks"]):
                    short = conflicts.preserving_repairs(**expanded, max_requirements=limit)
                    self.assertTrue(short["truncated"])
                    self.assertIsNone(short["repairs"])
                    self.assertLessEqual(short["requirement_checks"], limit)

        # Anathema 6 can be omitted without losing the title in 553 alone.
        # Gregory does not supply the premises for the council's inference.
        options = dict(self.pool, omissions=[("553", self.title)])
        self.assertEqual(conflicts.preserving_repairs(
            **options, preserve_by_document={"553": [self.title]})["repairs"], (self.objection,))
        self.assertEqual(conflicts.preserving_repairs(
            **options, preserve_by_group=self.groups)["repairs"], ())

    def test_maximal_groups_per_signed_goal(self):
        docs = ("Cyril12", "Leo28", "553")
        pair = docs[:2]
        for unit in ("grant", "passage"):
            shared = conflicts.preserving_repairs(docs=docs, unit=unit, preserve_shared=[self.human])
            self.assertEqual(shared["repairs"], (((), ()),))
            groups = {docs: [self.human], pair: [self.human]}
            both = conflicts.preserving_repairs(
                docs=docs, unit=unit, preserve_shared=[self.human], preserve_by_group=groups,
                max_requirements=shared["requirement_checks"])
            self.assertFalse(both["truncated"])
            self.assertEqual(both["requirement_checks"], shared["requirement_checks"])
            self.assertEqual(both["repairs"], shared["repairs"])
            self.assertEqual(both["preserve_shared"], (self.human,))
            self.assertEqual(both["preserve_by_group"],
                             {tuple(sorted(k)): (self.human,) for k in groups})
            for other in ("!" + self.human, self.title):
                self.assertEqual(conflicts.preserving_repairs(
                    docs=docs, unit=unit, preserve_shared=[self.human],
                    preserve_by_group={pair: [self.human, other]})["repairs"], ())

        single = conflicts.preserving_repairs(
            docs=self.docs, preserve_by_document={"Cyril12": [self.human]})
        repeated = conflicts.preserving_repairs(
            docs=self.docs, preserve_by_document={"Cyril12": [self.human]},
            preserve_by_group={("Cyril12",): [self.human]}, preserve=[self.human])
        self.assertEqual(repeated["requirement_checks"], single["requirement_checks"])
        self.assertEqual(repeated["repairs"], single["repairs"])

    def test_incomparable_pairs_need_both_proofs(self):
        c, g, k = self.docs
        pairs = {(c, g): [self.human], (c, k): [self.human]}
        for omission, surviving in (((c, self.human), (c, k)),
                                    ((k, "crucified(word,human)"), (c, g))):
            options = dict(docs=self.docs, omissions=[omission], preserve=[self.human])
            self.assertEqual(conflicts.preserving_repairs(
                **options, preserve_by_group={surviving: [self.human]})["repairs"], (((), ()),))
            self.assertEqual(conflicts.preserving_repairs(
                **options, preserve_by_group=pairs)["repairs"], ())

    def test_group_inputs_and_budgets(self):
        plain = conflicts.preserving_repairs(**self.pool)
        self.assertNotIn("preserve_by_group", plain)
        self.assertEqual(plain, conflicts.preserving_repairs(**self.pool, preserve_by_group={}))
        for invalid in ([], {(): []}, {"553": [self.title]}, {("553", "431"): []},
                        {("553",): self.title}, {("553",): ["bad"]}):
            with self.assertRaises(ValueError):
                conflicts.preserving_repairs(**self.pool, preserve_by_group=invalid)
        options = dict(self.pool, preserve_by_group=self.groups)
        full = conflicts.preserving_repairs(**options)
        self.assertEqual(full["preserve_by_group"],
                         {tuple(sorted(k)): tuple(v) for k, v in self.groups.items()})
        equivalent = {frozenset(k): v for k, v in self.groups.items()}
        equivalent[("553", "Gregory101")] = [self.title]
        self.assertEqual(full, conflicts.preserving_repairs(**self.pool, preserve_by_group=equivalent))
        equivalent[("553", "Gregory101")] = [self.human]
        self.assertEqual(conflicts.preserving_repairs(
            **self.pool, preserve_by_group=equivalent)["repairs"], ())
        self.assertGreater(full["requirement_checks"], plain["requirement_checks"])
        for budget, counter in (("max_requirements", "requirement_checks"),
                                ("max_combinations", "combination_checks")):
            limit = full[counter]
            for n in range(limit):
                short = conflicts.preserving_repairs(**options, **{budget: n})
                self.assertTrue(short["truncated"])
                self.assertIsNone(short["repairs"])
                self.assertLessEqual(short[counter], n)
            exact = conflicts.preserving_repairs(**options, **{budget: limit})
            self.assertEqual(exact["repairs"], full["repairs"])

    def test_groups_exclude_trials_and_share_rule_withdrawals(self):
        for names in ([], ["H"]):
            report = conflicts.preserving_repairs(
                docs=self.docs, assumptions=[("H", self.human)], withdrawable_assumptions=names,
                omissions=[("Cyril12", self.human)], preserve_by_group=self.groups)
            self.assertEqual(report["repairs"], ())
        pair = ("Leo28", "553")
        options = dict(self.pool, docs=pair, assumptions=[("H", "!" + self.human)])
        self.assertIn(((), ("cross",), ()), conflicts.preserving_repairs(**options)["repairs"])
        self.assertEqual(conflicts.preserving_repairs(
            **options, preserve_by_group={pair: [self.human]})["repairs"], (self.objection,))
        denial = "!suffered(word,divine)"
        self.assertEqual(conflicts.preserving_repairs(
            docs=["431", "Gregory101"], preserve_by_group={("431", "Gregory101"): [denial]},
            preserve_shared=[denial], preserve_by_document={"431": [denial]},
            preserve=["god(word)"])["repairs"], (((), ()),))
