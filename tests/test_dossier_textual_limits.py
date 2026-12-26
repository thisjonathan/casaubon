"""Follow a divided apparatus entry back to the Nicomedia letter."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/textual-limits.md"
EDITIONS = ROOT / "sources/_texts/first1k"


class TextualLimitsTests(unittest.TestCase):
    def study(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        return STUDY.read_text(encoding="utf-8")

    def test_offline_route(self):
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/textual-limits.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 325–382")[2].partition("\n## ")[0])
        study = self.study()
        for target in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in target:
                self.assertTrue((STUDY.parent / target).is_file(), target)
        for target in ("nicomedia.md", "../studies/07-wills.md#whose-command-does-creation-receive",
                       "../studies/05-chalcedon.md", "../../sources/_texts/first1k/README.md#editions-and-reuse"):
            self.assertIn(f"]({target})", study)
        self.assertIn("CC BY-SA 4.0", study)
        manifest = json.loads((EDITIONS / "editions.json").read_text(encoding="utf-8"))
        for key in ("decrees-grc", "decrees-lat"):
            name = manifest["editions"][key]["file"]
            self.assertIn(f"](../../sources/_texts/first1k/{name}#L", study)
            self.assertIn("https://github.com/OpenGreekAndLatin/First1KGreek/blob/"
                          f"{manifest['commit']}/data/tlg2035/tlg003/{name}", study)
            self.assertNotIn(key, DOCS)

    def test_note_and_paragraph_are_different_evidence(self):
        study = self.study()
        # First1KGreek, CC BY-SA 4.0. Edition links and changes in the study.
        def section(lang, number):
            xml = ET.parse(EDITIONS / f"tlg2035.tlg003.1st1K-{lang}1.xml")
            return xml.find(f".//{{*}}body/{{*}}div/{{*}}div[@n='1']/{{*}}div[@n='{number}']")

        greek = section("grc", 3).find("{*}p/{*}lb[@n='15']").tail
        latin = section("lat", 3).find("{*}p/{*}lb[@n='3']").tail
        for phrase, source in (("Κωνσταντῖνος Σεβαστὸς", section("grc", 1).findall("{*}p")[1].text),
                               ("πραγμάτων συμπλήρωσις", section("grc", 3).find("{*}p").text),
                               ("οὐχὶ δὲ μερισθεῖσαν", greek),
                               ("non autem divisam ex patris substantia voluntatem separavit", latin)):
            self.assertIn(phrase, source)
            self.assertIn(phrase, study)
        note = section("grc", 4).findall("{*}note")[1]
        self.assertEqual(note.get("type"), "footnote")
        raw = "μερισθεῖ-\nσαν = divisam L] μερισθεῖσα HSS Athan. B"
        self.assertIn(raw, note.text)
        self.assertIn(raw, study)
        joined = raw.replace("-\n", "")
        self.assertIn(joined, study)
        self.assertNotIn("μερισθεῖσαν", note.text)
        self.assertEqual(joined.split()[0], greek.split()[3])
        # A substring also finds the accusative when looking for the nominative.
        self.assertIn("μερισθεῖσα", greek)
        self.assertNotIn("μερισθεῖσα", greek.split())
        self.assertIn("μερισθεῖσα", joined.split())

    def test_reader_locations_and_hypothetical_denial(self):
        study = self.study()
        for lang, term, expected in (
            ("grc", "μερισθεισαν", ["[1.3] Reading text"]),
            ("grc", "μερισθεισα", ["[1.3] Reading text", "[1.4] Footnote 2"]),
            ("grc", "divisam", ["[1.4] Footnote 2"]),
            ("lat", "divisam", ["[1.3] Reading text"]),
        ):
            args = [f"decrees-{lang}", "--search", term, "--diagnose"]
            self.assertIn("python3.12 -B -m casaubon.patristics " + " ".join(args), study)
            with redirect_stdout(StringIO()) as output, redirect_stderr(StringIO()):
                patristics.main(args)
            self.assertEqual(output.getvalue().splitlines()[2:], expected)
        self.assertIn("!divided", study)
        self.assertIn("Vincent14", study)
        baseline = dialogue.close(("Vincent14",))
        self.assertEqual(dialogue.status(baseline, "united"), "open")
        trial = dialogue.close(("Vincent14",), {"!divided": "hypothesis"})
        self.assertEqual(dialogue.status(trial, "united"), "supported")
        self.assertEqual(trial["!divided"].origin, "hypothesis")
