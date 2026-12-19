"""Check diagnostic labels at the Python file-input boundary."""
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon.lint import check_input, human


class LintPathTests(unittest.TestCase):
    def test_path_diagnostics_match_string_paths(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "trial.txt"
            for text, bindings, code, severity in (
                ("pop\n", False, "REJECTED", "error"),
                ("A ? one will\n", True, "AMBIGUOUS", "warning"),
            ):
                with self.subTest(code=code):
                    path.write_text(text, encoding="utf-8")
                    rows = check_input(path, bindings=bindings)
                    self.assertEqual(rows, check_input(str(path), bindings=bindings))
                    self.assertEqual(len(rows), 1)
                    row = rows[0]
                    self.assertEqual(row["file"], str(path))
                    self.assertEqual((row["line"], row["code"], row["severity"]),
                                     (1, code, severity))
                    self.assertEqual(json.loads(json.dumps(rows)), rows)
                    self.assertIn(f"{path}:1:", human(row))

    def test_balanced_path_and_stdin_label(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "trial.txt"
            path.write_text("push\npop\n", encoding="utf-8")
            self.assertEqual(check_input(path), [])
        with patch("sys.stdin", buffer=BytesIO(b"pop\n")):
            self.assertEqual(check_input(None)[0]["file"], "<stdin>")
