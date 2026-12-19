"""The type system and the comparisons printed in the two introductory guides."""
import re
import shlex
import unittest

from casaubon import dialogue, language, readings
from casaubon.registry import ROOT


class LanguageTests(unittest.TestCase):
    def test_ambiguity_and_sort_errors_precede_evidence(self):
        phrase = language.parse_phrase("  ONE   Will  ")
        self.assertEqual((phrase.key, phrase.text), ("will", "one will"))
        natural = phrase.readings["natural"]
        personal = phrase.readings["personal"]
        self.assertEqual(natural, language.parse_claim("count(naturalwills,one)"))
        self.assertEqual(personal, language.parse_claim("count(personalwills,one)"))
        self.assertEqual([t.sort for t in natural.atom.args], ["Axis", "Number"])
        with self.assertRaises(TypeError):
            phrase.readings["natural"] = personal
        with self.assertRaises(language.SortError) as error:
            language.parse_claim("suffered(icon,human)")
        self.assertEqual((error.exception.expected, error.exception.actual), ("Person", "Image"))
        with self.assertRaisesRegex(ValueError, "Unknown phrase"):
            language.parse_phrase("count(natures,one)")
        self.assertIsNone(language.lookup_phrase("count(natures,one)"))
        with self.assertRaisesRegex(TypeError, "phrase as text"):
            language.parse_phrase(None)
        self.assertIs(language.reading_delta, readings.reading_delta)

    def test_guide_covers_the_phrase_vocabulary(self):
        guide = (ROOT / "docs/language.md").read_text(encoding="utf-8")
        table = guide.split("## ", 1)[0]
        phrases = {text.lower() for text in re.findall(r"`([^`]+)`", table)}
        self.assertEqual(phrases, set(dialogue.PHRASES))

    def test_all_readings_preserve_sign_and_interpreter_order(self):
        for text, (key, _) in dialogue.PHRASES.items():
            for sign in ("", "! "):
                with self.subTest(text=text, sign=sign):
                    phrase = language.parse_phrase(sign + text)
                    self.assertEqual(phrase.key, key)
                    self.assertEqual(list(phrase.readings), list(dialogue.READINGS[key]))
                    for sense, claim in phrase.readings.items():
                        self.assertIsInstance(claim, language.SignedClaim)
                        self.assertEqual(claim.denied, bool(sign))
                        self.assertEqual(str(claim), dialogue.elaborate(sign + text, {key: sense}))

    def test_introductory_tables_match_the_named_witnesses(self):
        # Read the commands as data. Each table reports the two fragments separately.
        seen = set()
        for page in ("language.md", "history.md"):
            text = (ROOT / "docs" / page).read_text(encoding="utf-8")
            for table, command in re.findall(
                    r"(^\| [^\n]*\| Claim \|[^\n]*\n(?:\|[^\n]*\n)+)"
                    r"[^|]*?^```sh\n(python3 -m casaubon\.readings [^\n]+)\n```", text, re.MULTILINE):
                _, _, _, phrase, left, right = shlex.split(command)
                seen.add(phrase)
                header, _, *body = table.splitlines()
                self.assertEqual(re.findall(r"`([^`]+)`", header), [left, right])
                actual = [line.strip("|").strip().split(" | ")[1:] for line in body]
                rows = readings.reading_table(phrase, [left, right])["rows"]
                self.assertEqual(actual, [
                    [f"`{row['claim']}`", *(c["verdict"].upper() for c in row["cells"])]
                    for row in rows
                ])
        self.assertEqual(seen, {"one nature", "God suffered", "three hypostases", "one will"})
