"""Follow the CLI guide from Cyril's indexed excerpt to the title judgment."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import CASES, ROOT


class CliGuideTests(unittest.TestCase):
    def test_cyril_excerpt_and_title_replay(self):
        guide = (ROOT / "docs/cli/README.md").read_text(encoding="utf-8")
        search = re.search(r"\bcatalog '([^']+)' --json", guide)
        self.assertIsNotNone(search, "Missing catalog search for Cyril's Greek")
        hits = list(catalog.search(catalog.load(), search[1]))
        self.assertEqual([p.id for p in hits], ["cyril-birth"])
        passage = hits[0]
        self.assertIn(search[1], passage.excerpt)
        self.assertEqual(passage.grants, ("!originates(mary,divine)",))

        case = CASES["04"]
        self.assertEqual(case.name, passage.case)
        self.assertIn(f"run {case.number} --json", guide)
        target = case.path.relative_to(ROOT).as_posix()
        link = re.search(r"\(\.\./\.\./" + re.escape(target) + r"#L(\d+)-L(\d+)\)", guide)
        self.assertIsNotNone(link, "Missing link to the title exchange")
        start, end = map(int, link.groups())
        lines = case.path.read_text(encoding="utf-8").splitlines()
        self.assertGreaterEqual(start, 1)
        self.assertLessEqual(end, len(lines))
        moves = list(dialogue.iter_history(lines[start - 1:end]))
        attempts = [move for move in moves if move.text.strip() == "N by title"]
        self.assertEqual(len(attempts), 1)
        self.assertEqual(attempts[0].post_context(), (("Nestorius",), {}))
        self.assertEqual(attempts[0].post_status("theotokos(mary)"), "open")
        self.assertEqual(attempts[0].samples, ())
        judgments = [row[:4] for move in moves for row in move.samples]
        self.assertIn(((passage.document,), (), "theotokos(mary)", "supported"), judgments)
        self.assertIn(((passage.document,), (), dialogue.flip(passage.grants[0]), "opposed"),
                      judgments)
