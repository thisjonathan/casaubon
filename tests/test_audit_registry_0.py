"""Discovery ignores hidden names before inspecting directory metadata."""
import errno
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import registry


def write_case(folder):
    folder.mkdir()
    (folder / "dialogue.txt").touch()
    (folder / "case.json").write_text('{"question":"?","documents":{}}', encoding="utf-8")


def discover_with_failure(root, target):
    inspected = []
    is_dir = Path.is_dir

    def inspect(path):
        inspected.append(path)
        if path == target:
            raise OSError(errno.ENAMETOOLONG, "metadata probe", str(path))
        return is_dir(path)

    with patch.object(Path, "is_dir", inspect):
        try:
            return inspected, registry.discover(root), None
        except Exception as error:
            return inspected, None, error


class RegistryDiscoveryTests(unittest.TestCase):
    def test_hidden_directories_need_no_metadata(self):
        for name in (".h", "_h"):
            for visible in (False, True):
                with self.subTest(name=name, visible=visible), TemporaryDirectory() as directory:
                    root = Path(directory)
                    hidden = root / name
                    hidden.mkdir()
                    if visible:
                        write_case(root / "01-a")

                    inspected, result, error = discover_with_failure(root, hidden)
                    self.assertNotIn(hidden, inspected, repr(error))
                    if visible:
                        self.assertIsNone(error)
                        cases, books = result
                        self.assertEqual(list(cases), ["01"])
                        self.assertEqual(cases["01"].folder, root / "01-a")
                        self.assertEqual(books, {})
                    else:
                        self.assertIsInstance(error, ValueError)
                        self.assertEqual(str(error), f"No source cases in {root}")

    def test_visible_metadata_failure_propagates(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            write_case(root / "01-a")
            target = root / "02-b"
            write_case(target)
            inspected, _, error = discover_with_failure(root, target)
            self.assertIn(target, inspected)
            self.assertIsInstance(error, OSError)
            self.assertEqual(error.errno, errno.ENAMETOOLONG)
            self.assertEqual(error.filename, str(target))

    def test_visible_case_names_and_selectors(self):
        for name, reason in (
            ("02-b--c", "case name must look like 01-nicaea"),
            ("01-b", "duplicate case number 01"),
            ("02-a", "duplicate case selector 'a'"),
            ("02-all", "reserved case selector 'all'"),
        ):
            with self.subTest(name=name), TemporaryDirectory() as directory:
                root = Path(directory)
                write_case(root / "01-a")
                write_case(root / name)
                with self.assertRaisesRegex(ValueError, reason):
                    registry.discover(root)
