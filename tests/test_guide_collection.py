"""Check the collection guide's catalog links and two readings of οὐκ ἦν."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


class CollectionGuideTests(unittest.TestCase):
    def read_guide(self):
        guide = ROOT / "docs/collection/README.md"
        self.assertTrue(guide.is_file())
        return guide.read_text(encoding="utf-8")

    def assert_catalog_links(self, text):
        expected = {
            "arius-before": "arius-before",
            "nicaea-before": "nicaea-before",
            "a Patre et Filio": "quicumque-spirit",
            "Augustine’s *unum principium*": "augustine-principle",
            "Greek clause": "nicaea-son",
            "Latin rendering, nicaea-latin": "nicaea-latin",
            "Nestorius": "nestorius-passion",
            "Cyril12": "cyril-cross",
            "Leo28": "leo-cross",
            "Vincent14": "vincent-union",
            "Definition under 451": "chalcedon-natures",
            "John1526": "john-spirit",
        }
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        links = re.findall(
            r"\[([^\]]+)\]\(\.\./\.\./sources/catalog\.json#L(\d+)(?:-L\d+)?\)", text
        )
        self.assertEqual({label for label, _ in links}, set(expected))
        for label, number in links:
            line = int(number)
            self.assertTrue(1 <= line <= len(lines), f"{label} links outside the catalog")
            self.assertEqual(lines[line - 1].strip(), f'"id": "{expected[label]}",',
                             f"{label} points to catalog line {line}")

    def test_exchanged_catalog_destinations(self):
        text = self.read_guide()
        self.assert_catalog_links(text)
        links = dict(re.findall(r"\[(arius-before|nicaea-before)\]\(([^)]+)\)", text))
        arius, nicaea = links["arius-before"], links["nicaea-before"]
        swapped = text.replace(f"[arius-before]({arius})", f"[arius-before]({nicaea})")
        swapped = swapped.replace(f"[nicaea-before]({nicaea})", f"[nicaea-before]({arius})")
        with self.assertRaisesRegex(AssertionError, "arius-before|nicaea-before"):
            self.assert_catalog_links(swapped)

    def test_quotation_and_condemnation(self):
        text = self.read_guide()
        self.assert_catalog_links(text)
        passages = {p.id: p for p in catalog.load()}
        claim = "priorabsence(word)"
        for key, sign, verdict in (("arius-before", claim, "SUPPORTED"),
                                   ("nicaea-before", dialogue.flip(claim), "OPPOSED")):
            with self.subTest(key=key):
                passage = passages[key]
                self.assertIn("οὐκ ἦν", passage.excerpt)
                self.assertIn(sign, passage.grants)
                command = f"source {passage.document} '{claim}'"
                example = re.search(re.escape(command) + r"\s+#\s+(\w+)", text)
                self.assertIsNotNone(example, command)
                known = dialogue.close([passage.document])
                self.assertEqual(example[1], dialogue.status(known, claim).upper())
                self.assertEqual(example[1], verdict)
