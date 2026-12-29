"""Samlai and Athanasius, Against the Arians II §§58–59, ed. Bright.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from itertools import product
from pathlib import Path
import unittest


class SamlaiComparisonTests(unittest.TestCase):
    def test_one_topic_per_audience_loses_a_reference(self):
        from casaubon import plurals

        replies = plurals.creation_replies()["Genesis Rabbah 8.9"]
        self.assertIn("cites_1_27", replies["visitors"])
        self.assertEqual(replies["students"],
                         {"first_pair_distinguished", "later_man_woman_presence"})
        # Concede that the visitors' citation refers to the first formation.
        # The students hear both sides of the contrast in a single answer.
        def indices(references):
            return {(visitor, student)
                    for visitor, student in product(("first", "later"), repeat=2)
                    if references <= {("visitors", visitor), ("students", student)}}

        occasions = {"cites_1_27": "first", "first_pair_distinguished": "first",
                     "later_man_woman_presence": "later"}
        references = {(audience, occasions[cue]) for audience, cues in replies.items()
                      for cue in cues if cue in occasions}
        first, later = ("students", "first"), ("students", "later")
        self.assertFalse(indices(references))
        self.assertFalse(indices(references - {("visitors", "first")}))
        self.assertEqual(indices(references - {first}), {("first", "later")})
        self.assertEqual(indices(references - {later}), {("first", "first")})

    def test_invitation_followed_by_reception_of_grace(self):
        root = Path(__file__).resolve().parents[1]
        article = root / "docs/history/divine-plurals.md"
        editions = root / "sources/_texts/first1k"
        xml = editions / "tlg2035.tlg131.1st1K-grc1.xml"
        for path in (article, root / "casaubon/patristics.py", editions / "editions.json", xml):
            self.assertTrue(path.is_file(), path)
        from casaubon import patristics

        for name in ("read_edition", "arians_2_page"):
            self.assertTrue(callable(getattr(patristics, name, None)), name)
        chapters = patristics.read_edition("arians-2")[2]
        invitation = "Ποιήσωμεν ἄνθρωπον"
        grace = "· ὕστερον δὲ, δεξάμενοι τὴν τοῦ Πνεύματος χάριν, λεγόμεθα"
        page = patristics.arians_2_page(130)
        for ref in ("58", "59"):
            with self.subTest(chapter=ref):
                passage = chapters[ref]
                self.assertEqual(passage.count(invitation), 1)
                start = passage.index(invitation)
                end = start + len(invitation)
                on_page = any(chapter == ref and lo <= start < end <= hi
                              for chapter, lo, hi in page)
                self.assertEqual(on_page, ref == "59")
                self.assertEqual(passage.startswith(grace, end), ref == "59")
        self.assertIn(f"{invitation},” αὐτὸς δὲ μετὰ ταῦτα ἔφησε", chapters["58"])

        section = article.read_text(encoding="utf-8").partition(
            "### What did the visitors hear?")[2].split("\n#", 1)[0]
        link = f"../../sources/_texts/first1k/{xml.name}"
        self.assertIn(f"[II §59, p. 130]({link}#L2607-L2617)", section)
        self.assertIn(f"[II §58, p. 128]({link}#L2536-L2556)", section)
