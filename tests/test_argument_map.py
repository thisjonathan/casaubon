"""Offline signed argument maps."""
from dataclasses import replace
from html import escape
from importlib.util import find_spec
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import catalog
from casaubon.registry import ROOT


class ArgumentMapTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.argument_map"), "missing map generator")
        from casaubon import argument_map
        self.api = argument_map

    def test_alternatives_keep_each_leaf_and_its_own_transcription(self):
        query = "suffered(word,human)"
        docs = ("Cyril12", "Leo28", "431", "Leo28")
        page = self.api.render(query, docs)
        self.assertEqual(page, self.api.render(query, docs))
        self.assertIn("SUPPORTED", page)
        self.assertEqual(page.count("Direct grant · Cyril12"), 2)
        self.assertEqual(page.count("Direct grant · Leo28"), 1)
        self.assertEqual(page.count("cyril-cross"), 2)
        self.assertEqual(page.count("leo-cross"), 1)
        self.assertIn("Rule · passion", page)
        cross = page.split("Rule · cross")[1]
        self.assertIn("crucified(word,human)", cross)
        cyril, leo = cross.split("Direct grant · Leo28")
        self.assertIn("Twelve Anathemas, 12", cyril)
        self.assertIn("cyril-cross", cyril)
        self.assertNotIn("leo-cross", cyril)
        self.assertIn("Signed grant</b> · crucified(word,human)", leo)
        self.assertIn("Et rursum Filius Dei", leo)
        self.assertIn("Letter 28 to Flavian, V, opening paragraph", leo)

    def test_blocked_path_keeps_missing_and_established_premises(self):
        page = self.api.render("theotokos(mary)", ["Nestorius"])
        self.assertIn("Blocked rule · title", page)
        self.assertIn("Blocked rule · birth", page)
        self.assertIn("OPEN · sameperson(child,word)", page)
        self.assertIn("SUPPORTED · god(word)", page)
        self.assertIn("Direct grant · Nestorius", page)
        opposed = self.api.render("count(naturalwills,one)", ["681"])
        self.assertIn("OPPOSED · count(naturalwills,one)", opposed)
        self.assertIn("Missing · count(naturalwills,one)", opposed)

    def test_documented_nestorius_keyboard_route(self):
        guide = ROOT / "docs/argument-map/README.md"
        self.assertTrue(guide.is_file())
        instructions = guide.read_text("utf-8")
        page = self.api.render("theotokos(mary)", ["Nestorius"])
        controls = re.findall(r'<(a|summary)\b([^>]*)>([^<]*)</\1>', page)
        order = [(tag, label) for tag, _, label in controls]
        self.assertEqual(order, [
            ("a", "Query"), ("a", "Opposite"),
            ("summary", "Blocked rule · title"),
            ("summary", "Blocked rule · birth"),
            ("summary", "Direct grant · Nestorius · Reply on impassibility and the Marian title"),
        ])
        self.assertIn('href="#query"', controls[0][1])
        self.assertIn('href="#opposite"', controls[1][1])
        self.assertRegex(page, r'<section\b[^>]*id="opposite"[^>]*tabindex="-1"')
        self.assertEqual(page.count("<details open>"), 2)
        self.assertIn("<details><summary>Direct grant · Nestorius", page)

        source = len(order) - 1
        opposite = order.index(("a", "Opposite"))
        keys = ["Tab"] * (source + 1) + ["Enter"]
        keys += ["Shift+Tab"] * (source - opposite) + ["Enter"]
        self.assertIn("```text\n" + " ".join(keys) + "\n```", instructions)
        self.assertIn("let the page finish scrolling", " ".join(instructions.split()))
        self.assertIn("Home", instructions)

    def test_denial_first_and_independent_exact_bounds(self):
        q = "!priorabsence(word)"
        docs = ["325", "Arius"]
        page = self.api.render(q, docs, limit=2)
        self.assertIn("BOTH · !priorabsence(word)", page)
        self.assertNotIn("TRUNCATED", page)
        first, second = page.split('<section id="opposite"')
        self.assertIn("Direct grant · 325", first)
        self.assertIn("Direct grant · Arius", second)
        small = self.api.render(q, docs, {"priorabsence(word)": "trial"}, limit=2)
        self.assertEqual(small.count("TRUNCATED"), 1)
        self.assertIn("Direct grant · Arius", small)
        self.assertIn("BOTH · !priorabsence(word)", small)
        for bad in (0, -1, True, 1.5, 257):
            with self.assertRaises(ValueError):
                self.api.render(q, docs, limit=bad)

    def test_untrusted_text_and_workflow(self):
        payload = '</summary><script>alert("x")</script><img src=x>&'
        passage = next(p for p in catalog.load() if p.id == "leo-cross")
        with patch.object(catalog, "load", return_value=[replace(passage, excerpt=payload)]):
            page = self.api.render("crucified(word,human)", ["Leo28"],
                                   {"crucified(word,human)": payload})
        self.assertEqual(page.count(escape(payload)), 2)
        self.assertNotIn("<script", page)
        self.assertNotIn("<img", page)
        guide = ROOT / "docs/argument-map/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn("-m casaubon.argument_map Cyril12 Leo28 431", guide.read_text("utf-8"))

    def test_cli_and_cut_inside_a_rule(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "map.html"
            self.api.main(["431", "theotokos(mary)", "--output", str(path), "--limit", "2"])
            page = path.read_text("utf-8")
        self.assertIn("SUPPORTED · theotokos(mary)", page)
        self.assertIn("Rule · title", page)
        self.assertIn("TRUNCATED", page)
        self.assertNotIn("Rule · birth", page)
