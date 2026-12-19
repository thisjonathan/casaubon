"""A campaign may delegate less authority to each implementation."""

from test_evidence import StubRepo

from research_manager import policy
from research_manager.store import PACKAGE, parse


class SeedPaths(StubRepo):
    def test_historical_catalog_assignments_are_independent(self):
        campaign = parse((PACKAGE / "examples/historical-catalog.json").read_bytes())
        limits = policy.validate(campaign)
        self.assertGreaterEqual(limits["calls"], 2 * len(campaign["seeds"]))
        assigned = []
        for seed in campaign["seeds"]:
            with self.subTest(seed=seed["key"]):
                self.assertEqual(seed["role"], "implement")
                self.assertFalse(seed.get("depends_on"))
                self.assertTrue(any(p.startswith("tests/test_") for p in seed["paths"]))
                for path in seed["paths"]:
                    self.assertFalse(policy.permits(assigned, path), path)
                    self.assertFalse(any(policy.permits([path], old) for old in assigned), path)
                assigned.extend(seed["paths"])

    def test_import_plan_and_default(self):
        a = dict(self.patch["seeds"][0], paths=["tests/test_a.py", "new.py"])
        b = dict(self.patch["seeds"][0], key="b", question="Independent change")
        self.add(dict(self.patch, seeds=[a, b]))
        plan = parse(self.cli("plan", "demo", "--dry-run", "--json"))
        self.assertEqual(
            {row["seed"]: row["allowed_edits"] for row in plan["dag"]},
            {"a": a["paths"], "b": self.patch["paths"]},
        )
        self.assertEqual(parse(self.show()["scope"]), a["paths"])
        self.assertFalse(self.db("SELECT * FROM attempts"))

    def test_path_constraints(self):
        for paths in (
            [],
            "new.py",
            ["test"],
            ["tests2"],
            ["tests/../new.py"],
            ["tests/test_a.py", "another.py"],
            ["research_manager/policy.py"],
        ):
            with self.subTest(paths=paths), self.assertRaises(ValueError):
                policy.validate(dict(self.patch, seeds=[dict(self.patch["seeds"][0], paths=paths)]))
        with self.assertRaisesRegex(ValueError, "implement role"):
            policy.validate(dict(self.patch, seeds=[dict(self.demo["seeds"][0], paths=["tests"])]))
        with self.assertRaisesRegex(ValueError, "unauthorized"):
            policy.validate_seeds(self.patch["seeds"], {"max_tasks": 4})

    def test_out_of_scope_sibling_file_is_quarantined(self):
        self.patch["seeds"][0]["paths"] = ["new.py"]
        self.launch(write={"old.py": "outside = True\n"})
        self.assertEqual(self.show()["reason"], "quarantine")
        self.assertIsNone(self.show()["candidate_oid"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
