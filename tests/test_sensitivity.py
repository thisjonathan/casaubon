"""Check hypothetical rule omissions against the shared documentary inputs."""
from importlib.util import find_spec
from inspect import signature
import json
import unittest

from casaubon import corpus, dialogue, certify
from casaubon.registry import ROOT


HUMAN = "suffered(word,human)"
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"
COLLECTIVE = {"!created(spirit)": "trial denial",
              "jointorigin(spirit,father,word)": "collective reading"}
SOLE = "soleorigin(spirit,father)"
FATHER = "proceeds(spirit,father)"


class SensitivityTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.sensitivity"))
        from casaubon import sensitivity
        self.assertTrue(callable(getattr(sensitivity, "analyze", None)))
        self.analyze = sensitivity.analyze

    def test_independent_alternatives_and_direct_grant(self):
        original = tuple(corpus.RULES.items())
        docs = ["Leo28", "431"]
        report = self.analyze(docs=docs, rules=["passion", "cross"], max_checks=2)
        self.assertEqual(json.loads(json.dumps(report)), report)
        self.assertEqual(set(report["baseline"]), set(dialogue.close(docs)))
        for rule, other in [("cross", "passion"), ("passion", "cross")]:
            trial = report["trials"][rule]
            self.assertEqual(trial["lost"], [])
            change = trial["changes"][HUMAN]
            self.assertEqual((change["before"], change["after"]), ("supported", "supported"))
            self.assertEqual(change["removed"], [rule])
            self.assertEqual([s["rule"] for s in change["remaining"]], [other])
        direct = self.analyze(docs=["Cyril12"], rules=["cross"], max_checks=1)
        step, = direct["trials"]["cross"]["changes"][HUMAN]["remaining"]
        self.assertEqual(step["document"], "Cyril12")
        self.assertEqual(step["locator"], "Twelve Anathemas, 12")
        for module in (dialogue, certify):
            self.assertIs(module.RULES, corpus.RULES)
        self.assertEqual(tuple(corpus.RULES.items()), original)

    def test_loss_propagates_even_when_an_intermediate_has_direct_support(self):
        for docs in [["431"], ["431", "1994"]]:
            trial = self.analyze(docs=docs, rules=["birth"], max_checks=1)["trials"]["birth"]
            self.assertEqual(set(trial["changes"]), {BIRTH, TITLE})
            title = trial["changes"][TITLE]
            if len(docs) == 1:
                self.assertEqual(trial["lost"], [BIRTH, TITLE])
                self.assertEqual(title["removed"], ["title"])
                self.assertEqual(title["after"], "open")
            else:
                self.assertEqual(trial["lost"], [])
                self.assertEqual(title["removed"], [])
                self.assertEqual(title["after"], "supported")
                self.assertEqual(title["remaining"], self.analyze(
                    docs=docs, rules=[], max_checks=0)["baseline"][TITLE])

    def test_denial_and_budget(self):
        label = "naturalwillsTwoExcludesOne"
        denial = "!count(naturalwills,one)"
        for n in range(3):
            result = self.analyze(docs=iter(["681", "681"]),
                                  rules=iter([label, "birth", label]), max_checks=n)
            self.assertEqual(result["documents"], ["681"])
            self.assertEqual(result["checked"], n)
            self.assertEqual(result["truncated"], n < 2)
            self.assertEqual(list(result["trials"]), ["birth", label][:n])
        self.assertEqual(result["trials"]["birth"], dict(lost=[], changes={}))
        trial = result["trials"][label]
        self.assertEqual(trial["lost"], [denial])
        self.assertEqual(trial["changes"][denial], dict(
            before="opposed", after="open", removed=[label], remaining=[]))

    def test_case_11_one_natural_will_with_and_without_681(self):
        one = "count(naturalwills,one)"
        two = "count(naturalwills,two)"
        label = "naturalwillsTwoExcludesOne"
        local = {one: "Monothelite, turn 38"}
        speaker = self.analyze(docs=[], local=local, rules=[label], max_checks=1)
        self.assertEqual(dialogue.status(speaker["baseline"], one), "supported")
        self.assertEqual(speaker["trials"][label], dict(lost=[], changes={}))

        pool = self.analyze(docs=["681"], local=local, rules=[label], max_checks=1)
        baseline = pool["baseline"]
        trial = pool["trials"][label]
        self.assertEqual(trial["lost"], ["!" + one])
        self.assertEqual(trial["changes"], {"!" + one: dict(
            before="both", after="supported", removed=[label], remaining=[])})
        self.assertEqual(baseline[one], [dict(local=local[one])])
        grant, = baseline[two]
        self.assertEqual((grant["document"], grant["locator"]),
                         ("681", "Exposition, natural volitions and action"))
        denial, = baseline["!" + two]
        self.assertEqual((denial["rule"], denial["premises"]),
                         ("naturalwillsOneExcludesTwo", [one]))
        surviving = baseline.keys() - set(trial["lost"])
        self.assertEqual(dialogue.status(surviving, one), "supported")
        self.assertEqual(dialogue.status(surviving, two), "both")

    def test_case_11_guide(self):
        text = (ROOT / "docs/sensitivity/README.md").read_text(encoding="utf-8")
        for term in ("11-counterpositions/dialogue.txt", "Monothelite, turn 38",
                     'docs=["681"], local=', '("both", "supported")',
                     "naturalwillsOneExcludesTwo"):
            self.assertIn(term, text)

    def test_validate_even_unchecked_selections(self):
        for limit in (False, -1, 1.5):
            with self.assertRaises(ValueError):
                self.analyze(docs=[], rules=[], max_checks=limit)
        for docs, rules in [("431", []), ([], "cross"), (["unknown"], []),
                            ([], ["birth", "unknown"])]:
            with self.assertRaises(ValueError):
                self.analyze(docs=docs, rules=rules, max_checks=0)

    def test_noniterable_selections_and_recovery(self):
        for api in (self.analyze, self.pair_api()):
            for docs, rules, message in (
                (431, [], "collection of document keys"),
                ([], None, "collection of rule keys"),
                (431, ["Cross"], "collection of document keys"),
                (["431"], ["Cross"], "Unknown rule 'Cross'"),
            ):
                with self.subTest(api=api.__name__, docs=docs, rules=rules):
                    try:
                        with self.assertRaisesRegex(ValueError, message):
                            api(docs=docs, rules=rules, max_checks=0)
                    except TypeError as error:
                        self.fail(f"Expected {message}, got TypeError: {error}")
            report = api(docs=["431"], rules=["cross"], max_checks=0)
            self.assertEqual(report["rules"], ["cross"])
            self.assertEqual(set(report["baseline"]), set(dialogue.close(["431"])))

    def test_selection_diagnostics_and_empty_rule_recovery(self):
        documents = "Give a collection of document keys."
        rules = "Give a collection of rule keys."
        for api in (self.analyze, self.pair_api()):
            with self.subTest(api=api.__name__, limit=-1):
                with self.assertRaises(ValueError) as caught:
                    api(docs=431, rules=None, max_checks=-1)
                self.assertEqual(str(caught.exception), "max_checks must be a nonnegative integer.")

            for limit in (1, 0):
                for docs, labels, expected in (
                    (431, [], documents),
                    (None, [], documents),
                    (["431"], None, rules),
                    ([431], [], "Unknown document 431."),
                    (["431"], [None], "Unknown rule None."),
                    (431, ["Cross"], documents),
                ):
                    with self.subTest(api=api.__name__, limit=limit, docs=docs, rules=labels):
                        with self.assertRaises(ValueError) as caught:
                            api(docs=docs, rules=labels, max_checks=limit)
                        self.assertEqual(str(caught.exception), expected)

            report = api(docs=["431"], rules=[], max_checks=0)
            self.assertEqual(len(report["baseline"]), 14)
            self.assertEqual(set(report["baseline"]), set(dialogue.close(["431"])))
            self.assertEqual(report["checked"], 0)
            self.assertFalse(report["truncated"])

    def test_selection_iterator_errors_propagate(self):
        def broken(key):
            yield key
            raise TypeError("failed after first key")

        for api in (self.analyze, self.pair_api()):
            for field, key in (("docs", "431"), ("rules", "cross")):
                options = dict(docs=[], rules=[], max_checks=0)
                options[field] = broken(key)
                with self.subTest(api=api.__name__, field=field), self.assertRaisesRegex(
                        TypeError, "failed after first key"):
                    api(**options)

    def test_selection_recovery_guide(self):
        text = (ROOT / "docs/sensitivity/README.md").read_text(encoding="utf-8")
        for term in ("docs=431", 'rules=["Cross"]', 'rules=["cross"]', "TypeError",
                     "collection of document keys", "collection of rule keys"):
            self.assertIn(term, text)

    def test_catalog_example(self):
        guide = ROOT / "docs/sensitivity/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        for term in ("leo-cross", "crucifixus dicitur", "max_checks", "truncated"):
            self.assertIn(term, text)
        result = self.analyze(docs=["Leo28"], rules=["cross"], max_checks=1)
        self.assertEqual(result["trials"]["cross"]["lost"], [HUMAN])

    def pair_api(self):
        from casaubon import sensitivity
        self.assertTrue(callable(getattr(sensitivity, "analyze_pairs", None)))
        return sensitivity.analyze_pairs

    def test_collective_local_grants_survive_omission(self):
        self.assertIn("local", signature(self.analyze).parameters)
        report = self.analyze(docs=[], local=COLLECTIVE, rules=["jointnotsole"], max_checks=1)
        self.assertEqual(report["documents"], [])
        self.assertEqual(set(report["baseline"]), set(dialogue.close([], COLLECTIVE)))
        trial = report["trials"]["jointnotsole"]
        self.assertEqual(trial["lost"], ["!" + SOLE])
        self.assertEqual(trial["changes"]["!" + SOLE], dict(
            before="opposed", after="open", removed=["jointnotsole"], remaining=[]))
        for claim, origin in COLLECTIVE.items():
            self.assertEqual(report["baseline"][claim], [dict(local=origin)])
            self.assertNotIn(claim, trial["changes"])

    def test_local_joint_only_loss(self):
        pairs = self.pair_api()
        for api in (self.analyze, pairs):
            self.assertIn("local", signature(api).parameters)
        local = {**COLLECTIVE, SOLE: "extra hypothesis"}
        rules = ["jointfather", "solefather"]
        singles = self.analyze(docs=[], local=local, rules=rules, max_checks=2)
        for rule in rules:
            trial = singles["trials"][rule]
            self.assertEqual(trial["lost"], [])
            self.assertEqual(trial["changes"][FATHER]["after"], "supported")
        report = pairs(docs=[], local=local, rules=rules, max_checks=1)
        self.assertEqual(report["baseline"], singles["baseline"])
        trial, = report["trials"]
        self.assertEqual(trial["joint_only"], [FATHER])
        self.assertEqual(trial["lost"], [FATHER])
        self.assertEqual(trial["changes"][FATHER]["after"], "open")

    def test_local_validation_and_mixed_origins(self):
        for api in (self.analyze, self.pair_api()):
            self.assertIn("local", signature(api).parameters)
            options = dict(docs=["Quicumque"], rules=["jointfather", "solefather"], max_checks=0)
            self.assertEqual(api(**options), api(**options, local={}))
            for invalid in ([], {"Created(spirit)": "trial"}, {"god(icon)": "trial"},
                            {"!created(spirit)": 1}):
                with self.subTest(api=api.__name__, invalid=invalid), self.assertRaises(ValueError):
                    api(**options, local=invalid)
            report = api(**options, local=COLLECTIVE)
            document, hypothesis = report["baseline"]["!created(spirit)"]
            self.assertEqual(document["document"], "Quicumque")
            self.assertEqual(hypothesis, dict(local="trial denial"))
            self.assertEqual(report["checked"], 0)
            self.assertTrue(report["truncated"])

    def test_collective_guide(self):
        text = (ROOT / "docs/sensitivity/README.md").read_text(encoding="utf-8")
        for term in ("quicumque-spirit", "docs=[]", "local=", "jointnotsole",
                     "jointfather", "solefather", "soleorigin(spirit,father)"):
            self.assertIn(term, text)

    def test_pair_only_loss_and_direct_grant(self):
        analyze_pairs = self.pair_api()
        docs = ["Leo28", "431"]
        rules = ["cross", "passion"]
        singles = self.analyze(docs=docs, rules=rules, max_checks=2)
        for label in rules:
            self.assertEqual(singles["trials"][label]["changes"][HUMAN]["after"], "supported")
        report = analyze_pairs(docs=docs, rules=rules, max_checks=1)
        self.assertEqual(report["baseline"], singles["baseline"])
        self.assertEqual(json.loads(json.dumps(report)), report)
        trial, = report["trials"]
        self.assertEqual(trial["pair"], rules)
        self.assertEqual(trial["lost"], [HUMAN])
        self.assertEqual(trial["joint_only"], [HUMAN])
        change = trial["changes"][HUMAN]
        self.assertEqual((change["before"], change["after"]), ("supported", "open"))
        self.assertEqual(change["remaining"], [])

        direct, = analyze_pairs(docs=docs + ["Cyril12"], rules=rules, max_checks=1)["trials"]
        self.assertEqual(direct["lost"], [])
        self.assertEqual(direct["joint_only"], [])
        change = direct["changes"][HUMAN]
        self.assertEqual(change["after"], "supported")
        step, = change["remaining"]
        self.assertEqual((step["document"], step["locator"]), ("Cyril12", "Twelve Anathemas, 12"))

    def test_pair_budget_order_and_validation(self):
        analyze_pairs = self.pair_api()
        original = tuple(corpus.RULES.items())
        pairs = [["birth", "cross"], ["birth", "passion"], ["cross", "passion"]]
        for limit in range(5):
            report = analyze_pairs(docs=iter(["431", "431", "Leo28"]),
                                   rules=iter(["passion", "cross", "birth", "cross"]),
                                   max_checks=limit)
            self.assertEqual(report["documents"], ["431", "Leo28"])
            self.assertEqual(report["rules"], ["birth", "cross", "passion"])
            self.assertEqual(report["checked"], min(limit, 3))
            self.assertEqual(report["truncated"], limit < 3)
            self.assertEqual([t["pair"] for t in report["trials"]], pairs[:limit])
        first = report["trials"][0]
        self.assertEqual(first["lost"], [BIRTH, TITLE])
        self.assertEqual(first["joint_only"], [])
        for rules in ([], ["cross", "cross"]):
            empty = analyze_pairs(docs=[], rules=rules, max_checks=0)
            self.assertFalse(empty["truncated"])
            self.assertEqual(empty["trials"], [])
        for limit in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                analyze_pairs(docs=[], rules=[], max_checks=limit)
        for docs, rules in [("431", []), ([], "cross"), (["unknown"], []),
                            ([], ["birth", "cross", "unknown"]), ([], [None])]:
            with self.assertRaises(ValueError):
                analyze_pairs(docs=docs, rules=rules, max_checks=0)
        self.assertIs(corpus.RULES, dialogue.RULES)
        self.assertIs(corpus.RULES, certify.RULES)
        self.assertEqual(tuple(corpus.RULES.items()), original)

    def test_pair_guide(self):
        text = (ROOT / "docs/sensitivity/README.md").read_text(encoding="utf-8")
        for term in ("analyze_pairs(", "joint_only", "sources/catalog.json#142",
                     "sources/04-ephesus/case.json", "Cyril12", "OPEN"):
            self.assertIn(term, text)
