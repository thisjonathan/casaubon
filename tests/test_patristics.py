"""The local XML, edition references and reading view travel together."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from casaubon import patristics
from scripts import package


class PatristicEditionsTests(unittest.TestCase):
    def test_archive_and_references(self):
        editions = patristics.editions()
        self.assertEqual(len(editions), 13)
        total = 0
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "sources.zip"
            package.build(target)
            with ZipFile(target) as archive:
                for name in ["README.md", "editions.json", *(e["file"] for e in editions.values())]:
                    data = archive.read("Casaubon/sources/_texts/first1k/" + name)
                    self.assertEqual(data, (patristics.ROOT / name).read_bytes())
                for key, entry in editions.items():
                    title, urn, sections = patristics.read_edition(key)
                    self.assertTrue(title)
                    self.assertEqual(urn, "urn:cts:greekLit:" + Path(entry["file"]).stem)
                    xml = ET.parse(patristics.ROOT / entry["file"])
                    self.assertEqual(xml.find(".//{*}licence").get("target"),
                                     "https://creativecommons.org/licenses/by-sa/4.0/")
                    paragraphs = xml.findall(".//{*}body//{*}p")
                    self.assertEqual(sum(len(s.splitlines()) for s in sections.values()),
                                     len(paragraphs), key)
                    total += len(sections)
        self.assertEqual(total, 981)

    def test_unequal_coverage_and_note_boundaries(self):
        grc = patristics.read_edition("decrees-grc")[2]
        lat = patristics.read_edition("decrees-lat")[2]
        self.assertEqual(list(lat), [f"1.{n}" for n in range(1, 18)])
        self.assertEqual(list(grc), [*lat, "2.1", "2.2", "2.3"])
        self.assertIn("Νικομηδέων", grc["1.1"])
        self.assertIn("Nicomedensium", lat["1.1"])
        self.assertNotIn("Schwartz", grc["1.1"])
        self.assertIn("βούλησιν", grc["1.1"])
        self.assertIn("Θεοδότῳ", grc["2.1"])
        node = ET.fromstring('<p xmlns="http://www.tei-c.org/ns/1.0">a<note>n</note>b'
                             '<quote>c<del>x</del>d</quote>e</p>')
        self.assertEqual("".join(patristics._words(node)), "abcde")

    def test_search_and_bad_digest(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            patristics.main(["oration-31", "--search", "ΕΚΠΟΡΕΥΕΤΑΙ"])
        self.assertIn("[8]", out.getvalue())
        self.assertIn("οὐ κτίσμα", out.getvalue())
        self.assertNotIn("John xv", out.getvalue())
        with patch.object(Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.read_edition("oration-31")
        with self.assertRaisesRegex(ValueError, "Unknown edition"):
            patristics.read_edition("../john-wh.txt")
