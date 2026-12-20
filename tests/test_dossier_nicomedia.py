"""Check the historical route, including the limits of matching two titles."""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


HISTORY = ROOT / "docs/history.md"
STUDY = HISTORY.parent / "history/nicomedia.md"


class NicomediaTests(unittest.TestCase):
    def test_route_and_attribution(self):
        history = HISTORY.read_text(encoding="utf-8")
        link = "](history/nicomedia.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.split("## 325–382")[1].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in target:
                self.assertTrue((STUDY.parent / target).is_file(), target)
        for target in ("../studies/07-wills.md#whose-will-at-nicomedia",
                       "../../sources/_texts/first1k/README.md#editions-and-reuse",
                       "../../sources/01-nicaea/case.json"):
            self.assertIn(f"]({target})", study)
        claim = "sameessence(word,father)"
        self.assertIn(claim, study)
        self.assertEqual(DOCS["325"].claims[claim], "Profession §1")
        self.assertEqual(dialogue.status(dialogue.close(), claim), "open")
        self.assertEqual(dialogue.status(dialogue.close(("325",)), claim), "supported")
        self.assertTrue({"decrees-grc", "decrees-lat"}.isdisjoint(DOCS))

    def test_addresses_and_section_boundaries(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        headers = []
        texts = {}
        for lang, kind in (("grc", "edition"), ("lat", "translation")):
            key = f"decrees-{lang}"
            name = f"tlg2035.tlg003.1st1K-{lang}1.xml"
            self.assertIn(f"](../../sources/_texts/first1k/{name}", study)
            xml = ET.parse(ROOT / "sources/_texts/first1k" / name)
            title = xml.find(".//{*}titleStmt")
            headers.append((title.findtext("{*}title"), title.findtext("{*}author")))
            body = xml.find(".//{*}body/{*}div")
            self.assertEqual(body.get("type"), kind)
            sections = {f"{ch.get('n')}.{s.get('n')}": s
                        for ch in body.findall("{*}div") for s in ch.findall("{*}div")}
            expected = [f"1.{i}" for i in range(1, 18)]
            if lang == "grc":
                expected.extend(["2.1", "2.2", "2.3"])
            self.assertEqual(list(sections), expected)
            texts[lang] = patristics.read_edition(key)[2]
            self.assertEqual(list(texts[lang]), expected)
            for ref, phrases in EXCERPTS[lang].items():
                self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", study)
                # Exact character runs, independent of reader whitespace and note handling.
                runs = [run for p in sections[ref].findall("{*}p")
                        for run in (p.text, *(child.tail for child in p)) if run]
                for phrase in phrases:
                    self.assertTrue(any(phrase in run for run in runs), (key, ref, phrase))
                    self.assertIn(phrase, texts[lang][ref])
                    self.assertIn(f"“{phrase}”", study)
            if lang == "grc":
                variant = "ἀδελφοὶ ἀγαπητοί A 1"
                notes = sections["2.3"].findall("{*}note")
                self.assertTrue(any(variant in note.text for note in notes))
                self.assertIn(f"“{variant}”", study)
                self.assertNotIn(variant, texts[lang]["2.3"])

        self.assertEqual(headers[0], headers[1])
        for field in headers[0]:
            self.assertIn(field, study)
        self.assertNotIn("2.1", texts["lat"])
        self.assertNotIn("raptos enim eos iussi", texts["lat"]["1.17"])
        ending = texts["lat"]["1.17"]
        self.assertLess(ending.index("fratres dilectissimi"), ending.index("duarum epistolarum"))


EXCERPTS = {
    "grc": {
        "1.1": ("Κατὰ Εὐσεβίου καὶ Θεογνίου", "Κωνσταντῖνος Σεβαστὸς",
                "τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων"),
        "1.17": ("ἐκέλευσα ὡς πορρωτάτω ἐξορισθῆναι", "ἀγαπητοὶ ἀδελφοί"),
        "2.1": ("Νικητὴς Κωνσταντῖνος Σεβαστὸς Θεοδότῳ", "σὲ μαθεῖν",
                "τῆς συνόδου ὁμογνώμονα συμφωνίαν"),
        "2.3": ("ἀδελφὲ ἀγαπητέ",),
    },
    "lat": {
        "1.1": ("cod. Paris. Lat. 1682", "Constantinus Augustus catholicae ecclesiae Nicomedensium"),
        "1.16": ("raptos enim eos iussi", "longissime exterminari"),
        "1.17": ("Nunc vestrum est", "fratres dilectissimi", "Haec exemplaria duarum epistolarum",
                 "papae Vigilio", "de Graeco in Latino"),
    },
}
