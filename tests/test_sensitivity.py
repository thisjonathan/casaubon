"""Check hypothetical rule omissions against the shared documentary inputs."""
from importlib.util import find_spec
import json
import unittest

from casaubon import corpus, dialogue, certify
from casaubon.registry import ROOT


HUMAN = "suffered(word,human)"
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"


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

    def test_validate_even_unchecked_selections(self):
        for limit in (False, -1, 1.5):
            with self.assertRaises(ValueError):
                self.analyze(docs=[], rules=[], max_checks=limit)
        for docs, rules in [("431", []), ([], "cross"), (["unknown"], []),
                            ([], ["birth", "unknown"])]:
            with self.assertRaises(ValueError):
                self.analyze(docs=docs, rules=rules, max_checks=0)

    def test_catalog_example(self):
        guide = ROOT / "docs/sensitivity/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        for term in ("leo-cross", "crucifixus dicitur", "max_checks", "truncated"):
            self.assertIn(term, text)
        result = self.analyze(docs=["Leo28"], rules=["cross"], max_checks=1)
        self.assertEqual(result["trials"]["cross"]["lost"], [HUMAN])
