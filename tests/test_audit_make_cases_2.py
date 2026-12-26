"""Locate stale declarations in a generated pair without rewriting either file."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from casaubon import dialogue, make_cases


class MakeCasesLocationTests(unittest.TestCase):
    def test_check_locates_first_differing_line(self):
        moves = [
            "use 681", "B read will personal", "B ? one will",
            "B uses 2014", "B uses none", "B ? one will",
        ]
        samples = dialogue.run(moves, quiet=True).samples
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(io.StringIO()), \
                patch.object(make_cases, "AGDA", Path(directory)), \
                patch.object(make_cases, "examples", return_value=samples):
            councils = Path(directory) / "Councils.agda"
            sessions = Path(directory) / "Sessions.agda"

            def contents():
                return {path: path.read_bytes() for path in (councils, sessions)}

            make_cases.main([])
            original = contents()
            make_cases.main(["--check"])
            self.assertEqual(contents(), original)

            def check_drift(path, changed, line):
                self.assertNotEqual(changed, original[path])
                path.write_bytes(changed)
                try:
                    with self.assertRaises(SystemExit) as error:
                        make_cases.main(["--check"])
                    self.assertEqual(contents(), original | {path: changed})
                    message = str(error.exception.code)
                    self.assertIn(f"{path.name} is stale", message)
                    self.assertIn("Run python3 -m casaubon generate", message)
                    self.assertRegex(message, rf"\bline {line}\b")
                finally:
                    path.write_bytes(original[path])

            data = original[sessions]
            lines = data.splitlines(keepends=True)
            for number, line in ((1, 28), (2, 32)):
                with self.subTest(answer=number):
                    signature = lines[line - 1]
                    self.assertTrue(signature.startswith(f"  answer-{number} : ".encode()))
                    self.assertTrue(signature.endswith(b" unsettled\n"))
                    changed = signature.replace(b"unsettled", b"supported")
                    check_drift(sessions, data.replace(signature, changed, 1), line)

            with self.subTest(module="Councils"):
                changed = original[councils].replace(b"module Councils", b"module Other", 1)
                check_drift(councils, changed, 2)

            prefix = b"".join(lines[:27])
            for kind, suffix in (
                ("CRLF", data[len(prefix):].replace(b"\n", b"\r\n", 1)),
                ("truncated", b""),
                ("invalid UTF-8", b"\xff" + data[len(prefix) + 1:]),
            ):
                with self.subTest(drift=kind):
                    check_drift(sessions, prefix + suffix, 28)
            with self.subTest(drift="extra bytes"):
                check_drift(sessions, data + b"extra", len(lines) + 1)
