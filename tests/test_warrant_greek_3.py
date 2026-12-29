"""Athanasius, Against the Arians II §31, ed. Bright.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest


class CreativeSpeechTests(unittest.TestCase):
    def test_withholding_the_rejection_preserves_report_and_creation(self):
        root = Path(__file__).resolve().parents[1]
        article = root / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        from casaubon.patristics import read_edition

        text = read_edition("arians-2")[2]["31"]
        rejection = text[1171:1363]
        self.assertTrue(rejection.startswith("Εἶπε δὲ οὐχ ἵνα"))
        self.assertIn("μαθὼν τὸ βούλημα τοῦ λέγοντος", rejection)
        verdict = "ἐπὶ δὲ τοῦ Λόγου τοῦτο νοεῖν ἢ λέγειν ἀπρεπές"
        self.assertTrue(rejection.endswith(verdict + ". "))
        reduced = text[:1171] + text[1363:]
        self.assertNotIn("Εἶπε δὲ οὐχ ἵνα", reduced)
        self.assertNotIn(verdict, reduced)
        creation = "Ὅταν δὲ ἐργάζηται αὐτὸς, καὶ κτίζῃ ὁ Λόγος"
        for clause in (
            "Ἒστι γὰρ ὁ Λόγος τοῦ Θεοῦ δημιουργὸς",
            "αὐτός ἐστιν ἡ τοῦ Πατρὸς βουλή",
            "οὐκ εἶπεν ἡ θεία γραφὴ, ὅτι ἤκουσε καὶ ἀπεκρίνατο ὁ ἀκούων",
            "εὐθὺς ἐγίνετο τῷ Λόγῳ καὶ ἀπηρτίζετο",
            creation + ", οὐκ ἔστιν ἐκεῖ ἐρώτησις καὶ ἀπόκρισις",
            "τό τε ἔργον σημαίνηται τὸ διὰ τοῦ Λόγου καὶ τῆς Σοφίας",
        ):
            with self.subTest(clause=clause):
                self.assertEqual(text.count(clause), 1)
                self.assertEqual(reduced.count(clause), 1)

        section = article.read_text(encoding="utf-8").partition(
            "### Does a hearer have to answer?")[2].split("\n## ", 1)[0]
        discussion = " ".join(section.split())
        for cue in (verdict, creation):
            self.assertIn(cue, discussion)

    def test_angel_and_word_across_pages_100_and_101(self):
        root = Path(__file__).resolve().parents[1]
        article = root / "docs/history/divine-plurals.md"
        editions = root / "sources/_texts/first1k"
        for path in (article, root / "casaubon/patristics.py", editions / "editions.json",
                     editions / "tlg2035.tlg131.1st1K-grc1.xml"):
            self.assertTrue(path.is_file(), path)
        from casaubon import patristics

        for name in ("read_edition", "arians_2_page"):
            self.assertTrue(callable(getattr(patristics, name, None)), name)
        chapters = patristics.read_edition("arians-2")[2]
        self.assertIn("31", chapters)
        text = chapters["31"]
        spans = [(page, start, end) for page in (100, 101)
                 for ref, start, end in patristics.arians_2_page(page) if ref == "31"]
        self.assertEqual(spans, [(100, 0, 2078), (101, 2079, 2821)])
        left, right = [text[start:end] for _, start, end in spans]
        self.assertEqual(left + " " + right, text)

        proclamation = "Καὶ ὁ ἄγγελος τῷ μὲν Ζαχαρίᾳ ἔλεγε, ‘Τάδε λέγει Κύριος·’"
        opening = "τὸν δὲ Κύριον ἠρώτα, ‘Κύριε παντόκρατορ, ἕως τίνος οὐ μὴ ἐλεήσῃς τὴν"
        closing = "Ἱερουσαλήμ;’"
        question = opening + " " + closing
        waiting = "καὶ ἐκδέχεται ἀκοῦσαι λόγους καλοὺς καὶ παρακλητικούς.’"
        self.assertTrue(left.endswith(opening))
        self.assertTrue(right.startswith(closing))
        cursor = 0
        for clause in (
            "ποιήσωμεν ἄνθρωπον",
            "Εἶπε δὲ οὐχ ἵνα ὡς ἐπὶ τῶν ἀνθρώπων ὑπουργός τις ἀκούσῃ, "
            "καὶ μαθὼν τὸ βούλημα τοῦ λέγοντος ἀπελθὼν ἐργάσηται",
            "ἐπὶ δὲ τοῦ Λόγου τοῦτο νοεῖν ἢ λέγειν ἀπρεπές",
            "αὐτός ἐστιν ἡ τοῦ Πατρὸς βουλή",
            "Διὰ τοῦτο γοῦν οὐκ εἶπεν ἡ θεία γραφὴ, ὅτι ἤκουσε καὶ ἀπεκρίνατο ὁ ἀκούων",
            "τότε ὁ ἀκούων ἀποκρίνεται",
            proclamation, question, waiting,
            "Ὅταν δὲ ἐργάζηται αὐτὸς, καὶ κτίζῃ ὁ Λόγος, "
            "οὐκ ἔστιν ἐκεῖ ἐρώτησις καὶ ἀπόκρισις",
            "γνώρισμα διʼ ἡμᾶς",
        ):
            start = text.find(clause, cursor)
            self.assertGreaterEqual(start, cursor, clause)
            cursor = start + len(clause)

        for end, last, expected in (
            (2010, proclamation, (False, False)),
            (2092, question, (True, False)),
            (2148, waiting, (True, True)),
        ):
            with self.subTest(end=end):
                excerpt = text[1953:end].rstrip()
                self.assertTrue(excerpt.startswith(proclamation))
                self.assertTrue(excerpt.endswith(last))
                self.assertEqual((question in excerpt, waiting in excerpt), expected)

        section = article.read_text(encoding="utf-8").partition(
            "### Does a hearer have to answer?")[2].split("\n## ", 1)[0]
        self.assertTrue(section, "Missing comparison with Against the Arians II §31")
        discussion = " ".join(section.split())
        for cue in ("arians-2 31", "ἡ τοῦ Πατρὸς βουλή", "Zechariah", "Jerusalem",
                    "ἐκδέχεται", "οὐκ εἶπεν ἡ θεία γραφὴ", "οὐκ ἔστιν ἐκεῖ",
                    "audience", "addressee"):
            self.assertIn(cue, discussion)
