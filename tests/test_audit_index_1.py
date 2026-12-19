"""Check the source path guidance in a saved Markdown index."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class SourcePathTests(unittest.TestCase):
    def test_repository_relative_paths_from_decoy_directory(self):
        root = Path(__file__).resolve().parents[1]
        self.assertTrue((root / "casaubon/index.py").is_file())
        from casaubon import index
        self.assertTrue(callable(getattr(index, "render", None)))

        expected = index.render().encode("utf-8")
        with TemporaryDirectory() as folder:
            sources = Path(folder) / "sources"
            case = sources / "07-wills"
            case.mkdir(parents=True)
            for path in (sources / "catalog.json", case / "case.json", case / "dialogue.txt"):
                path.write_text("unrelated content", encoding="utf-8")
            for cwd in (root, folder):
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "casaubon.index"], cwd=cwd,
                    env=dict(os.environ, PYTHONPATH=str(root)), capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected)

        intro, marker, _ = expected.decode("utf-8").partition('<a id="ref-cases">')
        self.assertTrue(marker)
        self.assertIn("Paths starting with `sources/` are relative to the Casaubon repository root.",
                      intro)
