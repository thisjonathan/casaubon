"""Compare minimal local grounds for Theotokos with signed forward closure."""

from itertools import combinations
from pathlib import Path
import unittest

from casaubon.dialogue import close


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
DEITY = "god(word)"
WORD = "born(word,mary,human)"
CHILD = "born(child,mary,human)"
IDENTITY = "sameperson(child,word)"


class MarianTitleTests(unittest.TestCase):
    def test_local_bases_and_letter(self):
        bases = {frozenset([TITLE]), frozenset([DEITY, WORD]),
                 frozenset([DEITY, CHILD, IDENTITY])}
        denial = "!" + TITLE
        grants = (TITLE, DEITY, WORD, CHILD, IDENTITY, denial)
        successful = set()
        for size in range(len(grants) + 1):
            for group in combinations(grants, size):
                local = frozenset(group)
                known = close(local=dict.fromkeys(group, "trial"))
                self.assertEqual(TITLE in known, any(b <= local for b in bases), group)
                self.assertEqual(denial in known, denial in local, group)
                if TITLE in known:
                    successful.add(local)
        self.assertEqual(len(successful), 42)
        self.assertEqual({s for s in successful if not any(t < s for t in successful)},
                         bases)

        # Same empty local scope, now with one book.
        self.assertNotIn(TITLE, close())
        self.assertEqual(close(("431",))[TITLE].origin.split()[0], "title")

    def test_checked_classification_in_article(self):
        module = ROOT / "agda/GrantSupports.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition("module MarianTitle where")[2]
        article = guide.read_text(encoding="utf-8")
        for name in ("criterion", "classify", "noLocalRoute"):
            self.assertIn(f"  {name} :", body)
            self.assertIn(f"[MarianTitle.{name}](../../agda/GrantSupports.agda)", article)
