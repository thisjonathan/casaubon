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

    def test_local_stops_and_speech_frames(self):
        opening = self.opening()
        # Short unchanged excerpts from Open Greek and Latin, First1KGreek
        # (CC BY-SA 4.0). Editions, upstream and section links in docs/history.md.
        stops = [
            ("decrees-grc", "1.1", "Νικομηδέων"),
            ("decrees-lat", "1.1", "Nicomedensium"),
            ("decrees-lat", "1.17", "Haec exemplaria"),
            ("decrees-grc", "2.1", "Θεοδότῳ"),
            ("arians-1", "11", "γράφοντες εἰρήκατε"),
            ("oration-31", "8", "οὐ κτίσμα"),
        ]
        commands = re.findall(r"^python3\.12 -B -m casaubon\.patristics (\S+) (\S+)$",
                              opening, re.MULTILINE)
        self.assertEqual(commands, [(key, ref) for key, ref, _ in stops])
        editions = patristics.editions()
        for key, ref, phrase in stops:
            with self.subTest(key=key, ref=ref):
                self.assertNotIn(key, DOCS)
                sections = patristics.read_edition(key)[2]
                self.assertIn(ref, sections)
                self.assertIn(phrase, sections[ref])
                filename = editions[key]["file"]
                link = f"../sources/_texts/first1k/{filename}#L"
                ranges = re.findall(re.escape(link) + r"(\d+)-L(\d+)\)", opening)
                lines = (patristics.ROOT / filename).read_text(encoding="utf-8").splitlines()
                self.assertTrue(any(phrase in "\n".join(lines[int(a)-1:int(b)])
                                    for a, b in ranges), link)
                if key in ("arians-1", "oration-31"):
                    self.assertIn(phrase, opening)
        self.assertNotIn("2.1", patristics.read_edition("decrees-lat")[2])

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
