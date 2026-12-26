"""What can a reader recover from the entire set of common consequences?"""
import unittest
from pathlib import Path

from casaubon.compare import compare
from casaubon.dialogue import close, run


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
DENIAL = "!" + TITLE
TRIAL = [
    "A uses 431", "B uses 431",
    f"A - {TITLE}", f"B - {TITLE}",
    *(f"{voice} ? {TITLE}" for voice in ("A", "B", "A&B")),
]


class SharedDisagreementTests(unittest.TestCase):
    def test_article_and_checked_declarations(self):
        module = ROOT / "agda/Agreement.agda"
        self.assertTrue(module.is_file())
        self.assertIn("import Agreement", (ROOT / "agda/All.agda").read_text().splitlines())
        source = module.read_text().partition("module SharedDisagreement where")[2]
        article = (ROOT / "docs/laws/Conversation.md").read_text()
        section = article.partition("### Who objects to the title?")[2].split("\n## ", 1)[0]
        for name in ("classify", "necessary", "sufficient", "cyril", "noRecovery"):
            self.assertRegex(source, rf"(?m)^  {name} :")
            self.assertIn(f"`SharedDisagreement.{name}`", section)
        trial = section.partition("```text\n")[2].partition("```")[0]
        self.assertEqual(trial.splitlines(), TRIAL)

    def test_whole_comparison_and_pool(self):
        baseline = set(close(("431",)))
        self.assertEqual(len(baseline), 14)
        self.assertIn("!originates(mary,divine)", baseline)
        self.assertIn(TITLE, baseline)
        self.assertNotIn(DENIAL, baseline)
        groups = {}
        for suppliers in ("", "A", "B", "AB"):
            with self.subTest(suppliers=suppliers):
                lines = [line for line in TRIAL if " - " not in line or line[0] in suppliers]
                session = run(lines, quiet=True)
                a, b = (session.voices[v] for v in "AB")
                common = frozenset(compare(a, b)["common"])
                groups.setdefault(common, []).append(suppliers)
                expected = ["both" if v in suppliers else "supported" for v in "AB"]
                self.assertEqual([row[3] for row in session.samples[-3:]],
                                 expected + ["both" if suppliers else "supported"])
        self.assertEqual(groups, {frozenset(baseline): ["", "A", "B"],
                                  frozenset(baseline | {DENIAL}): ["AB"]})
