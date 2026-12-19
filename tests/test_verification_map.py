"""Check contributor navigation and resolve test names without running them."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class VerificationMapTests(unittest.TestCase):
    def test_linked_checks_resolve(self):
        guide = ROOT / "docs/regeneration/README.md"
        page = ROOT / "docs/verification.md"
        self.assertTrue(page.is_file(), page)

        def targets(source):
            links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", source.read_text(encoding="utf-8"))
            return {(source.parent / link).resolve() for link in links}

        self.assertIn(page, targets(guide))
        linked = targets(page)
        for path in linked:
            self.assertTrue(path.is_file(), path)

        commands = re.findall(r"`([^`\n]*-m unittest tests\.[^`\n]+)`",
                              page.read_text(encoding="utf-8"))
        self.assertTrue(commands)
        modules = set()
        for command in commands:
            with self.subTest(command=command):
                self.assertRegex(command, r"^python3(?:\.\d+)? -B -m unittest tests\.test_\w+$")
                name = command.split()[-1]
                module = ROOT / (name.replace(".", "/") + ".py")
                self.assertTrue(module.is_file(), module)
                modules.add(module)
                loader = unittest.TestLoader()
                suite = loader.loadTestsFromName(name)
                self.assertEqual(loader.errors, [])
                self.assertGreater(suite.countTestCases(), 0)
        self.assertEqual(modules, {p for p in linked if p.parent == ROOT / "tests"})
