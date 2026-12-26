"""Can the final grants recover a private answer at a fixed turn?"""
from pathlib import Path
import unittest

from casaubon.dialogue import Session, close


ROOT = Path(__file__).resolve().parents[1]
REPORT = "B ~ theotokos(mary)"
ASK = "B ? theotokos(mary)"


class HistoryTests(unittest.TestCase):
    def test_report_and_adoption(self):
        for book, final in (("431", "supported"), ("Nestorius", "open")):
            adopt = f"B uses {book}"
            endpoints = []
            for first, last, middle in ((REPORT, adopt, "open"), (adopt, REPORT, final)):
                with self.subTest(book=book, first=first):
                    session = Session()
                    for move in (first, ASK, last, ASK):
                        session.turn(move)
                    self.assertEqual([row[3] for row in session.samples], [middle, final])
                    contexts = [session.context([voice]) for voice in "AB"]
                    self.assertEqual(contexts, [((), {}), ((book,), {})])
                    endpoints.append([set(close(*context)) for context in contexts])
            self.assertEqual(endpoints[0], endpoints[1])

    def test_history_theorem_in_article(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        _, marker, body = module.read_text(encoding="utf-8").partition("module AnswerHistory where")
        self.assertTrue(marker, "missing AnswerHistory")
        article = guide.read_text(encoding="utf-8")
        section = article.partition("## Can the final verdict tell us who spoke first?")[2]
        section = section.split("\n## ", 1)[0]
        for name in ("criterion", "separation"):
            self.assertIn(f"\n  {name} :", body.partition("\nmodule ")[0])
            self.assertIn(f"[AnswerHistory.{name}](../../agda/Conversation.agda)", section)
        self.assertIn(f"{REPORT}\n{ASK}\nB uses 431\n{ASK}\n", section)
