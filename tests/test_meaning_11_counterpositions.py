"""A local objection can conflict with a grant or complete an argument."""
import inspect
from itertools import combinations, product
import unittest

from casaubon import dialogue, readings
from casaubon.theory import closure


class PassionRequirementTests(unittest.TestCase):
    identity = "sameperson(child,word)"
    child = "suffered(child,human)"
    event = "suffered(word,human)"
    hypotheses = (identity, child)
    documents = ("Nestorius", "451", "431")

    def setUp(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("withdrawable_hypotheses", parameters)
        self.assertIs(parameters["withdrawable_hypotheses"].kind, inspect.Parameter.KEYWORD_ONLY)

    def table(self, **changes):
        options = dict(hypotheses=self.hypotheses, requirements=["passion"],
                       withdrawable_hypotheses=self.hypotheses, direct=True, credits=True)
        return readings.reading_table("God suffered", self.documents, **{**options, **changes})

    def test_selection_and_fixed_inputs(self):
        fixed = readings.reading_table("God suffered", self.documents, hypotheses=self.hypotheses,
                                       requirements=["passion"], direct=True, credits=True)
        self.assertEqual(self.table(withdrawable_hypotheses=[]), fixed)
        self.assertEqual(fixed["requirements"], dict(rules=["passion"], max_checks=4096,
                                                     fixed_premises=list(self.hypotheses)))
        for cell in fixed["rows"][0]["cells"]:
            self.assertEqual(cell["requirements"]["families"][self.event]["grant"],
                             (((), ("passion",)),))
        partial = self.table(withdrawable_hypotheses=iter([self.child, self.child]))
        self.assertEqual(partial["requirements"]["fixed_premises"], [self.identity])
        self.assertEqual(partial["requirements"]["withdrawable_hypotheses"], [self.child])
        reply = partial["rows"][0]["cells"][0]
        self.assertEqual(reply["requirements"]["families"][self.event]["grant"],
                         (((), ("passion",), (self.child,)),))
        for bad in ([self.event], ["!" + self.child], [self.child, "unknown"], self.child):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.table(withdrawable_hypotheses=bad)
        with self.assertRaises(ValueError):
            self.table(requirements=None)

    def test_signed_leaf_shares_the_budget_with_its_opposite(self):
        denial = "!" + self.event
        for source in (dict(premise=denial), dict(local={denial: "trial"})):
            for limit in (5, 6):
                table = self.table(hypotheses=None, withdrawable_hypotheses=[denial],
                                   max_checks=limit, **source)
                cyril = table["rows"][0]["cells"][2]
                self.assertEqual(cyril["verdict"], "both")
                report = cyril["requirements"]
                if limit == 5:
                    self.assertTrue(report["truncated"])
                    self.assertIsNone(report["families"])
                else:
                    self.assertEqual(report["checked"], 6)
                    self.assertEqual(report["families"][denial]["passage"], (((), (), (denial,)),))

    def test_every_selection_against_signed_closure(self):
        def subsets(items):
            return [set(s) for n in range(len(items) + 1) for s in combinations(items, n)]

        rows = self.table()["rows"]
        self.assertEqual([len(c["requirements"]["families"][self.event]["grant"])
                          for c in rows[0]["cells"]], [1, 2, 4])
        relevant = {*self.hypotheses, "!suffered(word,divine)"}
        for index, doc in enumerate(self.documents):
            grants = dialogue.DOCS[doc].claims
            for scale in ("grant", "passage"):
                keys = {p: (doc, p if scale == "grant" else grants[p]) for p in grants}
                units = {keys[p] for p in relevant.intersection(grants)}
                families = {}
                for row in rows:
                    report = row["cells"][index]["requirements"]
                    claim = row["claim"]
                    for sign in (claim, dialogue.flip(claim)):
                        families[sign] = report["families"][sign][scale]
                # Subsets precede their supersets in each coordinate of the product.
                minima = {sign: [] for sign in families}
                for evidence, labels, local in product(subsets(units), subsets(["passion"]),
                                                       subsets(self.hypotheses)):
                    retained = {p for p, key in keys.items() if key not in units or key in evidence}
                    rules = {k: r for k, r in dialogue.RULES.items() if k != "passion" or k in labels}
                    known = closure(retained | local, rules)

                    def fits(route):
                        e, r, h = route
                        return set(e) <= evidence and set(r) <= labels and set(h) <= local

                    for sign, routes in families.items():
                        with self.subTest(doc=doc, scale=scale, sign=sign, evidence=evidence,
                                          labels=labels, local=local):
                            self.assertEqual(any(map(fits, routes)), sign in known)
                        if sign in known and not any(map(fits, minima[sign])):
                            choice = (evidence, labels, local)
                            minima[sign].append(tuple(tuple(sorted(s)) for s in choice))
                for sign, routes in families.items():
                    self.assertCountEqual(routes, minima[sign])

    def test_omission_and_cell_budget(self):
        cut = self.table(omissions=[("431", self.identity)])["rows"][0]["cells"][2]
        leaf = cut["proofs"][0]["premises"][0]
        self.assertEqual(leaf, dict(claim=self.identity, origin="hypothetical local premise",
                                    premises=[]))
        for scale, key in (("grant", self.child), ("passage", "Cyril II, suffering")):
            self.assertCountEqual(cut["requirements"]["families"][self.event][scale], [
                ((), ("passion",), self.hypotheses),
                ((("431", key),), ("passion",), (self.identity,)),
            ])
        ordinary = readings.reading_table("God suffered", self.documents,
                                          hypotheses=self.hypotheses, direct=True, credits=True)
        for limit in (0, 5, 10, 11):
            trial = self.table(max_checks=limit)
            trial.pop("requirements")
            for row, costs in zip(trial["rows"], ((5, 8, 11), (1, 1, 1)), strict=True):
                for cell, cost in zip(row["cells"], costs, strict=True):
                    report = cell.pop("requirements")
                    self.assertLessEqual(report["checked"], limit)
                    self.assertEqual(report["truncated"], limit < cost)
                    self.assertEqual(report["families"] is None, limit < cost)
                    if limit >= cost:
                        self.assertEqual(report["checked"], cost)
            self.assertEqual(trial, ordinary)


class CounterpositionTests(unittest.TestCase):
    def setUp(self):
        parameters = inspect.signature(readings.reading_table).parameters
        self.assertIn("premise", parameters)
        self.assertEqual(parameters["premise"].kind, inspect.Parameter.KEYWORD_ONLY)

    def test_fusion_conflicts_only_on_the_fusion_reading(self):
        options = dict(documents="553", direct=True, with_passages=True)
        grants = dialogue.DOCS["553"].claims.copy()
        for phrase, baseline, amended, direct in (
            ("one nature", ["supported", "opposed", "opposed"],
             ["supported", "both", "opposed"], ["open", "opposed", "open"]),
            ("!one nature", ["opposed", "supported", "supported"],
             ["opposed", "both", "supported"], ["open", "supported", "open"]),
        ):
            with self.subTest(phrase=phrase):
                before = readings.reading_table(phrase, **options)
                self.assertNotIn("premise", before)
                trial = readings.reading_table(phrase, premise="fusion", **options)
                self.assertEqual(trial["premise"], "fusion")
                for table, expected in ((before, baseline), (trial, amended)):
                    rows = table["rows"]
                    self.assertEqual([r["sense"] for r in rows], ["union", "fusion", "number"])
                    cells = [r["cells"][0] for r in rows]
                    self.assertEqual([c["verdict"] for c in cells], expected)
                    self.assertEqual([c["direct_verdict"] for c in cells], direct)
                denial, = before["rows"][1]["cells"][0]["proofs"]
                self.assertEqual(denial["claim"], "!fusion")
                self.assertEqual(denial["origin"], "553 · Anathemas 7–8")
                local = {"claim": "fusion", "origin": "hypothetical local premise", "premises": []}
                self.assertEqual(trial["rows"][1]["cells"][0]["proofs"],
                                 [denial, local] if phrase.startswith("!") else [local, denial])
                self.assertEqual(readings.reading_table(phrase, **options), before)
        self.assertEqual(dialogue.DOCS["553"].claims, grants)

    def test_passion_requires_identity_and_child_suffering_in_the_same_column(self):
        documents = ["451", "Nestorius", "431"]
        grants = {key: dialogue.DOCS[key].claims.copy() for key in documents}
        options = dict(documents=documents, direct=True, with_passages=True)
        premise = "suffered(child,human)"
        alone = dialogue.close(local={premise: "trial"})
        self.assertEqual(dialogue.status(alone, "suffered(word,human)"), "open")
        before = readings.reading_table("God suffered", **options)
        trial = readings.reading_table("God suffered", premise=premise, **options)
        flesh, divinity = trial["rows"]
        self.assertEqual((flesh["sense"], divinity["sense"]), ("flesh", "divinity"))
        original = before["rows"][0]["cells"]
        self.assertEqual([c["verdict"] for c in original], ["open", "open", "supported"])
        self.assertEqual(divinity, before["rows"][1])
        self.assertEqual([c["verdict"] for c in divinity["cells"]], ["opposed"] * 3)
        council, reply, cyril = flesh["cells"]
        self.assertEqual((council["direct_verdict"], council["verdict"]), ("open", "supported"))
        self.assertEqual([reply, cyril], original[1:])
        proof, = council["proofs"]
        self.assertEqual(proof["claim"], "suffered(word,human)")
        self.assertTrue(proof["origin"].startswith("passion · "))
        identity, local = proof["premises"]
        self.assertEqual(identity["claim"], "sameperson(child,word)")
        self.assertEqual(identity["origin"], "451 · Definition, final confession")
        self.assertEqual(identity["premises"], [])
        self.assertIn("passages", identity)
        self.assertEqual(local, {"claim": premise, "origin": "hypothetical local premise",
                                 "premises": []})
        self.assertEqual(cyril["proofs"][0]["premises"][1]["origin"], "431 · Cyril II, suffering")
        self.assertEqual(readings.reading_table("God suffered", **options), before)
        self.assertEqual({key: dialogue.DOCS[key].claims for key in documents}, grants)

    def test_premise_requires_one_canonical_signed_literal(self):
        for bad in ("one nature", "!!fusion", "suffered(child, human)", "suffered(icon,human)"):
            with self.subTest(premise=bad), self.assertRaises(ValueError):
                readings.reading_table("one nature", "553", premise=bad)
        baseline = readings.reading_table("one nature", "553", with_passages=True)
        repeated = readings.reading_table("one nature", "553", premise="!fusion", with_passages=True)
        self.assertEqual(repeated, {**baseline, "premise": "!fusion"})

    def test_hypotheses_distinguish_fusion_from_number(self):
        self.assertIn("hypotheses", inspect.signature(readings.reading_table).parameters)
        number = "count(natures,one)"
        for phrase, yes, no in (("one nature", "supported", "opposed"),
                                ("!one nature", "opposed", "supported")):
            for grants, expected in (
                ([], [yes, no, no]),
                (["fusion"], [yes, "both", no]),
                ([number], [yes, no, "both"]),
                (["fusion", number], [yes, "both", "both"]),
            ):
                with self.subTest(phrase=phrase, grants=grants):
                    table = readings.reading_table(phrase, "553", hypotheses=iter(grants),
                                                   direct=True, credits=True)
                    self.assertEqual([r["sense"] for r in table["rows"]],
                                     ["union", "fusion", "number"])
                    cells = [r["cells"][0] for r in table["rows"]]
                    self.assertEqual([c["verdict"] for c in cells], expected)
                    self.assertEqual([c["direct_verdict"] for c in cells], ["open", no, "open"])
                    if grants:
                        self.assertEqual(table["hypotheses"], sorted(grants))
                        for grant in grants:
                            self.assertIn({"claim": grant, "origin": "hypothetical local premise",
                                           "premises": []}, [p for c in cells for p in c["proofs"]])
                    else:
                        self.assertEqual(table, readings.reading_table(
                            phrase, "553", direct=True, credits=True))

    def test_hypotheses_keep_documentary_and_local_passion_premises_distinct(self):
        self.assertIn("hypotheses", inspect.signature(readings.reading_table).parameters)
        child = "suffered(child,human)"
        args = ("God suffered", ["451", "Nestorius", "431"])
        options = dict(direct=True, with_passages=True)
        before = readings.reading_table(*args, **options)
        table = readings.reading_table(*args, hypotheses=[child, child], **options)
        self.assertEqual(table["hypotheses"], [child])
        flesh, divine = table["rows"]
        self.assertEqual(divine, before["rows"][1])
        self.assertEqual(divine["cells"][0]["verdict"], "opposed")
        self.assertEqual(flesh["cells"][1:], before["rows"][0]["cells"][1:])
        council = flesh["cells"][0]
        self.assertEqual((council["direct_verdict"], council["verdict"]), ("open", "supported"))
        proof, = council["proofs"]
        self.assertTrue(proof["origin"].startswith("passion · "))
        identity, local = proof["premises"]
        self.assertEqual(identity["claim"], "sameperson(child,word)")
        self.assertEqual(identity["origin"], "451 · Definition, final confession")
        self.assertIn("passages", identity)
        self.assertEqual(local, {"claim": child, "origin": "hypothetical local premise",
                                 "premises": []})
        self.assertEqual(readings.reading_table(*args, **options), before)

    def test_two_hypotheses_complete_one_passion_derivation(self):
        self.assertIn("hypotheses", inspect.signature(readings.reading_table).parameters)
        identity = "sameperson(child,word)"
        suffering = "suffered(child,human)"
        documents = ["Nestorius", "451", "431"]
        options = dict(direct=True, with_passages=True)
        before = readings.reading_table("God suffered", documents, **options)
        flesh, divine = before["rows"]
        self.assertEqual((flesh["sense"], divine["sense"]), ("flesh", "divinity"))
        self.assertEqual([c["verdict"] for c in flesh["cells"]], ["open", "open", "supported"])
        self.assertEqual([c["verdict"] for c in divine["cells"]], ["opposed"] * 3)
        self.assertEqual([c["direct_verdict"] for c in flesh["cells"]], ["open"] * 3)
        self.assertEqual([c["direct_verdict"] for c in divine["cells"]], ["opposed"] * 3)

        def trial(grants):
            table = readings.reading_table("God suffered", documents, hypotheses=grants, **options)
            human, divine_trial = table["rows"]
            self.assertEqual(divine_trial, divine)
            self.assertEqual([c["direct_verdict"] for c in human["cells"]], ["open"] * 3)
            return human["cells"]

        self.assertEqual(trial([identity]), flesh["cells"])
        self.assertEqual([c["verdict"] for c in trial([suffering])], ["open", "supported", "supported"])
        joint = trial([identity, suffering])
        self.assertEqual([c["document"] for c in joint], documents)
        self.assertEqual([c["verdict"] for c in joint], ["supported"] * 3)

        local = "hypothetical local premise"
        origins = {
            "Nestorius": (local, local),
            "451": ("451 · Definition, final confession", local),
            "431": ("431 · Cyril II, union and birth", "431 · Cyril II, suffering"),
        }
        for cell in joint:
            with self.subTest(document=cell["document"]):
                proof, = cell["proofs"]
                self.assertEqual(proof["claim"], "suffered(word,human)")
                self.assertTrue(proof["origin"].startswith("passion · "))
                leaves = proof["premises"]
                self.assertEqual([p["claim"] for p in leaves], [identity, suffering])
                self.assertEqual(tuple(p["origin"] for p in leaves), origins[cell["document"]])
                for leaf in leaves:
                    self.assertEqual(leaf["premises"], [])
                    self.assertEqual("passages" in leaf, leaf["origin"] != local)

    def test_hypotheses_validate_even_unused_grants_and_retain_duplicates_of_document_grants(self):
        self.assertIn("hypotheses", inspect.signature(readings.reading_table).parameters)
        args = ("one nature", "553")
        for bad in ("one nature", "!!fusion", "suffered(icon,human)", "count(natures, one)"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                readings.reading_table(*args, hypotheses=["fusion", bad])
        for other in ({"premise": "fusion"}, {"local": {"fusion": "B"}}):
            with self.assertRaises(ValueError):
                readings.reading_table(*args, hypotheses=["!fusion"], **other)
        baseline = readings.reading_table(*args, credits=True)
        trial = readings.reading_table(*args, hypotheses=["!fusion", "!fusion"], credits=True)
        self.assertEqual(trial, {**baseline, "hypotheses": ["!fusion"]})
