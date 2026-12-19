import unittest
from pathlib import Path

from casaubon.dialogue import Session, close, run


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

    def test_shared_title_survives_one_objection(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Conversation.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        self.assertIn("retainedTitle = preserveShared objection sharedTitle", source)

        guide = root / "docs" / "laws" / "Conversation.md"
        self.assertTrue(guide.is_file())
        _, start, tail = guide.read_text(encoding="utf-8").partition("## Two routes to the title")
        self.assertTrue(start)
        _, fence, tail = tail.partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)

        session = Session()
        queries = []
        for line in trial.splitlines():
            session.turn(line)
            # Commitments also record prior judgments and any new clashes.
            if " ? " in line:
                queries.append(session.samples[-1])
        title = "theotokos(mary)"
        self.assertEqual([row[2] for row in queries], [title] * 6)
        self.assertEqual([row[3] for row in queries],
                         ["supported"] * 4 + ["both", "both"])
        book = ("431",)
        local = (title,)
        conflict = (title, "!" + title)
        self.assertEqual([row[:2] for row in queries], [
            (book, ()), ((), local), (book, local),
            (book, ()), ((), conflict), (book, conflict),
        ])
        a, b, _, later_a, later_b, _ = [
            close(docs, dict.fromkeys(grants, "trial")) for docs, grants, *_ in queries
        ]
        self.assertEqual(a.keys() & b.keys(), {title})
        self.assertEqual(later_a.keys() & later_b.keys(), {title})
        self.assertTrue(a[title].origin.startswith("title · "))
        self.assertTrue(a[title].premises[0].origin.startswith("birth · "))
        self.assertEqual(b[title].origin, "trial")
