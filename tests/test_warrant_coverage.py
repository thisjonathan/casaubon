"""Check minimum passage additions independently by forward closure."""
from inspect import signature
from itertools import combinations
import unittest

from casaubon import catalog, coverage, crosswalk, dialogue
from casaubon.registry import DOCS


CONFESSION = ("451", "Definition, final confession")
UNION = ("553", "Anathemas 4–5")
EXCLUSIONS = ("553", "Anathemas 7–8")


def forward_trials(docs):
    """Keep exact links fixed and try every subset of incomplete locators."""
    inventory = coverage.audit({k: DOCS[k] for k in docs}, catalog.load())
    fixed = {}
    missing = {}
    for doc in inventory["documents"]:
        for row in doc["grants"]:
            if row["count"]:
                fixed[row["grant"]] = doc["key"]
            else:
                unit = doc["key"], row["locator"]
                missing.setdefault(unit, []).append(row["grant"])
    for size in range(len(missing) + 1):
        for choice in combinations(sorted(missing), size):
            extra = {p: key for key, loc in choice for p in missing[key, loc]}
            yield choice, dialogue.close(local=fixed | extra)


class PassageRestoration(unittest.TestCase):
    def setUp(self):
        self.restore = getattr(crosswalk, "minimum_passage_additions", None)
        self.assertTrue(callable(self.restore), "missing minimum_passage_additions")

    def test_tied_grant_and_different_proofs(self):
        docs = ("451", "553")
        trials = dict(forward_trials(docs))
        self.assertEqual(len(trials), 256)
        self.assertEqual(set(trials[()]) & {"union", "!fusion", "!divided"},
                         {"!fusion", "!divided"})
        for sign in ("union", "united"):
            self.assertEqual(dialogue.status(trials[()], sign), "open")
            winners = [choice for choice, known in trials.items() if sign in known]
            best = min(map(len, winners))
            expected = tuple(choice for choice in winners if len(choice) == best)
            self.assertEqual(expected, ((CONFESSION,), (UNION,)))
            self.assertEqual(self.restore(sign, docs=reversed(docs)), expected)
        self.assertIn("count(subjects,one)", trials[(UNION,)])
        self.assertEqual(trials[(UNION,)]["!fusion"].origin, "451")
        self.assertEqual(set(trials[max(trials, key=len)]), set(dialogue.close(docs)))

    def test_registered_answer_keeps_both_passages(self):
        row, = (r for r in crosswalk.build("06")["rows"] if r["line"] == 5)
        answer, = row["answers"]
        self.assertEqual((answer["documents"], answer["query"], answer["verdict"]),
                         (["553"], "united", "supported"))
        leaves = {s["literal"]: (s["document"], s["locator"])
                  for s in answer["lemmas"] if s["kind"] == "document"}
        self.assertEqual(leaves, {"union": UNION, "!divided": UNION, "!fusion": EXCLUSIONS})
        self.assertEqual(self.restore(answer["query"], docs=answer["documents"]),
                         ((UNION, EXCLUSIONS),))

    def test_isolation_and_already_covered_signs(self):
        self.assertEqual(self.restore("union", docs=["451"]), ((CONFESSION,),))
        self.assertEqual(self.restore("!fusion", docs=["451"]), ((),))
        self.assertEqual(self.restore("fusion", docs=["451"]), ())
        self.assertEqual(self.restore("union", docs=["Vincent14", "451"]), ((),))
        self.assertEqual(self.restore("united", docs=["Vincent14"]), ())
        self.assertEqual(self.restore("united", docs=["Vincent14", "451"]), ((),))
        for docs, expected in [(("451",), "open"), (("Vincent14",), "open"),
                               (("451", "Vincent14"), "supported")]:
            _, linked = next(forward_trials(docs))
            self.assertEqual(dialogue.status(linked, "united"), expected)
        self.assertEqual(self.restore("suffered(word,human)", docs=["Leo28"]), ((),))

    def test_longer_incomparable_route_and_cutoff(self):
        trials = dict(forward_trials(["553"]))
        title = "theotokos(mary)"
        indirect = (("553", "Anathema 10"), ("553", "Anathemas 2–3"))
        self.assertIn(title, trials[indirect])
        for unit in indirect:
            self.assertNotIn(title, trials[(unit,)])
        self.assertEqual(self.restore(title, docs=["553"]), ((("553", "Anathema 6"),),))
        with self.assertRaises(ValueError):
            self.restore("union", docs=["451", "553"], max_checks=0)


