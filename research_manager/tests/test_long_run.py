"""Long campaign limits and the distinction between investigations and edit grants."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fixture import Repo

from research_manager import policy, process
from research_manager.catalog_program import definition
from research_manager.store import PACKAGE, parse


class Budgets(unittest.TestCase):
    def test_disk_limit_is_opt_in_and_bounded(self):
        self.assertEqual(process.Storage(None, policy.campaign_limits({})).limit, 2 << 30)
        for value in (True, "10", 0, 0.01, -1, 32769):
            with self.subTest(value=value), self.assertRaises(ValueError):
                policy.campaign_limits({"limits": {"state_mib": value}})
        limits = policy.campaign_limits({"limits": {"state_mib": 12288}})
        self.assertEqual(process.Storage(None, limits).limit, 12 << 30)

    def test_large_history_is_sampled_but_free_space_is_always_checked(self):
        disk = process.Storage(None, {"state_mib": 4096})
        with (
            patch.object(process, "size", side_effect=[10, disk.limit - 1, disk.limit]) as scan,
            patch("shutil.disk_usage") as usage,
            patch("time.monotonic") as clock,
        ):
            usage.return_value.free = 10 << 30
            clock.return_value = 100
            self.assertFalse(disk.full())
            self.assertFalse(disk.full())
            usage.return_value.free = 0
            self.assertTrue(disk.full())
            scan.assert_called_once_with(None, disk.limit)
            usage.return_value.free = 10 << 30
            clock.return_value = 116
            self.assertFalse(disk.full())
            self.assertTrue(disk.full())

    def test_state_size_does_not_follow_symlinks(self):
        with tempfile.TemporaryDirectory() as base:
            state = Path(base) / "state"
            folder = state / "tree"
            folder.mkdir(parents=True)
            (folder / "log").write_bytes(b"data")
            (Path(base) / "large").write_bytes(b"x" * 10000)
            (folder / "loop").symlink_to(state)
            (folder / "external").symlink_to(Path(base) / "large")
            self.assertEqual(process.size(state), sum(p.lstat().st_size for p in folder.iterdir()))

    def test_no_wider_scope_or_direct_writes_from_investigations(self):
        seed = {"key": "a", "question": "What fails?", "role": "experiment", "accept": ["Replay"]}
        for edits in ([], ["tests2"], ["tests/.."], ["README.md"], ["research_manager"]):
            with self.subTest(edits=edits), self.assertRaises(ValueError):
                policy.validate_seeds(
                    [dict(seed, followup_paths=edits)], {"max_tasks": 2}, ["tests"]
                )
        for role in ("implement", "synthesize"):
            with self.assertRaises(ValueError):
                policy.validate_seeds(
                    [dict(seed, role=role, followup_paths=["tests"])], {"max_tasks": 2}, ["tests"]
                )
        with self.assertRaises(ValueError):
            policy.validate_seeds([dict(seed, followup_paths=["tests"])], {"max_tasks": 2})


class CatalogProgram(Repo):
    def test_full_program_at_a_tightened_budget(self):
        plan = definition("continuation", 36, 1000, 2)
        seeds = plan["seeds"]
        self.assertEqual(len(seeds), 500)
        self.assertEqual(len({policy.normalized(t["question"]) for t in seeds}), len(seeds))
        self.assertEqual(plan, definition("continuation", 36, 1000, 2))
        self.assertEqual(plan["limits"]["wall_minutes"], 2160)
        self.assertEqual(plan["limits"]["jobs"], 2)
        self.assertGreaterEqual(sum(t["role"] == "implement" for t in seeds), 75)
        self.assertEqual(sum(t["key"].startswith("study_") for t in seeds), 13)
        for seed in seeds:
            self.assertFalse(seed.get("depends_on"))
            field = "paths" if seed["role"] == "implement" else "followup_paths"
            paths = seed[field]
            self.assertTrue(any(p.startswith("tests/test_") for p in paths))
            self.assertFalse(set(paths) & {"docs", "tests", "casaubon"})
            for path in seed["inputs"]:
                self.assertTrue((PACKAGE.parent / path).exists(), path)
        self.add(plan)
        preview = parse(self.cli("plan", "continuation", "--dry-run", "--json"))
        self.assertEqual(len(preview["dag"]), 500)
        self.assertFalse(self.db("SELECT 1 FROM attempts"))
        for row, task in zip(preview["dag"], seeds):
            self.assertEqual(row["seed"], task["key"])
            self.assertEqual(row["allowed_edits"], task.get("paths", []))
            self.assertEqual(row.get("followup_paths"), task.get("followup_paths"))
        self.cli(
            "run",
            "continuation",
            "--rolling-head",
            "--implementation-followups",
            "--auto-revise",
            "--max-calls",
            "4",
            *self.script({"work": {"kind": "negative"}}),
        )
        self.assertEqual(len(self.db("SELECT 1 FROM attempts")), 4)
        self.assertEqual(len(self.db("SELECT 1 FROM tasks WHERE state='ready'")), 498)
        self.cli("run", "continuation", "--max-calls", "1000")
        self.assertEqual(len(self.db("SELECT 1 FROM attempts")), 4)

    def test_input_bounds_and_priority(self):
        for args in ((0, 12, 2), (49, 12, 2), (24, 1, 1), (24, 3601, 1), (36, 10, 5)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                definition("demo", *args)
        plan = definition("small", 24, 8, 4)
        self.assertEqual(plan["limits"]["calls"], 8)
        self.assertEqual(len(plan["seeds"]), 4)
        edits = set()
        for task in plan["seeds"]:
            self.assertFalse(edits.intersection(task["paths"]))
            edits.update(task["paths"])
