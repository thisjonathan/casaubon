import unittest
from pathlib import Path

from casaubon.dialogue import close, run


class ConversationTests(unittest.TestCase):
    def test_shared_denial_and_pooled_title(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Conversation.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        for name in ("scriptInclusion", "preserveSpeaker", "preserveShared",
                     "preservePool", "sharedToPool", "jointConflict"):
            self.assertRegex(source, rf"(?m)^{name} :")

        guide = root / "docs" / "laws" / "Conversation.md"
        self.assertTrue(guide.is_file())
        _, start, tail = guide.read_text(encoding="utf-8").partition("```text\n")
        self.assertTrue(start)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)
        title = "theotokos(mary)"
        queries = [row for row in run(trial.splitlines(), quiet=True).samples
                   if row[2] == title]
        self.assertEqual([row[3] for row in queries],
                         ["open", "open", "supported", "opposed", "opposed", "both"])

        def consequences(row):
            docs, grants = row[:2]
            return set(close(docs, dict.fromkeys(grants, "trial")))

        a, b, pool, later_a, later_b, later_pool = map(consequences, queries)
        self.assertNotIn(title, a | b)
        self.assertIn(title, pool)
        self.assertEqual(a & b, set())
        self.assertEqual(later_a & later_b, {"!" + title})
        for before, after in ((a, later_a), (b, later_b), (pool, later_pool)):
            self.assertEqual(after, before | {"!" + title})
