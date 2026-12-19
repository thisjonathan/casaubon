"""Check drift confined to the transcript certificates."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from casaubon import make_cases


class MakeCasesContractTests(unittest.TestCase):
    def test_check_rejects_truncated_sessions_when_councils_is_current(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            councils = make_cases.AGDA / "Councils.agda"
            shutil.copyfile(councils, root / councils.name)
            sessions = root / "Sessions.agda"
            sessions.touch()

            with patch.object(make_cases, "AGDA", root), redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    make_cases.main(["--check"])

            self.assertIn("Sessions.agda", str(error.exception.code))
            self.assertEqual(sessions.read_bytes(), b"")
