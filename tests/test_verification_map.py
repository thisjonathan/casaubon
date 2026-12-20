"""Check contributor navigation and resolve test names without running them."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs/verification.md"


def targets(source, text):
    links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text)
    return {(source.parent / link).resolve() for link in links}


class VerificationMapTests(unittest.TestCase):
    def test_linked_checks_resolve(self):
        guide = ROOT / "docs/regeneration/README.md"
        self.assertTrue(PAGE.is_file(), PAGE)
        self.assertIn(PAGE, targets(guide, guide.read_text(encoding="utf-8")))
        self.assert_checks_resolve(PAGE.read_text(encoding="utf-8"))

    def test_exchanged_renderer_commands_are_rejected(self):
        self.assertTrue(PAGE.is_file(), PAGE)
        text = PAGE.read_text(encoding="utf-8")
        pattern = r"(?<=-m unittest tests\.)(test_reader|test_replay_html)(?=`)"
        exchange = {"test_reader": "test_replay_html", "test_replay_html": "test_reader"}
        self.assertCountEqual(re.findall(pattern, text), exchange.keys())
        swapped = re.sub(pattern, lambda match: exchange[match[0]], text)
        with self.assertRaisesRegex(AssertionError, "wrong test link"):
            self.assert_checks_resolve(swapped)

    def assert_checks_resolve(self, text):
        linked = targets(PAGE, text)
        for path in linked:
            self.assertTrue(path.is_file(), path)

        commands = [
            (row, command)
            for row in text.splitlines()
            for command in re.findall(r"`([^`]*-m unittest tests\.[^`]+)`", row)
        ]
        self.assertTrue(commands)
        modules = set()
        for row, command in commands:
            self.assertRegex(command, r"^python3(?:\.\d+)? -B -m unittest tests\.test_\w+$")
            name = command.split()[-1]
            module = ROOT / (name.replace(".", "/") + ".py")
            self.assertTrue(module.is_file(), module)
            row_tests = {p for p in targets(PAGE, row) if p.parent == ROOT / "tests"}
            self.assertEqual(row_tests, {module}, f"wrong test link for {command}")
            modules.add(module)
            with self.subTest(command=command):
                loader = unittest.TestLoader()
                suite = loader.loadTestsFromName(name)
                self.assertEqual(loader.errors, [])
                self.assertGreater(suite.countTestCases(), 0)
        self.assertEqual(modules, {p for p in linked if p.parent == ROOT / "tests"})
