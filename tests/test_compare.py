import importlib.util
import json
import subprocess
import sys
import unittest

from casaubon import dialogue
from casaubon.registry import ROOT


class CompareTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.compare"),
                             "The comparison module must be available")
        from casaubon.compare import compare
        self.compare = compare

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.compare", *args],
                              cwd=ROOT, capture_output=True, encoding="utf-8")

    def test_clash_and_signed_query(self):
        p = "priorabsence(word)"
        result = self.compare("325", "Arius", "!" + p)
        self.assertEqual(result["common"], ["begotten(word,father)"])
        self.assertEqual(result["conflicts"], [[p, "!" + p]])
        self.assertIn("!" + p, result["left_only"])
        self.assertIn(p, result["right_only"])
        self.assertEqual(result["query"], {"claim": "!" + p, "left": "supported",
                                           "right": "opposed", "pooled": "both"})
        pooled = result["pooled"]
        self.assertEqual(pooled[p]["origin"], "Arius · Church History I.4, close of letter")
        self.assertEqual(pooled["!" + p]["origin"], "325 · Closing anathemas §2")
        other = self.compare("325", "Arius", "count(naturalwills,two)")
        self.assertEqual(other["query"]["pooled"], "open")
        self.assertEqual(other["pooled"], pooled)

    def test_procession(self):
        result = self.compare("John1526", "Quicumque", "proceeds(spirit, word)")
        self.assertEqual(result["common"], ["proceeds(spirit,father)"])
        self.assertEqual(result["right_only"], ["!created(spirit)", "proceeds(spirit,word)"])
        for field in ("left_only", "conflicts", "new"):
            self.assertEqual(result[field], [])
        self.assertEqual(result["query"], {"claim": "proceeds(spirit,word)", "left": "open",
                                           "right": "supported", "pooled": "supported"})

    def test_shared_conclusion_has_independent_grounds(self):
        result = self.compare("Quicumque", "Augustine5")
        p = "proceeds(spirit,word)"
        self.assertIn(p, result["common"])
        self.assertEqual(result["left"][p]["premises"], [])
        self.assertEqual(result["right"][p]["premises"], ["jointorigin(spirit,father,word)"])
        self.assertTrue(result["right"][p]["origin"].startswith("jointson · "))

    def test_identical_includes_deductions_and_denials(self):
        result = self.compare("681", "681")
        self.assertEqual(result["common"], sorted(dialogue.close(("681",))))
        self.assertIn("!count(naturalwills,one)", result["common"])
        self.assertEqual(result["left"], result["right"])
        self.assertEqual(result["left"], result["pooled"])
        self.assertIsNone(result["query"])
        for field in ("left_only", "right_only", "new", "conflicts"):
            self.assertEqual(result[field], [])

    def test_split_premises_and_new_conflict(self):
        a = dialogue.Speaker(claims={"born(child,mary,human)": "A"})
        b = dialogue.Speaker(claims={"god(word)": "B", "sameperson(child,word)": "B"})
        title = "theotokos(mary)"
        result = self.compare(a, b, title)
        self.assertEqual(result["query"], {"claim": title, "left": "open",
                                           "right": "open", "pooled": "supported"})
        self.assertEqual(result["new"], ["born(word,mary,human)", title])
        self.assertEqual(self.compare(b, a)["new"], result["new"])
        self.assertEqual(result["pooled"][title]["premises"], ["born(word,mary,human)", "god(word)"])
        self.assertEqual(result["common"], [])
        a.claims["!" + title] = "A"
        clash = self.compare(a, b, title)
        self.assertEqual(clash["conflicts"], [[title, "!" + title]])
        self.assertEqual(clash["query"]["pooled"], "both")
        self.assertEqual(self.compare(a, b, "originates(mary,divine)")["query"]["pooled"], "open")

    def test_order_preserves_membership(self):
        for left, right in [("325", "Arius"), ("John1526", "Quicumque"),
                            ("Quicumque", "Augustine5")]:
            with self.subTest(left=left, right=right):
                ab = self.compare(left, right)
                ba = self.compare(right, left)
                self.assertEqual(ab["left"], ba["right"])
                self.assertEqual(ab["right"], ba["left"])
                self.assertEqual(ab["left_only"], ba["right_only"])
                self.assertEqual(ab["right_only"], ba["left_only"])
                self.assertEqual(set(ab["pooled"]), set(ba["pooled"]))
                for field in ("common", "new", "conflicts"):
                    self.assertEqual(ab[field], ba[field])

    def test_cli(self):
        args = ("325", "Arius", "!priorabsence(word)")
        first = self.cli(*args, "--json")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, self.cli("--json", *args).stdout)
        self.assertEqual(json.loads(first.stdout), self.compare(*args))
        report = self.cli(*args)
        self.assertEqual(report.returncode, 0, report.stderr)
        for fragment in ("Common", "Left only", "Right only", "New", "Conflicts",
                         "BOTH", "325 · Closing", "Arius · Church", "!priorabsence(word)"):
            self.assertIn(fragment, report.stdout)

    def test_errors(self):
        for args in [("325", "missing"), ("325", "Arius", "god(icon)")]:
            with self.subTest(args=args):
                result = self.cli(*args)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("Traceback", result.stderr)