class JointPassageRestoration(unittest.TestCase):
    def setUp(self):
        self.restore = getattr(crosswalk, "minimum_joint_passage_additions", None)
        self.assertTrue(callable(self.restore), "missing minimum_joint_passage_additions")

    def test_title_with_birth_and_divinity(self):
        docs = ("553",)
        title, birth, divine = "theotokos(mary)", "born(word,mary,human)", "god(word)"
        births = ("553", "Anathemas 2–3")
        direct = ("553", "Anathema 6")
        ten = ("553", "Anathema 10")
        trials = dict(forward_trials(docs))
        self.assertEqual(len(trials), 64)
        self.assertFalse(trials[()])
        self.assertEqual(set(trials[max(trials, key=len)]), set(dialogue.close(docs)))
        for signs, expected in [
            ((title,), ((direct,),)),
            ((birth,), ((births,),)),
            ((divine,), ((ten,),)),
            ((title, birth), ((ten, births), (direct, births))),
            ((title, birth, divine), ((ten, births),)),
        ]:
            with self.subTest(signs=signs):
                winners = [units for units, known in trials.items() if set(signs) <= known.keys()]
                best = min(map(len, winners))
                minima = tuple(units for units in winners if len(units) == best)
                self.assertEqual(minima, expected)
                self.assertEqual(self.restore(reversed(signs), docs=docs), minima)

    def test_joint_links_unreachable_and_budget(self):
        for invalid in ([], "union"):
            with self.assertRaises(ValueError):
                self.restore(invalid, docs=["553"])
        self.assertEqual(self.restore(["!fusion", "united"], docs=["451", "Vincent14"]), ((),))
        self.assertEqual(self.restore(["!fusion", "union"], docs=["451"]), ((CONFESSION,),))
        self.assertEqual(self.restore(["!fusion", "fusion"], docs=["451"]), ())
        signs = ("union", "!divided")
        # Two grants, one joint step and two unions, even at a shared locator.
        with self.assertRaisesRegex(ValueError, "Incomplete passage search"):
            self.restore(signs, docs=["553"], max_checks=4)
        self.assertEqual(self.restore(signs, docs=["553"], max_checks=5), ((UNION,),))
        self.assertEqual(self.restore(["union", "union"], docs=["553"], max_checks=1),
                         ((UNION,),))


