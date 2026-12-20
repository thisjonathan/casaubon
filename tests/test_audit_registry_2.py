"""Duplicate case members should identify the object an editor must fix."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from casaubon import registry


class RegistryDuplicateTests(unittest.TestCase):
    record = '{"title":"T","url":"https://example.invalid","passages":{"p":["union"]}}'

    def setUp(self):
        tree = TemporaryDirectory()
        self.addCleanup(tree.cleanup)
        self.root = Path(tree.name)

    def write_case(self, raw, name="01-trial"):
        folder = self.root / name
        folder.mkdir(exist_ok=True)
        (folder / "dialogue.txt").touch()
        path = folder / "case.json"
        path.write_text(raw, encoding="utf-8")
        return path

    def rejection(self, raw, name="01-trial"):
        path = self.write_case(raw, name)
        with self.assertRaises(ValueError) as error:
            registry.discover(self.root)
        message = str(error.exception)
        self.assertIn(str(path), message)
        return message

    def check_owners(self, broken, key, suffix=""):
        messages = {}
        for owner in ("A", "B"):
            records = {"A": self.record, "B": self.record}
            records[owner] = broken
            raw = ('{"question":"Trial?","documents":{'
                   f'"A":{records["A"]},"B":{records["B"]}' + '}}')
            messages[owner] = self.rejection(raw)
            self.assertIn(f"duplicate JSON key {key!r}", messages[owner])
        self.assertNotEqual(messages["A"], messages["B"])
        for owner, message in messages.items():
            self.assertIn(f"['documents'][{owner!r}]{suffix}", message)

    def test_duplicate_title_identifies_owner(self):
        self.check_owners(self.record.replace('"title":', '"title":"Other","title":'), "title")

    def test_duplicate_passage_identifies_owner(self):
        for spelling in ("p", r"\u0070"):
            with self.subTest(spelling=spelling):
                broken = self.record.replace('"p":', f'"p":["concord"],"{spelling}":')
                self.check_owners(broken, "p", "['passages']")

    def test_root_and_cross_folder_diagnostics(self):
        message = self.rejection('{"question":"?","question":"?","documents":{}}')
        self.assertIn("duplicate JSON key 'question'", message)
        raw = '{"question":"Trial?","documents":{"A":' + self.record + '}}'
        self.write_case(raw)
        self.assertIn("duplicate document A from 01-trial", self.rejection(raw, "02-other"))
