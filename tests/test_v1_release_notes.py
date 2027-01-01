"""Follow the unreleased verification route inside the offline distribution."""
import posixpath
import re
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts import package


def links(page, text):
    return {posixpath.normpath(posixpath.join(posixpath.dirname(page), href))
            for href in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text)
            if "://" not in href}


class ReleaseNotes(unittest.TestCase):
    def test_unreleased_route_in_archive(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "Casaubon.zip"
            package.build(target)
            with ZipFile(target) as archive:
                def read(path):
                    return archive.read("Casaubon/" + path).decode("utf-8")

                log = "CHANGELOG.md"
                guide = "docs/verification.md"
                current = read(log).partition("## Unreleased\n")[2].split("\n## ", 1)[0]
                self.assertIn(guide, links(log, current))
                page = read(guide)
                destinations = links(guide, page)
                for path in (
                    "Makefile", "scripts/verify_dist.py", "CITATION.cff",
                    "tests/test_agreement_topology.py", "tests/test_rule_trace.py",
                    "tests/test_v1_invariance.py", "docs/research/agreement-topology.md",
                    "docs/research/editorial-invariance.md", "docs/research/triangle-evidence.md",
                    "docs/history/textual-limits.md", "docs/history/facsimiles/gelasius-1918-193.jpg",
                    "sources/_editions/passages.json", "sources/_editions/links.json",
                    "sources/_editions/alternative.json",
                ):
                    with self.subTest(path=path):
                        self.assertIn(path, destinations)
                        self.assertEqual(archive.read("Casaubon/" + path),
                                         (package.ROOT / path).read_bytes())
                self.assertRegex(page, r"\bmake verify-dist\b")
                self.assertRegex(read("Makefile"), r"(?m)^verify-dist:\n\t.*scripts/verify_dist\.py\b")
