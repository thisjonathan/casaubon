"""A private answer can change twice inside a discharged block."""
from pathlib import Path
import unittest

from casaubon.dialogue import Session


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
ASK = f"B ? {TITLE}"
ASSENT = f"B + {TITLE}"
DENIAL = f"B - {TITLE}"
TRIAL = [ASK, "A uses 431", "push", ASSENT, ASK, "push", DENIAL, ASK,
         "pop", ASK, "pop", ASK, f"A&B ? {TITLE}", ASSENT, ASK]


def answers(lines):
    session = Session()
    for line in lines:
        session.turn(line)
        if " ? " in line:
            yield session.samples[-1][:4]


class PrivatePathTests(unittest.TestCase):
    def test_other_speaker_preserves_each_verdict(self):
        for start, verdict in [([], "open"), ([ASSENT], "supported"),
                               ([DENIAL], "opposed"), ([ASSENT, DENIAL], "both")]:
            with self.subTest(verdict=verdict):
                before, after = answers([*start, ASK, "A uses 431", f"A - {TITLE}", ASK])
                self.assertEqual(before[3], verdict)
                self.assertEqual(after, before)

    def test_nested_and_permanent(self):
        empty = ((), (), TITLE, "open")
        supported = ((), (TITLE,), TITLE, "supported")
        self.assertEqual(list(answers(TRIAL)), [
            empty, supported, ((), (TITLE, "!" + TITLE), TITLE, "both"),
            supported, empty, (("431",), (), TITLE, "supported"), supported,
        ])
        self.assertEqual(list(answers([ASK, ASSENT, ASK])), [empty, supported])

    def test_article_and_proof(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file())
        _, namespace, body = module.read_text(encoding="utf-8").partition("module PrivatePath where")
        self.assertTrue(namespace)
        article = guide.read_text(encoding="utf-8")
        for name in ("forward", "backward", "trial", "noReturn"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[PrivatePath.{name}](../../agda/Conversation.agda)", article)
        self.assertIn("```text\n" + "\n".join(TRIAL) + "\n```", article)
