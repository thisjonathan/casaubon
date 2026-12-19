"""Catalog JSON must preserve the original Unicode across stdout encodings."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


class CatalogEncodingTests(unittest.TestCase):
    def catalog_json(self, encoding, *args):
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon", "catalog", *args, "--json"],
            cwd=Path(__file__).resolve().parents[1], capture_output=True,
            env={**os.environ, "PYTHONIOENCODING": encoding},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        return result.stdout

    def test_edition_survives_backslash_replacement(self):
        baseline = self.catalog_json("utf-8", "arius-ages")
        actual = self.catalog_json("ascii:backslashreplace", "arius-ages")
        self.assertEqual(actual, baseline)
        rows = json.loads(actual.decode("utf-8"))
        self.assertEqual(rows, json.loads(baseline.decode("utf-8")))
        self.assertEqual([row["id"] for row in rows], ["arius-ages"])
        self.assertEqual(rows[0]["edition"],
                         "Fourth Century Christianity · Urkunde 1, Theodoret column (GCS 44, pp. 25–26)")

    def test_word_preserves_key_and_transcription(self):
        expected = [{"word": "τω", "count": 1, "occurrences": [
            {"id": "nicaea-son", "start": 35, "end": 37, "form": "τῷ"},
        ]}]
        for encoding in ("ascii:replace", "ascii"):
            with self.subTest(encoding=encoding):
                actual = self.catalog_json(encoding, "--word", "τῷ")
                self.assertEqual(json.loads(actual.decode("utf-8")), expected)
                self.assertEqual(actual, (json.dumps(expected, ensure_ascii=False, indent=2) + "\n").encode())

    def test_mapped_phrase_keeps_object_schema(self):
        args = ("--phrase", "τῷ πατρὶ", "--with-mapping")
        baseline = self.catalog_json("utf-8", *args)
        for encoding in ("ascii:replace", "ascii"):
            with self.subTest(encoding=encoding):
                actual = self.catalog_json(encoding, *args)
                self.assertEqual(actual, baseline)
                result = json.loads(actual.decode("utf-8"))
                self.assertEqual(set(result), {"hits", "truncated"})
                self.assertIs(result["truncated"], False)
                self.assertEqual([hit["form"] for hit in result["hits"]], ["τῷ πατρὶ"])
                mapping = result["hits"][0]["mapping"]
                self.assertEqual(mapping["document"], "325")
                self.assertEqual(mapping["grants"], {
                    "!created(word)": "Profession §1",
                    "sameessence(word,father)": "Profession §1",
                })
