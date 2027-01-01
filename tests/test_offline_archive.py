"""The published archive must contain the articles linked from its entry points."""

import posixpath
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
                for path in ("casaubon/figures.html", "docs/visualize.md",
                             "docs/history/facsimiles/gelasius-1918-193.jpg", "CITATION.cff",
                             "sources/_editions/passages.json", "sources/_editions/README.md"):
                    self.assertEqual(archive.read("Casaubon/" + path), (package.ROOT / path).read_bytes())
                for group in ("studies", "laws", "research", "history"):
                    pages = list((package.ROOT / "docs" / group).glob("*.md"))
                    self.assertTrue(pages)
                    for page in pages:
                        name = "Casaubon/" + page.relative_to(package.ROOT).as_posix()
                        self.assertEqual(archive.read(name), page.read_bytes(), name)
                for module in (package.ROOT / "casaubon").rglob("*.py"):
                    name = "Casaubon/" + module.relative_to(package.ROOT).as_posix()
                    self.assertEqual(archive.read(name), module.read_bytes(), name)
                for page in ("README.md", "CHANGELOG.md", "docs/README.md", "docs/history.md",
                             "docs/language.md", "docs/studies/README.md", "casaubon/README.md",
                             "docs/research/README.md", "docs/research/witnesses.md"):
                    text = archive.read("Casaubon/" + page).decode("utf-8")
                    for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
                        if "://" not in link:
                            path = posixpath.normpath(posixpath.join(posixpath.dirname(page), link))
                            self.assertIn("Casaubon/" + path, files, page)
                self.assertFalse(any("/__pycache__/" in name for name in files))
