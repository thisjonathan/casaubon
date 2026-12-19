"""Compare actual questions without treating other judgments as queries."""
import importlib.util
import json
import subprocess
import sys
import unittest

from casaubon.registry import CASES, ROOT


class DialogueDiffTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.dialogue_diff"),
                             "missing transcript comparison")
        from casaubon import dialogue_diff
        self.diff = dialogue_diff

    def test_wills(self):
        lines = CASES["07"].path.read_text(encoding="utf-8").splitlines()
        trial = [s.replace("A read will natural", "A read will personal")
                  .replace("B uses 2014", "B uses none") for s in lines]
        rows = self.diff.compare(lines, trial)
        left = {r["left"]["line"]: r for r in rows if r["left"]}
        self.assertEqual(left[3]["kind"], "diagnostic")
        self.assertIsNone(left[3]["right"])
        self.assertIn("AMBIGUOUS", left[3]["left"]["diagnostic"])
        self.assertEqual(left[5]["kind"], "meaning")
        self.assertEqual(left[5]["left"]["readings"]["A"], {"will": "natural"})
        self.assertEqual(left[5]["right"]["formula"], "count(personalwills,one)")
        self.assertEqual(left[11]["changes"], [])
        self.assertEqual(left[14]["changes"], ["verdict", "grounds"])
        self.assertEqual(left[14]["right"]["verdict"], "OPEN")
        self.assertEqual(left[14]["left"]["occurrence"], [2, 2])
        self.assertEqual(left[16]["left"]["actor"], "A&B")

    def test_typed_priority_and_proof_origins(self):
        old = ["use 681", "A read will natural", "A ? one will # original",
               "A ? !opposition", "B ? concord"]
        new = ["use 2014", "A read will personal", "A ? one will",
               "A ? count(naturalwills,one)", "A ? !opposition", "A ? concord"]
        rows = self.diff.compare(old, new)
        self.assertEqual([r["kind"] for r in rows],
                         ["typed", "typed", "deletion", "insertion", "insertion"])
        self.assertEqual(rows[0]["right"]["line"], 4)
        self.assertEqual(rows[0]["left"]["text"], old[2])
        self.assertEqual(rows[0]["changes"], ["grounds"])
        self.assertIn("2014", str(rows[0]["right"]["proofs"]))
        self.assertEqual(rows[1]["left"]["verdict"], "SUPPORTED")
        self.assertEqual(rows[1]["right"]["verdict"], "OPEN")

    def test_restoration_and_repeated_queries(self):
        lines = ["A ~ concord", "push", "A read will natural", "A + concord",
                 "A ? concord", "pop", "A ? concord", "A ? one will", "A ? mind(icon)"]
        rows = self.diff.compare(lines, [""] + lines + ["A ? concord"])
        self.assertEqual([r["kind"] for r in rows],
                         ["typed", "typed", "diagnostic", "diagnostic",
                          "diagnostic", "diagnostic", "insertion"])
        self.assertEqual(rows[0]["changes"], [])
        self.assertEqual(rows[0]["left"]["pushes"], [2])
        self.assertEqual(rows[1]["right"]["occurrence"], [2, 3])
        self.assertEqual(rows[1]["left"]["verdict"], "OPEN")
        self.assertEqual(rows[1]["left"]["readings"]["A"], {})
        self.assertIn("ILL-TYPED", rows[3]["left"]["diagnostic"])
        self.assertIn("occurrence", self.diff.render(rows))

    def test_pool_keeps_both_signs_and_discards_trial_claims(self):
        lines = CASES["10"].path.read_text(encoding="utf-8").splitlines()
        trial = [s.replace("A - theotokos", "A ~ theotokos") for s in lines]
        rows = self.diff.compare(lines, trial)
        pooled = [r for r in rows if r["left"]["actor"] == "A&B"
                  and r["left"]["formula"] == "theotokos(mary)"]
        self.assertEqual([r["left"]["verdict"] for r in pooled],
                         ["OPEN", "SUPPORTED", "BOTH", "OPEN"])
        self.assertEqual(pooled[2]["right"]["verdict"], "SUPPORTED")
        self.assertEqual(pooled[2]["changes"], ["verdict", "grounds"])
        self.assertTrue(all(pooled[2]["left"]["proofs"].values()))
        self.assertEqual(pooled[3]["changes"], [])
        self.assertEqual(pooled[3]["left"]["pushes"], [])

    def test_rejections_and_cli(self):
        for bad in ("pop", "push", "B uses missing", "A&B ? concord"):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "right:2"):
                self.diff.compare(["A ? concord"], ["# comment", bad])
        path = CASES["07"].path
        cmd = [sys.executable, "-B", "-m", "casaubon.dialogue_diff", str(path)]
        result = subprocess.run(cmd + [str(path), "--json"], cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(json.loads(result.stdout)), 12)
        bad = subprocess.run(cmd + [__file__], cwd=ROOT, capture_output=True)
        self.assertEqual(bad.returncode, 2)
        self.assertFalse(bad.stdout)
        self.assertIn(b"test_dialogue_diff.py:1", bad.stderr)
