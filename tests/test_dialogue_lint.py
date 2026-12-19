"""Exercise the linter as a reader would, including raw stdin bytes."""
from importlib.util import find_spec
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from casaubon.dialogue import replay
from casaubon.registry import ROOT


class DialogueLintTests(unittest.TestCase):
    def lint(self, *args, data=b"", status=0):
        self.assertIsNotNone(find_spec("casaubon.lint"), "missing dialogue linter")
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.lint", *args],
            cwd=ROOT, input=data, capture_output=True)
        self.assertEqual(result.returncode, status, (result.stdout, result.stderr))
        self.assertEqual(result.stderr, b"")
        return result.stdout.decode("utf-8")

    def test_stdin_physical_lines(self):
        data = b"push\rpop\nA ? one will\n"
        output = self.lint("--json", data=data, status=1)
        self.assertEqual(output, self.lint("--strict", "--json", data=data, status=1))
        rows = json.loads(output)
        self.assertEqual([(r["file"], r["line"], r["code"]) for r in rows],
                         [("<stdin>", 1, "REJECTED"), ("<stdin>", 2, "AMBIGUOUS")])
        self.assertIn("Expected use", rows[0]["message"])
        self.assertEqual(self.lint("--strict", data=b"#\rpop"), "")
        self.assertIn("<stdin>:1", self.lint("--strict", data=b"push\rpop", status=1))
        for end in (b"\n", b"\r\n"):
            data = end.join([b"push", b"pop", b"A ? one will", b""])
            output = self.lint("--json", data=data)
            self.assertEqual(output, self.lint("--json", "--strict", data=data, status=1))
            self.assertEqual([r["line"] for r in json.loads(output)], [3])

    def test_file_replay_lines(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "trial.txt"
            path.write_bytes(b"push\rpop\nA ? one will\n")
            self.assertEqual(replay(path, quiet=True).line, 3)
            rows = json.loads(self.lint("--json", path))
            self.assertEqual([(r["line"], r["code"]) for r in rows], [(3, "AMBIGUOUS")])
            data = b"push\rpop\nA ? one will\xe2\x80\xa8pop"
            path.write_bytes(data)
            with self.assertRaisesRegex(ValueError, "trial.txt:4 No open"):
                replay(path, quiet=True)
            rows = json.loads(self.lint("--json", path, status=1))
            self.assertEqual([(r["line"], r["code"]) for r in rows],
                             [(3, "AMBIGUOUS"), (4, "REJECTED")])
            self.assertEqual(path.read_bytes(), data)
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_physical_lines_and_unclosed_frames(self):
        data = b"# header\n\npop\npush # outer\npush\npush extra\npop\npush\n"
        rows = json.loads(self.lint("--json", data=data, status=1))
        self.assertEqual([(r["line"], r["code"]) for r in rows],
                         [(3, "REJECTED"), (4, "UNCLOSED"), (6, "REJECTED"),
                          (8, "UNCLOSED")])
        self.assertTrue(all(r["severity"] == "error" for r in rows))
        self.assertIn("No open supposition", rows[0]["message"])

    def test_recovery_and_declarations(self):
        data = b"""use 681
A read will natural
push
use 681 missing
B uses missing
B read will unknown
B by unknown
A&B ? fusion
push
B ? one will
C + god(icon)
A&B&C ? fusion
A&B ? god(icon)
pop
A&B ? fusion
A read will missing
A ? one will
pop
A ? one will
A by title
"""
        rows = json.loads(self.lint("--json", data=data, status=1))
        self.assertEqual([r["line"] for r in rows], [4, 5, 6, 7, 8, 10, 11, 13, 15, 16])
        self.assertEqual([r["code"] for r in rows],
                         ["REJECTED"] * 5 + ["AMBIGUOUS", "ILL-TYPED"] + ["REJECTED"] * 3)
        for row, message in zip(rows, ["Unknown source", "Unknown source", "Unknown reading",
                                       "Unknown rule", "Pool declared", "Choose a reading",
                                       "needs Person", "needs Person", "Pool declared",
                                       "Unknown reading"], strict=True):
            self.assertIn(message, row["message"])

    def test_multiple_files_and_human_output(self):
        with TemporaryDirectory() as folder:
            a, b = Path(folder) / "α", Path(folder) / "β"
            a.write_bytes(b"A read will natural\npush\n")
            b.write_bytes("pop\nA ? one will\nuse ξ\n".encode())
            output = self.lint(a, b, status=1)
            self.assertEqual(output, self.lint(a, b, status=1))
            self.assertEqual([line.split(": ", 1)[0] for line in output.splitlines()],
                             [f"{a}:2", f"{b}:1", f"{b}:2", f"{b}:3"])
            self.assertIn("warning AMBIGUOUS", output)
            self.assertIn("error REJECTED", output)
            self.assertIn("Unknown source ξ", output)

    def test_input_errors(self):
        data = b"#\rpop\n\xff"
        rows = json.loads(self.lint("--json", data=data, status=2))
        self.assertEqual(rows[0]["line"], 2)
        self.assertIn("UTF-8", rows[0]["message"])
        with TemporaryDirectory() as folder:
            path = Path(folder) / "bad.txt"
            path.write_bytes(data)
            rows = json.loads(self.lint("--json", "--strict", path, path.parent / "absent",
                                        "sources/08-images/dialogue.txt", status=2))
            self.assertEqual([r["line"] for r in rows], [3, None, 7, 8])
            self.assertEqual([r["code"] for r in rows], ["INPUT", "INPUT", "ILL-TYPED", "ILL-TYPED"])

    def test_shipped_transcripts(self):
        files = sorted(p.relative_to(ROOT) for p in ROOT.glob("sources/*/dialogue.txt"))
        self.assertEqual(len(files), 13)
        output = self.lint("--json", *files)
        self.assertEqual(output, self.lint("--strict", "--json", *files, status=1))
        rows = json.loads(output)
        self.assertTrue(all(r["severity"] == "warning" for r in rows))
        self.assertEqual([(r["file"], r["line"], r["code"]) for r in rows], [
            ("sources/02-hypostasis/dialogue.txt", 3, "AMBIGUOUS"),
            ("sources/04-ephesus/dialogue.txt", 13, "ILL-TYPED"),
            ("sources/04-ephesus/dialogue.txt", 14, "AMBIGUOUS"),
            ("sources/06-one-nature/dialogue.txt", 3, "AMBIGUOUS"),
            ("sources/07-wills/dialogue.txt", 3, "AMBIGUOUS"),
            ("sources/08-images/dialogue.txt", 7, "ILL-TYPED"),
            ("sources/08-images/dialogue.txt", 8, "ILL-TYPED"),
        ])
