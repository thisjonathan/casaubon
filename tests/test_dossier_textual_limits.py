"""Follow a divided apparatus entry back to the Nicomedia letter."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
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

    def test_printed_object_and_transcription(self):
        # Pin the page we collated by eye. The XML omits the line-final noun.
        page = "facsimiles/gelasius-1918-193.jpg"
        self.assertEqual(sha256((STUDY.parent / page).read_bytes()).hexdigest(),
                         "f01850f55ee3f0c467ed9c1bde2d00f05b3f2a3d6bbae348195151b8c1064665")
        xml = ET.parse(EDITIONS / "tlg2035.tlg003.1st1K-grc1.xml")
        line = xml.find(".//{*}div[@n='1']/{*}div[@n='3']/{*}p/{*}lb[@n='15']")
        self.assertIn("τὴν\n>διέστησεν", line.tail)
        for path in (STUDY, ROOT / "docs/studies/07-wills.md"):
            article = path.read_text(encoding="utf-8")
            self.assertIn(page + ")", article)
            self.assertIn("τὴν βούλησιν διέστησεν", " ".join(article.split()))

    def test_printed_line_numbers_and_sigla_across_the_entry_boundary(self):
        # Hand collation of the last two Greek entries on the pinned page.
        # Compare the raw line break and both sides of each bracket.
        printed = re.findall(r"```text\n(15 [^\n]+\n[^\n]+)\n```", self.study())
        self.assertEqual(len(printed), 1)
        first, boundary, second = printed[0].partition(" 17 ")
        self.assertEqual(boundary, " 17 ")
        self.assertEqual(first.split("] "), ["15 μερισθεῖ-\nσαν = divisam L",
                                             "μερισθεῖσα HSS Athan. B"])
        self.assertEqual(second.split("] "), ["ὀπαδὸς Athan. B sequax L", "παιδὸς HSS"])
        xml = ET.parse(EDITIONS / "tlg2035.tlg003.1st1K-grc1.xml")
        section = xml.find(".//{*}body/{*}div/{*}div[@n='1']/{*}div[@n='4']")
        note = section.findall("{*}note")[1].text
        # The XML retains 17 but loses 15 after the previous Latin citation.
        self.assertEqual(note.partition("las L ")[2], printed[0].removeprefix("15 "))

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
