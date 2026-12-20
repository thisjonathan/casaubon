"""Check discovery independently of the CLI's imports."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def import_probe(*blocked):
    return f"""
import runpy, sys

for name in {blocked!r}:
    sys.modules["casaubon." + name] = None
runpy.run_module("casaubon", run_name="__main__", alter_sys=True)
"""


OFFLINE_PROBE = import_probe("registry", "dialogue", "catalog", "explore", "make_cases")


class CommandInventoryTests(unittest.TestCase):
    def assert_independent(self, probe, *args):
        ordinary = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", *args], cwd=ROOT, capture_output=True,
        )
        self.assertEqual(ordinary.returncode, 0, ordinary.stderr)
        self.assertEqual(ordinary.stderr, b"")
        self.assertTrue(ordinary.stdout)
        result = subprocess.run(
            [sys.executable, "-B", "-c", probe, *args], cwd=ROOT, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        self.assertEqual(result.stdout, ordinary.stdout)
        return result.stdout

    def test_explore_without_catalog_or_registry(self):
        output = self.assert_independent(import_probe("registry", "catalog"), "explore")
        self.assertIn(b"Immediate, named", output)
        self.assertIn(b"abc   4 vertices, 2 edges", output)

    def test_subcommand_help_without_execution_modules(self):
        for command in ("run", "source", "list", "explore", "generate", "check", "describe"):
            with self.subTest(command=command):
                output = self.assert_independent(OFFLINE_PROBE, command, "--help")
                self.assertIn(f"usage: python3 -m casaubon {command} ".encode(), output)

    def test_help_without_execution_modules(self):
        ordinary = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", "--help"],
            cwd=ROOT, capture_output=True,
        )
        self.assertEqual(ordinary.returncode, 0, ordinary.stderr)
        self.assertEqual(ordinary.stderr, b"")
        first_words = [line.split()[0] for line in ordinary.stdout.splitlines() if line.strip()]
        for name in (b"list", b"catalog", b"run", b"source", b"explore",
                     b"generate", b"check", b"describe"):
            self.assertIn(name, first_words)
        for flags in ([], ["--help"], ["-h"]):
            with self.subTest(flags=flags):
                result = subprocess.run(
                    [sys.executable, "-B", "-c", OFFLINE_PROBE, *flags],
                    cwd=ROOT, capture_output=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, b"")
                self.assertEqual(result.stdout, ordinary.stdout)

    def test_describe_without_execution_modules(self):
        from casaubon.commands import command_inventory

        rows = command_inventory()
        for flags in ([], ["--json"]):
            with self.subTest(flags=flags):
                result = subprocess.run(
                    [sys.executable, "-B", "-c", OFFLINE_PROBE, "describe", *flags],
                    cwd=ROOT, capture_output=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, b"")
                if flags:
                    self.assertEqual(json.loads(result.stdout), {
                        "version": 1, "command": "describe",
                        "commands": json.loads(json.dumps(rows)),
                    })
                else:
                    self.assertEqual(result.stdout.decode().splitlines(), [
                        f"{row['name']:<26} {row['summary']}" for row in rows
                    ])

    def test_offline_inventory_matches_describe(self):
        self.assertTrue((ROOT / "casaubon/commands.py").is_file())
        probe = """
import json, os, sys

def audit(event, args):
    if event == "open" and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
        raise AssertionError(args)
    if event in {"os.mkdir", "os.remove", "os.rename", "os.rmdir"}:
        raise AssertionError((event, args))

sys.addaudithook(audit)
from casaubon import commands
assert callable(getattr(commands, "command_inventory", None))
rows = commands.command_inventory()
print(json.dumps([rows, sorted(m for m in sys.modules if m.startswith("casaubon."))]))
"""
        result = subprocess.run([sys.executable, "-B", "-c", probe], cwd=ROOT,
                                capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows, loaded = json.loads(result.stdout)
        self.assertEqual(loaded, ["casaubon.commands"])
        output = subprocess.check_output(
            [sys.executable, "-B", "-m", "casaubon", "describe", "--json"], cwd=ROOT)
        self.assertEqual(rows, json.loads(output)["commands"])

        compatibility = """
from casaubon import __main__, commands
assert __main__.command_inventory is commands.command_inventory
"""
        subprocess.run([sys.executable, "-B", "-c", compatibility], cwd=ROOT, check=True)
