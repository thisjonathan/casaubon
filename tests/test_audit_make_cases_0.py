"""Check byte-level drift in either generated module."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from casaubon import make_cases


class MakeCasesDriftTests(unittest.TestCase):
    def test_check_rejects_first_newline_drift_without_writing(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(io.StringIO()):
            root = Path(directory)
            paths = (root / "Councils.agda", root / "Sessions.agda")

            def contents():
                return {path: path.read_bytes() for path in paths}

            with patch.object(make_cases, "AGDA", root):
                make_cases.main([])
                canonical = contents()
                make_cases.main(["--check"])
                self.assertEqual(contents(), canonical)

                for path, data in canonical.items():
                    for newline in (b"\r", b"\r\n"):
                        with self.subTest(module=path.name, newline=newline):
                            changed = data.replace(b"\n", newline, 1)
                            path.write_bytes(changed)
                            with self.assertRaises(SystemExit) as error:
                                make_cases.main(["--check"])
                            self.assertIn(f"{path.name} is stale", str(error.exception.code))
                            self.assertEqual(contents(), canonical | {path: changed})
                    path.write_bytes(data)