class PassageReadings(unittest.TestCase):
    def setUp(self):
        self.search = getattr(crosswalk, "minimum_passages_across_readings", None)
        self.assertTrue(callable(self.search), "missing minimum_passages_across_readings")
        self.reading = getattr(crosswalk, "PassageReading", None)
        self.assertTrue(callable(self.reading), "missing PassageReading")

    def test_confession_under_three_excerpt_readings(self):
        docs = ("451", "553")
        entry, = (e for e in catalog.load() if e.document in docs)
        self.assertEqual(entry.id, "chalcedon-natures")
        count = "count(natures,two)"
        self.assertEqual(set(entry.grants), {count, "!fusion", "!divided", "!changed", "!separated"})
        baselines = (set(entry.grants), {count}, set())
        passages = {}
        for key in docs:
            for sign, loc in DOCS[key].claims.items():
                passages.setdefault((key, loc), set()).add(sign)
        self.assertEqual(len(passages), 8)
        for withheld, expected in [
            (set(), ((CONFESSION,),)),
            ({"!fusion"}, ((CONFESSION, EXCLUSIONS), (UNION, EXCLUSIONS))),
            ({"union", "!fusion", "!divided"}, ((UNION, EXCLUSIONS),)),
        ]:
            with self.subTest(withheld=withheld):
                winners = []
                trials = 0
                for size in range(9):
                    for choice in combinations(sorted(passages), size):
                        extra = set()
                        for unit in choice:
                            extra.update(passages[unit] - withheld if unit == CONFESSION
                                         else passages[unit])
                        closures = [dialogue.close(local=dict.fromkeys(base | extra, "trial"))
                                    for base in baselines]
                        if all("united" in known for known in closures):
                            winners.append(choice)
                        trials += 1
                self.assertEqual(trials, 256)
                minima = tuple(c for c in winners if len(c) == len(winners[0]))
                self.assertEqual(minima, expected)
                readings = [self.reading(
                    without_links=frozenset((entry.id, p) for p in set(entry.grants) - base),
                    without_grants=frozenset(("451", p) for p in withheld))
                    for base in baselines]
                result = self.search(["united"], docs=reversed(docs), readings=iter(readings))
                self.assertEqual(tuple(result), minima)
                for units, graphs in result.items():
                    self.assertEqual(len(graphs), 3)
                    for graph, base in zip(graphs, baselines):
                        self.assertEqual(graph["united"][0]["premises"],
                                         ["union", "!fusion", "!divided"])
                        for p in graph["united"][0]["premises"]:
                            self.assertEqual({s["local"] for s in graph[p] if "local" in s},
                                             {entry.id} if p in base else set())
                            self.assertEqual(
                                {(s["document"], s["locator"]) for s in graph[p] if "document" in s},
                                {u for u in units if p in passages[u]
                                 and (u != CONFESSION or p not in withheld)})

    def test_incomparable_proofs_and_late_minimization(self):
        title = "theotokos(mary)"
        indirect = (("553", "Anathema 10"), ("553", "Anathemas 2–3"))
        direct = ("553", "Anathema 6")
        infer = self.reading(without_grants={("553", title)})
        cite = self.reading(without_grants={("553", "god(word)")})
        # The unrestricted reader's longer route saves a passage jointly.
        result = self.search([title], docs=["553"], readings=[self.reading(), infer])
        self.assertEqual(tuple(result), (indirect,))
        result = self.search([title], docs=["553"], readings=[cite, infer])
        self.assertEqual(tuple(result), ((indirect[0], direct, indirect[1]),))
        first, second = next(iter(result.values()))
        self.assertEqual(first[title][0]["locator"], direct[1])
        self.assertEqual(second[title][0]["rule"], "title")
        self.assertNotIn("god(word)", first)
        self.assertNotIn("document", second[title][0])

    def test_vincent_and_boundaries(self):
        docs = ["Vincent14"]
        readings = [self.reading()]
        result = self.search(["union", "!fusion"], docs=docs, readings=readings)
        graph, = result[()]
        for p in ("union", "!fusion"):
            self.assertEqual(graph[p][0]["local"], "vincent-union")
        self.assertEqual(dialogue.status(dialogue.close(docs), "divided"), "open")
        for sign in ("divided", "!divided", "united"):
            self.assertEqual(self.search([sign], docs=docs, readings=readings), {})
        # Each reader has one of the two signs. Pooling across readers
        # would manufacture joint support even with no passages selected.
        split = [self.reading(without_links={("vincent-union", p)},
                              without_grants={("Vincent14", p)})
                 for p in ("union", "!fusion")]
        self.assertEqual(self.search(["union", "!fusion"], docs=docs, readings=split), {})
        with self.assertRaisesRegex(ValueError, "Incomplete passage search"):
            self.search(["union"], docs=docs, readings=readings * 2, max_checks=6)
        self.assertIn((), self.search(["union"], docs=docs, readings=readings * 2, max_checks=7))
        for bad in ([], [None], [self.reading(without_links={("vincent-union", "fusion")})],
                    [self.reading(without_grants={("451", "union")})]):
            with self.assertRaises(ValueError):
                self.search(["union"], docs=docs, readings=bad)
        with self.assertRaises(ValueError):
            self.search([], docs=docs, readings=readings)

    def test_marian_argument_cover(self):
        search = getattr(crosswalk, "minimum_passages_with_argument_bound", None)
        self.assertTrue(callable(search), "missing minimum_passages_with_argument_bound")
        docs = ("451", "553")
        title, word, child = "theotokos(mary)", "born(word,mary,human)", "born(child,mary,human)"
        identity, divine = "sameperson(child,word)", "god(word)"
        six, births = ("553", "Anathema 6"), ("553", "Anathemas 2–3")
        omissions = (("553", title), ("553", word), ("451", child))
        readings = [self.reading(without_grants={omit}) for omit in omissions]
        pairs = list(combinations(range(3), 2))
        shared = [{identity, child, divine}, {word, divine}, {title}]
        fixed = {p for e in catalog.load() if e.document in docs for p in e.grants}
        passages = sorted({(k, loc) for k in docs for loc in DOCS[k].claims.values()})
        self.assertEqual(len(passages), 8)

        def proves(grants):
            return title in dialogue.close(local=dict.fromkeys(grants, "trial"))

        # Two arguments suffice for three readers iff each succeeds and
        # at least one pair succeeds on its intersection of direct grants.
        common = {pair: [] for pair in pairs}
        one, two, unrestricted = [], [], []
        trials = 0
        for size in range(9):
            for choice in combinations(passages, size):
                grants = [fixed | {p for k in docs for p, loc in DOCS[k].claims.items()
                                   if (k, loc) in choice and (k, p) != omit}
                          for omit in omissions]
                shared_pair = False
                for i, j in pairs:
                    if proves(grants[i] & grants[j]):
                        common[i, j].append(choice)
                        shared_pair = True
                if proves(set.intersection(*grants)):
                    one.append(choice)
                if all(map(proves, grants)):
                    unrestricted.append(choice)
                    if shared_pair:
                        two.append(choice)
                trials += 1
        self.assertEqual(trials, 256)
        self.assertEqual([len(common[pair]) for pair in pairs], [128, 96, 128])
        self.assertEqual(one, [])
        self.assertEqual(two, unrestricted)
        self.assertEqual(len(two), 112)

        def minima(winners):
            return tuple(c for c in winners if len(c) == len(winners[0]))

        self.assertEqual(minima(two), ((CONFESSION, six), (CONFESSION, births)))
        for pair, support in zip(pairs, shared):
            self.assertIn(tuple(passages), common[pair])
            result = search(title, docs=docs, readings=[readings[i] for i in pair],
                            max_arguments=1)
            self.assertEqual(tuple(result), minima(common[pair]))
            for witnesses in result.values():
                self.assertEqual([s for s, graph in witnesses], [support, support])
        self.assertEqual(search(title, docs=docs, readings=readings, max_arguments=1), {})
        result = search(title, docs=reversed(docs), readings=iter(readings), max_arguments=2)
        self.assertEqual(tuple(result), minima(two))
        self.assertEqual(tuple(self.search([title], docs=docs, readings=readings)),
                         minima(unrestricted))
        for choice, witnesses in result.items():
            self.assertEqual(len(witnesses), 3)
            self.assertEqual(len({s for s, graph in witnesses}), 2)
            for omit, (support, graph) in zip(omissions, witnesses):
                self.assertTrue(proves(support))
                self.assertFalse(any(proves(support - {p}) for p in support))
                self.assertIn(title, graph)
                leaves = set()
                for claim, steps in graph.items():
                    self.assertTrue(steps)
                    for step in steps:
                        if "rule" in step:
                            rule = dialogue.RULES[step["rule"]]
                            self.assertEqual((rule.conclusion, rule.premises),
                                             (claim, tuple(step["premises"])))
                            self.assertTrue(set(rule.premises) <= graph.keys())
                        else:
                            leaves.add(claim)
                            key = step["document"]
                            self.assertNotEqual((key, claim), omit)
                            self.assertEqual(DOCS[key].claims[claim], step["locator"])
                            self.assertIn((key, step["locator"]), choice)
                self.assertEqual(leaves, support)

        # Retain only one of the three routes per reader. Now the
        # intermediate bound really excludes an unrestricted solution.
        separate = [self.reading(without_grants=set(omissions) - {keep}) for keep in omissions]
        self.assertEqual(search(title, docs=docs, readings=separate, max_arguments=2), {})
        all_three = search(title, docs=docs, readings=separate, max_arguments=3)
        self.assertEqual(tuple(all_three), ((CONFESSION, six, births),))
        self.assertEqual(tuple(all_three), tuple(self.search([title], docs=docs, readings=separate)))

    def test_common_suppliers_for_qualified_union(self):
        search = getattr(crosswalk, "minimum_passages_with_argument_bound", None)
        self.assertTrue(callable(search))
        self.assertIn("preserve_suppliers", signature(search).parameters)
        docs = ("451", "553")
        link = "chalcedon-natures"
        readers = [self.reading(without_links={(link, "!fusion")}),
                   self.reading(without_grants={("451", "!fusion")})]
        fixed = {(p, e.id) for e in catalog.load() if e.document in docs for p in e.grants}
        wider = {(p, (k, loc)) for k in docs for p, loc in DOCS[k].claims.items()}
        units = sorted({unit for p, unit in wider})
        self.assertEqual(len(units), 8)

        def signs(leaves):
            return {p for p, supplier in leaves}

        def proves(grants):
            return "united" in dialogue.close(local=dict.fromkeys(grants, "trial"))

        # Intersect before forgetting suppliers for one exact argument.
        # Two arguments allow each reader to close independently.
        winners = {(False, 1): [], (True, 1): [], (True, 2): []}
        available = {}
        for size in range(9):
            for choice in combinations(units, size):
                pool = fixed | {(p, u) for p, u in wider if u in choice}
                a = pool - {("!fusion", link)}
                b = pool - {("!fusion", CONFESSION)}
                available[choice] = a, b
                if proves(signs(a) & signs(b)):
                    winners[False, 1].append(choice)
                if proves(signs(a & b)):
                    winners[True, 1].append(choice)
                if proves(signs(a)) and proves(signs(b)):
                    winners[True, 2].append(choice)
        self.assertEqual(len(available), 256)
        for (exact, bound), choices in winners.items():
            expected = ((CONFESSION,),)
            if exact and bound == 1:
                expected = ((CONFESSION, EXCLUSIONS), (UNION, EXCLUSIONS))
            self.assertEqual(tuple(c for c in choices if len(c) == len(choices[0])), expected)
            options = {"preserve_suppliers": True} if exact else {}
            result = search("united", docs=docs, readings=readers, max_arguments=bound, **options)
            self.assertEqual(tuple(result), expected)
            for choice, witnesses in result.items():
                assignments = []
                for (support, graph), allowed in zip(witnesses, available[choice], strict=True):
                    self.assertEqual(support, {"union", "!fusion", "!divided"})
                    self.assertEqual(set(graph["united"][0]["premises"]), support)
                    assignment = {}
                    for p in support:
                        if exact:
                            self.assertEqual(len(graph[p]), 1)
                        step = graph[p][0]
                        supplier = step["local"] if "local" in step else (
                            step["document"], step["locator"])
                        self.assertIn((p, supplier), allowed)
                        assignment[p] = supplier
                    assignments.append(assignment)
                if exact and bound == 1:
                    self.assertEqual(assignments[0], assignments[1])
                    self.assertEqual(assignments[0]["!fusion"], EXCLUSIONS)
                else:
                    self.assertEqual([a["!fusion"] for a in assignments], [CONFESSION, link])
        # Without 553 there is no common supplier even in the full pool.
        self.assertEqual(search("united", docs=["451"], readings=readers,
                                max_arguments=1, preserve_suppliers=True), {})
        for exact, budget in ((False, 41), (True, 274)):
            params = dict(docs=docs, readings=readers, max_arguments=1, preserve_suppliers=exact)
            with self.assertRaisesRegex(ValueError, "Incomplete passage search"):
                search("united", max_checks=budget - 1, **params)
            self.assertTrue(search("united", max_checks=budget, **params))
        with self.assertRaises(ValueError):
            search("united", docs=docs, readings=readers, max_arguments=1, preserve_suppliers=1)

    def test_argument_identity_and_limits(self):
        search = getattr(crosswalk, "minimum_passages_with_argument_bound", None)
        self.assertTrue(callable(search), "missing minimum_passages_with_argument_bound")
        docs = ("451", "553")
        divine = "god(word)"
        readers = [self.reading(without_grants={(k, divine)}) for k in docs]
        # The same premise has to come from different passages.
        result = search(divine, docs=docs, readings=readers, max_arguments=1)
        self.assertEqual(tuple(result), ((CONFESSION, ("553", "Anathema 10")),))
        self.assertEqual([(s, g[divine][0]["document"]) for s, g in next(iter(result.values()))],
                         [({divine}, "553"), ({divine}, "451")])
        for checks in (0, 4):
            with self.assertRaisesRegex(ValueError, "Incomplete passage search"):
                search(divine, docs=docs, readings=readers, max_arguments=1, max_checks=checks)
        for bound in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                search(divine, docs=docs, readings=readers, max_arguments=bound)
        self.assertEqual(search(divine, docs=docs, readings=readers, max_arguments=0), {})
        free = search("!fusion", docs=docs, readings=readers, max_arguments=1)
        self.assertEqual(tuple(free), ((),))
        for support, graph in free[()]:
            self.assertEqual(support, {"!fusion"})
            self.assertEqual(graph["!fusion"][0]["local"], "chalcedon-natures")
        self.assertEqual(search("fusion", docs=docs, readings=readers, max_arguments=1), {})


