"""Page 193, First1KGreek (CC BY-SA 4.0). See Study 7 for the scan and credits."""
import unittest
from unicodedata import normalize
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.registry import ROOT


def chapter(key):
    filename = patristics.editions()[key]["file"]
    xml = ET.parse(patristics.ROOT / filename)
    return xml.find(".//{*}body/{*}div/{*}div[@subtype='chapter'][@n='1']")


class EditionLineEnds(unittest.TestCase):
    def test_printed_words_between_adjacent_xml_lines(self):
        greek = chapter("decrees-grc")
        study = (ROOT / "docs/studies/07-wills.md").read_text(encoding="utf-8")
        quotations = normalize("NFC", " ".join(study.split()))
        # The middle words are readings by eye, not restorations in the XML.
        for section, marker, left, word, right in (
            (1, "pb[@n='193']", "υἱὸν δέ, τοῦτ᾿", "ἔστι", "τὴν τοῦ πατρὸς βούλησιν"),
            (2, "lb[@n='10']", "τῷ", "οἰκητηρίῳ", "αὐτῆς ἐμπέπηγε"),
            (3, "lb[@n='15']", "τὴν", "βούλησιν", "διέστησεν"),
        ):
            with self.subTest(section=section):
                tag = greek.find(f"{{*}}div[@n='{section}']/{{*}}p/{{*}}{marker}")
                self.assertIsNotNone(tag)
                lines = normalize("NFC", tag.tail).lstrip().splitlines()
                self.assertTrue(lines[0].endswith(" " + left))
                self.assertTrue(lines[1].startswith(">" + right))
                self.assertIn(f"{left} {word} {right}", quotations)

    def test_command_is_split_in_greek_and_joined_in_latin_xml(self):
        greek = chapter("decrees-grc").find("{*}div[@n='3']/{*}p")
        self.assertTrue(greek.text.endswith("τῆς βουλήσεως πρόσ-\n"))
        self.assertTrue(greek.find("{*}lb[@n='15']").tail.startswith(" >ταγμα,"))
        latin = chapter("decrees-lat")
        first = latin.find("{*}div[@n='1']/{*}p/{*}pb[@n='193']")
        self.assertIn("filium autem, hoc est voluntatem patris", first.tail)
        second = latin.find("{*}div[@n='2']/{*}p/{*}lb[@n='5']")
        self.assertIn("Voluntas enim et in habitaculo suo\nsimul fixa est", second.tail)
        third = latin.find("{*}div[@n='3']/{*}p/{*}lb[@n='3']")
        self.assertIn("voluntatis praeceptum,\nnon autem divisam ex patris substantia "
                      "voluntatem separavit", third.tail)
