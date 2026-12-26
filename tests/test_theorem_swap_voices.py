"""Exchange the suppliers in the guide's two routes to the Marian title."""

import unittest

from casaubon.dialogue import Session, close, status
from casaubon.registry import ROOT


class SwapVoicesTests(unittest.TestCase):
    def test_exchange_moves_the_private_denial(self):
        title = "theotokos(mary)"

        def trial(reader, objector):
            session = Session()
            session.turn(f"{reader} uses 431")
            session.turn(f"{objector} + {title}")
            session.turn(f"{objector} - {title}")
            a, b, pool = (set(close(*session.context(names)))
                          for names in (("A",), ("B",), ("A", "B")))
            return a, b, pool, a & b

        a, b, pool, shared = trial("A", "B")
        renamed = trial("B", "A")
        self.assertEqual(renamed, (b, a, pool, shared))
        self.assertEqual(shared, {title})
        self.assertEqual(status(pool, title), "both")
        self.assertEqual(status(a, title), "supported")
        self.assertEqual(status(renamed[0], title), "both")

    def test_guide_identifies_exchange_and_its_limit(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        _, declaration, body = module.read_text(encoding="utf-8").partition(
            "\nmodule VoiceExchange where")
        self.assertTrue(declaration)
        _, mention, section = guide.read_text(encoding="utf-8").partition(
            "`VoiceExchange`")
        self.assertTrue(mention)
        for name in ("pooledStatus", "shared", "named", "fixedA"):
            self.assertIn(f"\n  {name} :", body.partition("\nmodule ")[0])
            self.assertIn(f"`{name}`", section.partition("\n## ")[0])