class SharedPassageRestoration(unittest.TestCase):
    def setUp(self):
        self.restore = getattr(crosswalk, "minimum_shared_passage_additions", None)
        self.assertTrue(callable(self.restore), "missing minimum_shared_passage_additions")

    def test_title_and_suffering_on_common_grants(self):
        docs = ("553", "Gregory101")
        title, suffering = "theotokos(mary)", "suffered(word,human)"
        six = ("553", "Anathema 6")
        letter = ("Gregory101", "Ep. CI, attribution of the passion and the Marian title")
        entries = catalog.load()
        fixed = {key: {p for e in entries if e.document == key for p in e.grants}
                 for key in docs}
        self.assertFalse(fixed["553"])
        self.assertIn(suffering, fixed["Gregory101"])
        missing = sorted({(key, loc) for key in docs for p, loc in DOCS[key].claims.items()
                          if p not in fixed[key]})
        self.assertEqual(len(missing), 8)
        shared, pooled = [], []
        trials = 0
        for size in range(len(missing) + 1):
            for choice in combinations(missing, size):
                grants = [fixed[key] | {p for p, loc in DOCS[key].claims.items()
                                        if (key, loc) in choice} for key in docs]
                common = dialogue.close(local=dict.fromkeys(set.intersection(*grants), "common"))
                pool = dialogue.close(local=dict.fromkeys(set.union(*grants), "pool"))
                self.assertEqual(dialogue.status(common, suffering), "open")
                self.assertEqual(title in common, six in choice and letter in choice)
                if title in common:
                    shared.append(choice)
                if title in pool:
                    pooled.append(choice)
                trials += 1
        self.assertEqual(trials, 256)
        self.assertEqual(len(shared), 64)
        self.assertEqual(len(pooled), 208)
        self.assertEqual([c for c in shared if len(c) == len(shared[0])], [(six, letter)])
        self.assertEqual([c for c in pooled if len(c) == len(pooled[0])], [(six,), (letter,)])
        self.assertEqual(self.restore(title, docs=reversed(docs)), ((six, letter),))
        self.assertEqual(crosswalk.minimum_passage_additions(title, docs=docs),
                         ((six,), (letter,)))
        for key in docs:
            self.assertEqual(dialogue.status(dialogue.close([key]), suffering), "supported")
        self.assertEqual(self.restore(suffering, docs=docs), ())

    def test_shared_inference_and_partial_links(self):
        docs = ("Cyril12", "Leo28")
        linked = [{p for e in catalog.load() if e.document == key for p in e.grants}
                  for key in docs]
        self.assertEqual(set.intersection(*linked), {"crucified(word,human)"})
        self.assertEqual(self.restore("suffered(word,human)", docs=docs), ((),))
        self.assertEqual(self.restore("!fusion", docs=["451", "553"]), ((EXCLUSIONS,),))
        self.assertEqual(self.restore("united", docs=["451", "553"]),
                         ((CONFESSION, UNION, EXCLUSIONS),))
        with self.assertRaises(ValueError):
            self.restore("union", docs=[])
        with self.assertRaisesRegex(ValueError, "Incomplete passage search"):
            self.restore("union", docs=["451", "553"], max_checks=0)
