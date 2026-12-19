"""Check publication of plaintext results across the CLI process boundary."""
from contextlib import redirect_stdout
import errno
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from casaubon import dialogue
from casaubon.registry import CASES, ROOT


class PublicationTests(unittest.TestCase):
    def invoke(self, *args, encoding="utf-8"):
        return subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", *args], cwd=ROOT,
            capture_output=True, env={**os.environ, "PYTHONIOENCODING": encoding},
        )

    def rejected(self, diagnostic, *args, encoding="utf-8"):
        result = self.invoke(*args, encoding=encoding)
        self.assertEqual(result.returncode, 1)
        self.assertIn(diagnostic, result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)
        self.assertEqual(result.stdout, b"")

    def successful(self, *args, encoding="utf-8"):
        result = self.invoke(*args, encoding=encoding)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return result.stdout

    def test_source(self):
        expected = (
            "Constantinople III · 680–681 [681]\n"
            "https://www.papalencyclicals.net/councils/ecum06.htm\n"
            "sources/07-wills/case.json\n\nSUPPORTED  mind(word)\n"
            "  mind(word)  ←  681 · Exposition, following the five synods\n"
        )
        self.assertEqual(self.successful("source", "681", "mind(word)"), expected.encode())
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                self.rejected(b"mind argument 1 needs Person, got icon (Image).",
                              "source", "681", "mind(icon)", *flags)

    def test_failed_emission(self):
        with TemporaryDirectory() as folder:
            for name, diagnostic in (
                ("bad.txt", b"Choose a fresh module name"),
                ("Missing/Trial.agda", os.strerror(errno.ENOENT).encode()),
            ):
                path = Path(folder) / name
                for flags in ((), ("--quiet",), ("--json",)):
                    with self.subTest(name=name, flags=flags):
                        self.rejected(diagnostic, "run", "07", "--emit", path, *flags)
                        self.assertFalse(path.exists())

    def test_unencodable_replay_leaves_destination_fresh(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "Ascii.agda"
            self.rejected(b"'ascii' codec can't encode", "run", "07", "--emit", path,
                          encoding="ascii")
            self.assertFalse(path.exists())

    def test_unencodable_notice_leaves_destination_fresh(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "é" / "Quiet.agda"
            path.parent.mkdir()
            args = ("run", "07", "--quiet", "--emit", path)
            self.rejected(b"'ascii' codec can't encode", *args, encoding="ascii")
            self.assertFalse(path.exists())

            expected = f"Wrote 10 query certificates to {path}.\n10 judgments in 1 case.\n"
            self.assertEqual(self.successful(*args), expected.encode())
            certificate = path.read_bytes()
            self.assertIn(b"module Quiet where", certificate)
            path.unlink()
            self.assertEqual(self.successful(*args, encoding="ascii:replace"),
                             expected.encode("ascii", "replace"))
            self.assertEqual(path.read_bytes(), certificate)
            path.unlink()
            self.assertEqual(self.successful(*args, "--json", encoding="ascii"),
                             self.successful("run", "07", "--json"))
            self.assertEqual(path.read_bytes(), certificate)

    def test_replay_and_fresh_emission(self):
        with redirect_stdout(StringIO()) as transcript:
            print("\n07-wills · Can one personal will coexist with two natural wills?")
            dialogue.replay(CASES["07"].path)
        replay = transcript.getvalue().encode()
        totals = b"10 judgments in 1 case.\n"
        self.assertEqual(self.successful("run", "07"), replay + totals)
        self.assertEqual(self.successful("run", "07", "--quiet"), totals)
        data = self.successful("run", "07", "--json")
        self.assertEqual(len(json.loads(data)["samples"]), 10)
        with TemporaryDirectory() as folder:
            for module, flags, prefix in (
                ("Trial", (), replay),
                ("Quiet", ("--quiet",), b""),
                ("Json", ("--json",), None),
            ):
                path = Path(folder) / (module + ".agda")
                notice = f"Wrote 10 query certificates to {path}.\n".encode()
                expected = data if prefix is None else prefix + notice + totals
                args = ("run", "07", "--emit", path, *flags)
                self.assertEqual(self.successful(*args), expected)
                self.assertIn(f"module {module} where".encode(), path.read_bytes())
                path.write_bytes(b"keep this file")
                self.rejected(os.strerror(errno.EEXIST).encode(), *args)
                self.assertEqual(path.read_bytes(), b"keep this file")
