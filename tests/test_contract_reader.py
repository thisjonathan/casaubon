"""Check that a passage can identify a document without linking any grants."""

import unittest
from dataclasses import replace
from unittest.mock import patch

from casaubon import catalog, reader
from casaubon.registry import DOCS
from tests.test_reader import snapshot


class ReaderContractTests(unittest.TestCase):
    def test_document_mapping_survives_empty_grant_selection(self):
        passage = next(p for p in catalog.load() if p.id == "nicaea-son")
        # Hypothetically retain the attribution but withdraw both grant links.
        with patch.object(catalog, "load", return_value=(replace(passage, grants=()),)):
            row, = snapshot(reader.render())

        doc = DOCS["325"]
        self.assertEqual(row["passage"]["document"], "325")
        self.assertIsNotNone(row["mapping"])
        self.assertEqual(row["mapping"]["title"], doc.title)
        self.assertEqual(row["mapping"]["path"], f"sources/{doc.case}/case.json")
        self.assertEqual(row["mapping"]["locators"], {})
