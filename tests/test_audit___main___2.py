"""Plaintext catalog results preserve the transcription across stdout encodings."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class CatalogPlaintextTests(unittest.TestCase):
    def catalog(self, encoding, *args):
        root = Path(__file__).resolve().parents[1]
        with TemporaryDirectory() as folder:
            result = subprocess.run(
                [sys.executable, "-B", "-m", "casaubon", "catalog", *args],
                cwd=folder, capture_output=True,
                env={**os.environ, "PYTHONPATH": str(root), "PYTHONIOENCODING": encoding},
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return result.stdout

    def test_word_preserves_key_and_transcription(self):
        expected = "τω  1\n  nicaea-son[35:37] τῷ\n".encode("utf-8")
        for encoding in ("ascii:ignore", "ascii:replace", "ascii", "utf-16", "utf-8"):
            with self.subTest(encoding=encoding):
                self.assertEqual(self.catalog(encoding, "--word", "τῷ"), expected)

    def test_excerpt_and_mapped_phrase_preserve_utf8_bytes(self):
        for args in (("--id", "nicaea-son"), ("--phrase", "τῷ πατρὶ", "--with-mapping")):
            baseline = self.catalog("utf-8", *args)
            self.assertIn("τῷ πατρὶ".encode("utf-8"), baseline)
            for encoding in ("ascii", "ascii:ignore", "ascii:replace", "utf-16"):
                with self.subTest(args=args, encoding=encoding):
                    self.assertEqual(self.catalog(encoding, *args), baseline)
