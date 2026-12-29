"""Athanasius, Against the Arians II §§31, 58–60 and III §29, ed. Bright.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest


class CreationAddressTests(unittest.TestCase):
    def test_modifier_apostrophe_candidates(self):
        from inspect import signature
        from unittest.mock import patch
        from casaubon import patristics

        scan = getattr(patristics, "punctuation_spans", None)
        self.assertTrue(callable(scan))
        self.assertIn("modifier_apostrophe", signature(scan).parameters)
        for key, ref, start, end, form in (
            ("arians-2", "31", 1057, 1075, "ποιήσωμεν ἄνθρωπον"),
            ("arians-3", "29", 1302, 1320, "Ποιήσωμεν ἄνθρωπον"),
        ):
            with self.subTest(key=key, reference=ref):
                spans = scan(key, ref, modifier_apostrophe=True)
                self.assertEqual([(a, b) for a, b in spans if a <= start and end <= b],
                                 [(start, end + 1)])
                text = patristics.read_edition(key)[2][ref]
                self.assertEqual(text[start:end], form)
                self.assertEqual(text[end], "·")

        # The same mark in ἀλλʼ ἵνα cuts the later saying short.
        third = patristics.read_edition("arians-3")[2]["29"]
        self.assertEqual(third[1411:1419], "ἀλλʼ ἵνα")
        self.assertIn((1385, 1444), scan("arians-3", "29"))
        self.assertIn((1385, 1414), scan("arians-3", "29", modifier_apostrophe=True))
        with patch.object(patristics, "_section_text", return_value="ʼ‘a‘bʼ‘ʼ‘c"):
            self.assertEqual(scan("arians-2", "31", modifier_apostrophe=True), [(4, 5)])
        self.assertEqual(scan("marcellus", "2.2.38", guillemets=True,
                              modifier_apostrophe=True), [(836, 854)])

    def test_invitation_before_punctuation_filtering(self):
        from casaubon.patristics import lookup_phrase, punctuation_spans, read_edition

        phrase = "ποιήσωμεν ἄνθρωπον"
        for key, ref, start, end, form, closer, spans in (
            ("arians-2", "31", 1057, 1075, phrase, "\u02bc", []),
            ("arians-3", "29", 1302, 1320, "Ποιήσωμεν ἄνθρωπον", "\u2019",
             [(1302, 1321)]),
        ):
            with self.subTest(key=key, reference=ref):
                result = lookup_phrase(key, phrase)
                self.assertFalse(result["truncated"])
                self.assertEqual(
                    [(h["start"], h["end"], h["form"]) for h in result["hits"]
                     if h["reference"] == ref],
                    [(start, end, form)],
                )
                text = read_edition(key)[2][ref]
                self.assertEqual(text[start - 1:end + 2], "‘" + form + "·" + closer)
                self.assertEqual(
                    [(a, b) for a, b in punctuation_spans(key, ref)
                     if a <= start and end <= b],
                    spans,
                )

    def test_address_and_purpose_in_the_comparison(self):
        from casaubon.patristics import read_edition

        address = "εἶπε τούτῳ ὁ Πατήρ"
        light = "Γενηθήτω φῶς"
        denial = "οὐχ ἵνα"
        audience = "διʼ ἡμᾶς"
        third = read_edition("arians-3")[2]["29"]
        self.assertIn(
            f"{address}· ‘{light},’ καὶ, ‘Γενηθήτω στερέωμα,ʼ καὶ, ‘Ποιήσωμεν ἄνθρωπον·’",
            third,
        )
        second = read_edition("arians-2")[2]["31"]
        self.assertIn(
            f"Εἶπε δὲ {denial} ὡς ἐπὶ τῶν ἀνθρώπων ὑπουργός τις ἀκούσῃ, "
            "καὶ μαθὼν τὸ βούλημα τοῦ λέγοντος ἀπελθὼν ἐργάσηται",
            second[1075:],
        )
        self.assertIn(f"τοῦ μὲν βουλήματος ᾖ γνώρισμα {audience} τὸ ‘εἶπε,ʼ", second)

        article = Path(__file__).resolve().parents[1] / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Does a hearer have to answer?")[2].split("\n## ", 1)[0]
        discussion = " ".join(section.split())
        for cue in ("arians-3 29", address, light, "arians-2 31", denial, audience):
            self.assertIn(cue, discussion)

    def test_invitation_in_objection_and_reply(self):
        from casaubon.patristics import lookup_phrase, punctuation_spans, read_edition

        chapters = read_edition("arians-2")[2]
        result = lookup_phrase("arians-2", "ποιήσωμεν ἄνθρωπον")
        self.assertFalse(result["truncated"])
        form = "Ποιήσωμεν ἄνθρωπον"
        hits = [(h["reference"], h["start"], h["end"], h["form"])
                for h in result["hits"] if h["reference"] in ("58", "59")]
        self.assertEqual(hits, [("58", 1269, 1287, form), ("59", 2316, 2334, form)])
        for ref, start, end, _ in hits:
            self.assertEqual(chapters[ref][start:end], form)
            self.assertEqual(
                [(a, b) for a, b in punctuation_spans("arians-2", ref)
                 if a <= start and end <= b],
                [], ref,
            )

        objection, reply = chapters["58"], chapters["59"]
        self.assertIn("πρόφασιν εὕρωσιν οὗτοι λέγειν", objection[:1269])
        proposal, turn, _ = objection[1287:].partition("Ἀλλὰ μετὰ")
        self.assertTrue(turn)
        self.assertIn("μετὰ ταῦτα ἔφησε", proposal)
        self.assertIn("ταὐτὸν γὰρ τὸ γέννημα καὶ ποίημά ἐστιν", proposal)
        self.assertIn("γέγραπται γὰρ", reply[:2316])
        _, grace, after = reply[2334:].partition("ὕστερον δὲ, δεξάμενοι τὴν τοῦ Πνεύματος χάριν")
        self.assertTrue(grace)
        self.assertIn("οὐδὲν ἧττόν εἰσι πάλιν οἱ ἄνθρωποι ποιήματα κατὰ φύσιν", after)
        self.assertIn("πρὸ δὲ πάντων βουνῶν γεννᾷ με", chapters["60"])
        self.assertIn("πρὸ δὲ πάντων βουνῶν ἔκτισέ με", chapters["60"])

        article = Path(__file__).resolve().parents[1] / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### When do we become sons?")[2].split("\n#", 1)[0]
        discussion = " ".join(section.split())
        objection, second, rest = discussion.partition("arians-2 59")
        reply, third, proverbs = rest.partition("arians-2 60")
        self.assertIn("arians-2 58", objection)
        self.assertTrue(second, "Missing the authorial appeal in arians-2 59")
        self.assertTrue(third, "Missing the reversal in arians-2 60")
        self.assertIn("projected objection", objection)
        self.assertIn("interchangeable", objection)
        self.assertIn("Ἀλλὰ", objection)
        self.assertIn("Athanasius’s own argument", reply)
        self.assertIn("γέγραπται γὰρ", reply)
        self.assertIn("grace of the Spirit", reply)
        self.assertIn("order of mention", proverbs)
        self.assertIn("before all the hills", proverbs)

        proposal, turn, answer = objection.partition("Ἀλλὰ μετὰ")
        self.assertIn("πρόφασιν εὕρωσιν οὗτοι λέγειν", proposal)
        self.assertIn("μετὰ ταῦτα ἔφησε", proposal)
        self.assertTrue(turn)
        self.assertIn("μετὰ τὸ κτίσαι αὐτοὺς", answer)
        self.assertIn("ὕστερον δὲ, δεξάμενοι τὴν τοῦ Πνεύματος χάριν", reply)
