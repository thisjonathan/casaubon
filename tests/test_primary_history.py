"""Follow the opening historical route through the pinned reading texts."""
import re
import unittest

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


class PrimaryHistoryTests(unittest.TestCase):
    def opening(self):
        guide = ROOT / "docs/history.md"
        self.assertTrue(guide.is_file())
        _, heading, body = guide.read_text(encoding="utf-8").partition("## 325–382")
        self.assertTrue(heading)
        return body.split("\n## ", 1)[0]

    # Short unchanged excerpts from Open Greek and Latin, First1KGreek
    # (CC BY-SA 4.0). Editions, upstream and section links in docs/history.md.
    stops = [
        ("decrees-grc", "1.1", "Greek 1.1", "115", "121", "Νικομηδέων"),
        ("decrees-lat", "1.1", "Latin 1.1", "112", "118", "Nicomedensium"),
        ("decrees-lat", "1.17", "Latin 1.17", "269", "281", "Haec exemplaria"),
        ("decrees-grc", "2.1", "2.1", "368", "378", "Θεοδότῳ"),
        ("arians-1", "11", "*Against the Arians* I §11", "508", "530", "γράφοντες εἰρήκατε"),
        ("oration-31", "8", "Oration 31 §8", "730", "744", "οὐ κτίσμα"),
    ]

    def test_local_stops_and_speech_frames(self):
        opening = self.opening()
        commands = re.findall(r"^python3\.12 -B -m casaubon\.patristics (\S+) (\S+)$",
                              opening, re.MULTILINE)
        self.assertEqual(commands, [(key, ref) for key, ref, *_ in self.stops])
        self.assert_section_links(opening)
        for key, ref, _, _, _, phrase in self.stops:
            with self.subTest(key=key, ref=ref):
                self.assertNotIn(key, DOCS)
                sections = patristics.read_edition(key)[2]
                self.assertIn(ref, sections)
                self.assertIn(phrase, sections[ref])
                if key in ("arians-1", "oration-31"):
                    self.assertIn(phrase, opening)
        self.assertNotIn("2.1", patristics.read_edition("decrees-lat")[2])

    def assert_section_links(self, opening):
        editions = patristics.editions()
        for key, ref, label, start, end, phrase in self.stops:
            filename = editions[key]["file"]
            link = f"[{label}](../sources/_texts/first1k/{filename}#L"
            ranges = re.findall(re.escape(link) + r"(\d+)-L(\d+)\)", opening)
            self.assertEqual(ranges, [(start, end)], f"{key} {ref}")
            lines = (patristics.ROOT / filename).read_text(encoding="utf-8").splitlines()
            self.assertTrue(any(phrase in "\n".join(lines[int(a)-1:int(b)])
                                for a, b in ranges), link)

    def test_swapped_greek_section_anchors_are_rejected(self):
        opening = self.opening()
        self.assert_section_links(opening)
        first, second = "#L115-L121", "#L368-L378"
        exchanged = {first: second, second: first}
        swapped, count = re.subn("|".join(exchanged), lambda m: exchanged[m[0]],
                                 opening)
        self.assertEqual(count, 2)
        with self.assertRaisesRegex(AssertionError, "decrees-grc 1[.]1"):
            self.assert_section_links(swapped)

    def test_spirit_question_before_and_after_the_letter(self):
        opening = self.opening()
        question = "created(spirit)"
        self.assertIn(f"`{question}`", opening)
        self.assertIn("proceeds(spirit,father)", DOCS["381"].claims)
        self.assertNotIn("!" + question, DOCS["381"].claims)
        self.assertIn("!" + question, DOCS["382"].claims)
        verdicts = [dialogue.status(dialogue.close(keys), question).upper()
                    for keys in (("381",), ("381", "382"))]
        self.assertEqual(verdicts, ["OPEN", "OPPOSED"])
        discussion = opening.split(f"`{question}`", 1)[1].split("\n### ", 1)[0]
        self.assertEqual(re.findall(r"`(OPEN|OPPOSED|SUPPORTED|BOTH)`", discussion), verdicts)
