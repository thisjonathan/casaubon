"""Check duplicate catalog members, passage IDs and CLI selectors."""

import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from casaubon import catalog
from casaubon.registry import ROOT, SOURCES
from tests.test_sources import invoke


class CatalogSelectorTests(unittest.TestCase):
    def test_repeated_id(self):
        for selectors in (
            ("--id", "missing", "--id", "nicaea-before"),
            ("--id", "arius-before", "--i", "nicaea-before"),
            ("--id", "arius-before", "--id", "arius-before"),
            ("--i=arius-before", "--id=nicaea-before"),
        ):
            with self.subTest(selectors=selectors):
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "casaubon", "catalog", *selectors, "--json"],
                    cwd=ROOT, capture_output=True, encoding="utf-8",
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertIn("--id may only be specified once", result.stderr)

    def test_single_id(self):
        command = ("-B", "-m", "casaubon", "catalog")
        self.assertIn("at most once", invoke(*command, "--help"))
        error = invoke(*command, "--id", "missing", "--json", ok=False)
        self.assertIn("unknown passage 'missing'", error)
        single = invoke(*command, "--id", "nicaea-before", "--json")
        self.assertEqual([row["id"] for row in json.loads(single)], ["nicaea-before"])
        self.assertEqual(invoke(*command, "--i", "nicaea-before", "--case", "01",
                                "--document", "325", "--json"), single)


class CatalogLocationTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "trial.json"
        self.rows = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))[:2]

    def test_duplicate_member_reports_entry(self):
        for index, row in enumerate(self.rows, 1):
            for value in (row["id"], "other"):
                with self.subTest(entry=index, value=value):
                    records = [json.dumps(r) for r in self.rows[:index]]
                    # Insert raw JSON so both members reach the decoder.
                    records[-1] = '{"id":' + json.dumps(value) + ',' + records[-1][1:]
                    self.path.write_text("[" + ",".join(records) + "]", encoding="utf-8")
                    with self.assertRaises(ValueError) as caught:
                        catalog.load(self.path)
                    self.assertEqual(str(caught.exception),
                                     f"{self.path} — entry {index} — duplicate JSON key 'id'")

    def test_nested_duplicate_reports_enclosing_entry(self):
        for index, row in enumerate(self.rows, 1):
            for raw, diagnostic in (
                ('{"x":1,"x":1}', "duplicate JSON key 'x'"),
                ('{"inner":[{"x":1,"x":2}]}', "duplicate JSON key 'x'"),
                ('{"x":1}', "invalid id"),
            ):
                with self.subTest(entry=index, raw=raw):
                    records = [json.dumps(r) for r in self.rows[:index - 1]]
                    record = json.dumps({**row, "id": None})
                    records.append(record.replace('"id": null', '"id": ' + raw))
                    self.path.write_text("[" + ",".join(records) + "]", encoding="utf-8")
                    with self.assertRaises(ValueError) as caught:
                        catalog.load(self.path)
                    self.assertEqual(str(caught.exception),
                                     f"{self.path} — entry {index} — {diagnostic}")

    def test_field_order_and_duplicate_passage(self):
        reordered = [dict(reversed(row.items())) for row in self.rows]
        self.path.write_text(json.dumps(reordered), encoding="utf-8")
        self.assertEqual(catalog.load(self.path), catalog.load()[:2])

        first = self.rows[0]
        self.path.write_text(json.dumps([first, reordered[0]]), encoding="utf-8")
        with self.assertRaises(ValueError) as caught:
            catalog.load(self.path)
        self.assertEqual(str(caught.exception),
                         f"{self.path} — entry 2 — duplicate passage {first['id']}")
