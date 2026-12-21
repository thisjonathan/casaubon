"""Follow the TEI guide from a numbered chapter to a catalog quotation."""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, dialogue, patristics, tei
from casaubon.registry import DOCS, ROOT


class TeiGuideTests(unittest.TestCase):
    def test_prior_absence_in_chapter_and_export(self):
        path = ROOT / "docs/tei/README.md"
        self.assertTrue(path.is_file())
        guide = path.read_text(encoding="utf-8")
        example = re.search(r"^python[\d.]+ -B -m casaubon\.patristics (\S+) (\d+)$",
                            guide, re.MULTILINE)
        self.assertIsNotNone(example, "missing numbered edition example")
        key, chapter = example.groups()
        self.assertEqual((key, chapter), ("arians-1", "12"))
        filename = patristics.editions()[key]["file"]
        target = re.escape("../../sources/_texts/first1k/" + filename)
        link = re.search(r"\(" + target + r"#L(\d+)-L(\d+)\)", guide)
        self.assertIsNotNone(link)
        start, end = map(int, link.groups())
        lines = (patristics.ROOT / filename).read_text(encoding="utf-8").splitlines()
        self.assertTrue(1 <= start <= end <= len(lines))
        cited = "\n".join(lines[start - 1:end])

        row = next(p for p in catalog.load() if p.id == "nicaea-before")
        catalog_lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        ranges = re.findall(r"\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
        self.assertTrue(any(row.excerpt in "\n".join(catalog_lines[int(a)-1:int(b)])
                            for a, b in ranges), "missing link to the Nicene excerpt")
        self.assertIn(row.excerpt, cited)
        self.assertIn('<note type="marginal">Heb. i. 3.</note>', cited)
        reading = patristics.read_edition(key)[2][chapter]
        self.assertIn(row.excerpt, reading)
        self.assertNotIn("Heb. i. 3.", reading)

        ns = {"": "http://www.tei-c.org/ns/1.0"}
        root = ET.fromstring(tei.render((row,)))
        paragraph = root.find("text/body/div[@corresp='#doc.325']/p", ns)
        self.assertIsNotNone(paragraph)
        self.assertEqual(paragraph.findtext("cit/quote", namespaces=ns), row.excerpt)
        grant = paragraph.find("note[@type='grant']", ns)
        self.assertIsNotNone(grant)
        self.assertEqual(grant.findtext("code", namespaces=ns), "!priorabsence(word)")
        self.assertEqual(grant.findtext("seg[@type='locator']", namespaces=ns),
                         DOCS["325"].claims["!priorabsence(word)"])
        question = "priorabsence(word)"
        for key, expected in (("325", "OPPOSED"), ("Arius", "SUPPORTED")):
            with self.subTest(document=key):
                self.assertIn(f"casaubon source {key} '{question}'", guide)
                self.assertEqual(dialogue.status(dialogue.close([key]), question).upper(),
                                 expected)
