"""Trial claims remain hypothetical after a supposition is discharged."""
import importlib.util
import unittest
from xml.etree import ElementTree


class HypotheticalReplayTests(unittest.TestCase):
    def final_article(self, lines):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.replay_html"))
        from casaubon import replay_html

        for name in ("trace", "render"):
            self.assertTrue(callable(getattr(replay_html, name, None)), name)
        page = replay_html.render("Trial", "Fusion?", replay_html.trace(lines))
        main = ElementTree.fromstring(page[page.index("<main"):page.index("</main>") + 7])
        return main.find(f"article[@id='line-{len(lines)}']")

    def test_restored_denial_is_hypothetical_at_depth_zero(self):
        article = self.final_article(["A - fusion", "push", "A - fusion", "pop"])
        self.assertEqual(article.findtext("div/div"), "Line 4 · Scope depth 0")
        speaker = article.find("aside/section")
        self.assertEqual(speaker.findtext("h3/span"), "A")
        self.assertEqual(speaker.findtext("div/ul/li"), "Commitment !fusion · A, turn 3 → A, turn 1")
        self.assertEqual(["".join(li.itertext()) for li in speaker.findall("ul/li")],
                         ["!fusion · A, turn 1"])
        self.assertIn("Local claims (hypothetical)", [b.text for b in speaker.findall("b")])

    def test_commitment_response_identifies_hypothetical_denial(self):
        article = self.final_article(["A - fusion"])
        move = article.find("div[@class='move']")
        self.assertEqual(move.findtext("p/strong"), "OPEN")
        self.assertIn("Hypothetical local commitment · !fusion",
                      ["".join(p.itertext()) for p in move.findall("p")])
