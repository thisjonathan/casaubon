"""The published archive must contain the articles linked from its entry points."""

import re
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts import package


class OfflineArchiveTests(unittest.TestCase):
    def test_reader_links_and_studies_ship_in_the_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "Casaubon.zip"
            package.build(target)
            with ZipFile(target) as archive:
                files = set(archive.namelist())
                for group in ("studies", "laws"):
                    pages = list((package.ROOT / "docs" / group).glob("*.md"))
                    self.assertTrue(pages)
                    for page in pages:
                        name = "Casaubon/" + page.relative_to(package.ROOT).as_posix()
                        self.assertEqual(archive.read(name), page.read_bytes(), name)
                for page in ("README.md", "CHANGELOG.md"):
                    text = archive.read("Casaubon/" + page).decode("utf-8")
                    for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
                        if "://" not in link:
                            self.assertIn("Casaubon/" + link, files, page)
                self.assertFalse(any("/__pycache__/" in name for name in files))
