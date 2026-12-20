"""What can a reader recover about the order of two grants?"""
from itertools import product
from pathlib import Path
import unittest

from casaubon.dialogue import Session, close


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
BOOK = "A uses 431"
ASSENT = f"B + {TITLE}"
ASK = f"B ? {TITLE}"


def trial(first, second):
    session = Session()
    answers = []
    for move in (first, second):
        session.turn(move)
        session.turn(ASK)
        answers.append(session.samples[-1][3])
    endpoints = []
    for people in (("A",), ("B",), ("A", "B")):
        books, local = session.context(people)
        endpoints.append((set(books), set(local), set(close(books, local))))
    return *answers, endpoints


class CommutationTests(unittest.TestCase):
    def test_two_extensions(self):
        # Each supplementary list starts empty and can only acquire 431.
        moves = [f"{voice} {action}" for voice in "AB"
                 for action in ("uses 431", f"+ {TITLE}", f"- {TITLE}")]
        for first, second in product(moves, repeat=2):
            with self.subTest(first=first, second=second):
                self.assertEqual(trial(first, second)[1:], trial(second, first)[1:])

    def test_intermediate_and_replacement(self):
        self.assertEqual(trial(BOOK, ASSENT)[:2], ("open", "supported"))
        self.assertEqual(trial(ASSENT, BOOK)[:2], ("supported", "supported"))
        denial = f"B - {TITLE}"
        self.assertEqual(trial(ASSENT, denial)[:2], ("supported", "both"))
        self.assertEqual(trial(denial, ASSENT)[:2], ("opposed", "both"))
        # Replacing B's list can remove the proof through birth and title.
        self.assertEqual(trial("B uses 431", "B uses Nestorius")[:2],
                         ("supported", "open"))
        self.assertEqual(trial("B uses Nestorius", "B uses 431")[:2],
                         ("open", "supported"))

    def test_article_and_proof(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("module ExtensionExchange where", source.splitlines())
        for name in ("forward", "backward", "statusForward", "statusBackward"):
            self.assertIn(f"    {name} :", source)
            self.assertIn(f"[ExtensionExchange.For.{name}](../../agda/Conversation.agda)", article)
        self.assertIn(f"{BOOK}\n{ASK}\n{ASSENT}\n{ASK}\n", article)
