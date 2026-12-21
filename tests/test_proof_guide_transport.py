import re
import unittest
from pathlib import Path

from casaubon.dialogue import run


ROOT = Path(__file__).resolve().parents[1]
AGDA = ROOT / "agda"


class ProofGuideTransportTests(unittest.TestCase):
    def setUp(self):
        guide = AGDA / "README.md"
        self.assertTrue(guide.is_file())
        self.guide = guide.read_text(encoding="utf-8")
        _, heading, body = self.guide.partition("### When can a verdict change?")
        self.assertTrue(heading)
        self.section = body.partition("### Which distinctions survive one loss?")[0]

    def test_transport_references(self):
        modules = {
            "KnowledgeOrder": ("Inclusion", "Transport", "transport", "status-monotone",
                               "status-monotone-inclusion", "Semantics.weaken",
                               "Semantics.preserve", "VerdictJoin.joint-bound",
                               "Example.transport-title", "Letters.replace-book",
                               "Letters.different-keys"),
            "Conversation": ("scriptInclusion", "preserveSpeaker", "preserveShared",
                             "preservePool", "sharedToPool"),
            "Pooling": ("noVerdictCombiner",),
        }
        for module, names in modules.items():
            path = AGDA / f"{module}.agda"
            self.assertTrue(path.is_file())
            self.assertIn(f"({path.name})", self.section)
            source = path.read_text(encoding="utf-8")
            for name in names:
                with self.subTest(module=module, name=name):
                    self.assertIn(f"`{name}`", self.section)
                    owner, _, symbol = name.rpartition(".")
                    body = source
                    if owner:
                        body = source.partition(f"module {owner} where")[2]
                        body = re.split(r"\n\S", body, maxsplit=1)[0]
                    self.assertRegex(body, rf"(?m)^ *{re.escape(symbol)} :")
        for law, heading in (("KnowledgeOrder", "Try a derived claim"),
                             ("Conversation", "Can two open answers predict a joint verdict?")):
            link = f"../docs/laws/{law}.md"
            path = AGDA / link
            self.assertTrue(path.is_file())
            self.assertIn(f"({link})", self.guide)
            anchor = heading.lower().rstrip("?").replace(" ", "-")
            self.assertIn(f"({link}#{anchor})", self.guide)
            self.assertIn(f"## {heading}", path.read_text(encoding="utf-8").splitlines())

    def test_trial_with_and_without_identity(self):
        block = re.search(r"```text\n(.*?)\n```", self.section, re.S)
        self.assertIsNotNone(block)
        trial = block.group(1).splitlines()
        original = ROOT / "sources/10-premises/dialogue.txt"
        self.assertTrue(original.is_file())
        lines = original.read_text(encoding="utf-8").splitlines()
        self.assertEqual(trial, [lines[i - 1] for i in (2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 15, 16)])

        def verdicts(moves):
            session = run(moves, quiet=True)
            return [row[3] for row in session.samples if row[2] == "theotokos(mary)"]

        self.assertEqual(verdicts(trial), ["open", "open", "supported", "both", "open"])
        trial.remove("B + sameperson(child,word)")
        self.assertEqual(verdicts(trial), ["open", "open", "open", "opposed", "open"])
