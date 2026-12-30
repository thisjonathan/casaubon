"""Exercise the manager's probe in distinct temporary Git checkouts."""

import shutil

from fixture import Repo
from research_manager import semantics, verify
from research_manager.store import PACKAGE


class SemanticGate(Repo):
    def setUp(self):
        super().setUp()
        ignore = shutil.ignore_patterns("__pycache__", "*.pyc")
        for directory in ("casaubon", "sources"):
            shutil.copytree(PACKAGE.parent / directory, self.repo / directory, ignore=ignore)
        self.git("add", ".")
        self.git("commit", "-qm", "baseline declarations")
        self.base = self.git("rev-parse", "HEAD")

    def check(self, code):
        path = "casaubon/corpus.py"
        with (self.repo / path).open("a") as f:
            f.write("\n" + code + "\n")
        self.git("commit", "-qam", "trial")
        from types import SimpleNamespace
        store = SimpleNamespace(root=self.repo)
        result = verify.run_profiles(store, self.tmp / "gate", self.base,
                                     self.git("rev-parse", "HEAD"), [path], {})
        self.assertEqual(result["base-semantics"]["status"], "pass")
        return result["candidate-semantics"]

    def test_change_outside_recorded_transcripts(self):
        result = self.check(
            "RULES['trial'] = Rule(('god(word)',), 'mind(father)', 'trial')"
        )
        self.assertEqual(result["status"], "fail")
        self.assertIn("rule trial", result["delta"])
        self.assertEqual(result["delta"]["answers 325 mind(father)"],
                         {"before": None, "after": ["supported", "opposed"]})

    def test_unobserved_rule_still_requires_review(self):
        result = self.check(
            "RULES['trial'] = Rule(('mind(father)',), 'mind(spirit)', 'trial')"
        )
        self.assertEqual(result["status"], "fail")
        self.assertEqual(set(result["delta"]), {"rule trial", "rule order"})

    def test_documentation_only_edit_in_module(self):
        self.assertEqual(self.check("# editorial comment")["status"], "pass")

    def test_partition_without_a_change_of_verdict(self):
        result = self.check(
            "DOCS['1994'].claims['christotokos(mary)'] = 'titles'\n"
            "DOCS['1994'].claims['theotokos(mary)'] = 'titles'"
        )
        self.assertEqual(result["status"], "fail")
        self.assertEqual(set(result["delta"]), {"passages 1994"})

    def test_repeated_use_without_new_grants(self):
        result = self.check(
            "from dataclasses import replace\n"
            "from casaubon.registry import Occurrence\n"
            "doc = DOCS['553']\n"
            "other = Occurrence('theotokos(mary)', 'Anathemas 2–3', 'presupposed')\n"
            "DOCS['553'] = replace(doc, _records=doc.occurrences + (other,))"
        )
        self.assertEqual(result["status"], "fail")
        self.assertEqual(set(result["delta"]), {"passages 553"})

    def test_profile_selection(self):
        for path in ("sources/02-trial/case.json", "casaubon/language/phrases.py",
                     "agda/Councils.agda"):
            self.assertTrue(semantics.affected([path]))
        self.assertFalse(semantics.affected(["docs/history.md", "tests/test_claims.py"]))
        self.assertRaises(ValueError, semantics.delta, {}, {})
