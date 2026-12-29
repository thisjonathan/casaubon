"""Nicomedia, First1KGreek, CC BY-SA 4.0. See docs/history/textual-limits.md
for edition links and the distinction between transcription and substitution.
"""

import unittest
from xml.etree import ElementTree as ET

from casaubon import collation, dialogue, patristics
from casaubon.corpus import RULES
from casaubon.registry import DOCS


class WarrantCollationTests(unittest.TestCase):
    def test_two_entries_in_one_footnote(self):
        compare = getattr(collation, "collate_apparatus_entry", None)
        self.assertTrue(callable(compare), "missing apparatus entry comparison")
        path = patristics.ROOT / "tlg2035.tlg003.1st1K-grc1.xml"
        section = ET.parse(path).find(".//{*}body/{*}div/{*}div[@n='1']/{*}div[@n='4']")
        raw = section.findall("{*}note")[1].text
        self.assertIn("μερισθεῖ-\nσαν = divisam L] μερισθεῖσα", raw)
        note = " ".join(raw.split())
        for printed, rival, reading, lemma, variant in (
            ("μερισθεῖσαν", "μερισθεῖσα", (160, 171), (244, 257), (271, 281)),
            ("ὀπαδὸς", "παιδὸς", (279, 285), (298, 304), (324, 330)),
        ):
            with self.subTest(printed=printed):
                args = ("decrees-grc", "1.3", printed, "1.4", 2, rival)
                result = compare(*args)
                fragment = note[slice(*lemma)]
                self.assertEqual(result.pop("lemma"), dict(span=lemma, form=fragment))
                self.assertEqual(fragment.replace("- ", ""), printed)
                self.assertEqual(result, collation.collate_footnote(*args))
                self.assertEqual(result["reading"]["span"], reading)
                self.assertEqual(result["footnote"]["span"], variant)
                self.assertEqual(note[slice(*variant)], rival)

    def test_unique_words_need_not_share_an_entry(self):
        compare = getattr(collation, "collate_apparatus_entry", None)
        self.assertTrue(callable(compare), "missing apparatus entry comparison")
        for key, ref, printed, rival in (
            ("decrees-grc", "1.3", "μερισθεῖσαν", "παιδὸς"),
            ("decrees-grc", "1.3", "ὀπαδὸς", "μερισθεῖσα"),
            ("decrees-grc", "1.3", "μερισθεῖσαν", "ὀπαδὸς"),
            ("decrees-grc", "1.3", "μερισθεῖσαν", "divisam"),
            ("decrees-lat", "1.4", "numen", "nomen"),
        ):
            with self.subTest(printed=printed, rival=rival):
                args = (key, ref, printed, "1.4", 2, rival)
                pair = collation.collate_footnote(*args)
                self.assertEqual(pair["footnote"]["form"], rival)
                self.assertNotIn("lemma", pair)
                with self.assertRaises(ValueError):
                    compare(*args)

    def test_printed_and_trial_columns(self):
        compare = getattr(collation, "collate_footnote", None)
        self.assertTrue(callable(compare), "missing comparison with a located footnote")
        for lang, ref, printed, rival, span, note_span in (
            ("grc", "1.3", "μερισθεῖσαν", "μερισθεῖσα", (160, 171), (271, 281)),
            ("lat", "1.4", "numen", "nomen", (17, 22), (3, 8)),
        ):
            with self.subTest(lang=lang):
                key = "decrees-" + lang
                result = compare(key, ref, printed, "1.4", 2, rival)
                self.assertEqual(result["edition"], key)
                self.assertEqual(result["urn"], f"urn:cts:greekLit:tlg2035.tlg003.1st1K-{lang}1")
                self.assertEqual(result["language"], lang)
                self.assertEqual(result["reading"], dict(reference=ref, span=span, form=printed))
                self.assertEqual(result["footnote"], dict(reference="1.4", note=2,
                                                         span=note_span, form=rival))
                # Independent control from the XML, without the reader or aligner.
                path = patristics.ROOT / f"tlg2035.tlg003.1st1K-{lang}1.xml"
                chapter = ET.parse(path).find(".//{*}body/{*}div/{*}div[@n='1']")
                section = chapter.find("{*}div[@n='4']")
                note = " ".join(list(section.iterfind(".//{*}note"))[1].text.split())
                self.assertEqual(note[slice(*note_span)], rival)
                paragraph = chapter.find(f"{{*}}div[@n='{ref[-1]}']/{{*}}p")
                text = " ".join(((paragraph.text or "") +
                                 "".join(c.tail or "" for c in paragraph)).split())
                self.assertEqual(text[slice(*span)], printed)
                rows = result["rows"]
                columns = ["".join(row[i] or "" for row in rows) for i in (0, 1)]
                self.assertEqual(columns, [text, text.replace(printed, rival, 1)])
                self.assertEqual([r for r in rows if None in r and (r[0] or r[1]).isalpha()],
                                 [[printed, None], [None, rival]])
                self.assertFalse(result["multiple_optima"])
                self.assertNotIn(key, DOCS)

    def test_a_prefix_a_repetition_and_the_wrong_note_are_insufficient(self):
        compare = getattr(collation, "collate_footnote", None)
        self.assertTrue(callable(compare))
        for form, note, rival in (("μερισθεῖσα", 2, "ὀπαδὸς"),
                                  ("τοῦ", 2, "μερισθεῖσα"),
                                  ("μερισθεῖσαν", 1, "μερισθεῖσα"),
                                  ("μερισθεῖσαν", 2, "μερισθεῖσ")):
            with self.subTest(form=form, note=note, rival=rival), self.assertRaises(ValueError):
                compare("decrees-grc", "1.3", form, "1.4", note, rival)

    def test_which_denial_completes_the_proof(self):
        base = {"union", "!changed", "!fusion"}
        self.assertEqual(set(DOCS["Vincent14"].claims), base)
        self.assertEqual([name for name, rule in RULES.items()
                          if "!separated" in rule.premises], [])
        for sign, extra in (("!separated", set()), ("!divided", {"united"})):
            trial = dialogue.close(["Vincent14"], {sign: "editor"})
            self.assertEqual(set(trial), base | {sign} | extra)
        self.assertEqual(set(dialogue.close(["Vincent14"])), base)
        self.assertEqual(dialogue.status(dialogue.close(["451"]), "united"), "supported")

        original = ["A uses Vincent14", "A ? united", "push", "A - separated",
                    "A ? united", "pop", "A - divided", "A ? united"]
        reduced = original[:2] + original[-2:]
        for lines, middle in ((original, [(("!separated",), "open")]), (reduced, [])):
            rows = dialogue.trace_judgments(lines)
            self.assertEqual([(r.sample[1], r.sample[3]) for r in rows if r.sample[2] == "united"],
                             [((), "open"), *middle, (("!divided",), "supported")])
            for row in rows:
                self.assertEqual(row.sample[0], ("Vincent14",))
                self.assertEqual(row.answer.verdict, row.sample[3])
