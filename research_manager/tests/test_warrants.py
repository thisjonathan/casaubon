"""Check both long campaign modes without starting a worker."""

from fixture import Repo
from research_manager import policy, warrants
from research_manager.store import parse


class Warrants(Repo):
    def test_long_investigation(self):
        plan = warrants.definition("readers", 48, 2000, 4)
        self.assertEqual(plan["autonomy"], "investigate")
        self.assertNotIn("paths", plan)
        self.assertGreater(len(plan["seeds"]), 100)
        for seed in plan["seeds"]:
            self.assertIn(seed["role"], policy.INVESTIGATIONS)
            self.assertNotIn("paths", seed)
            self.assertNotIn("followup_paths", seed)
        self.add(plan)
        result = parse(self.cli("plan", "readers", "--dry-run", "--json"))
        self.assertEqual(len(result["dag"]), len(plan["seeds"]))
        self.assertEqual(result["limits"]["wall_minutes"], 2880)
        self.assertEqual(result["limits"]["calls"], 2000)
        self.assertEqual(result["limits"]["jobs"], 4)
        self.assertGreater(result["limits"]["max_tasks"], len(result["dag"]))
        self.assertFalse(any(t["allowed_edits"] or t["prerequisites"] for t in result["dag"]))
        self.assertFalse(self.db("SELECT * FROM attempts"))

    def test_scoped_extensions(self):
        plan = warrants.definition("readers", 24, 500, 4, patch=True)
        self.assertEqual(plan["autonomy"], "patch")
        self.assertNotIn("casaubon", plan["paths"])
        self.assertFalse(policy.permits(plan["paths"], "casaubon/corpus.py"))
        self.assertFalse(policy.permits(plan["paths"], "sources/catalog.json"))
        self.assertEqual(plan, warrants.definition("readers", 24, 500, 4, patch=True))
        self.add(plan)
        result = parse(self.cli("plan", "readers", "--dry-run", "--json"))
        grants = {t["seed"]: t["allowed_edits"] for t in result["dag"]}
        self.assertIn("sculptor", grants)
        self.assertIn("control_gregory", grants)
        self.assertIn("through", grants)
        for seed in plan["seeds"]:
            self.assertEqual(grants[seed["key"]], seed.get("paths", []))
            scope = seed.get("paths") or seed["followup_paths"]
            self.assertEqual(len(scope), 3)
            self.assertTrue(scope[2].startswith("tests/test_warrant_"))
        self.assertFalse(self.db("SELECT * FROM attempts"))

    def test_small_limit_and_bad_parameters(self):
        plan = warrants.definition("short", 2, 7, 2, patch=True)
        self.assertEqual(len(plan["seeds"]), 3)
        self.assertEqual(plan["limits"]["calls"], 7)
        for bounds in [(0, 10, 2), (24, 1, 2), (48, 2000, 0)]:
            with self.assertRaises(ValueError):
                warrants.definition("invalid", *bounds)
