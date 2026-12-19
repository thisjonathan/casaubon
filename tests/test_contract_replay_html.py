"""Proof headings follow the signed question in an offline replay."""
import unittest
from xml.etree import ElementTree

from casaubon import replay_html


class ReplayHTMLContractTests(unittest.TestCase):
    def test_same_denial_changes_role_when_question_is_reversed(self):
        # 451 grants !fusion directly. Neither question changes the grants.
        _, positive, negative = replay_html.trace(["use 451", "A ? fusion", "A ? !fusion"])
        for step, role in ((positive, "Opposite"), (negative, "As asked")):
            with self.subTest(question=step.text):
                article = ElementTree.fromstring(replay_html.article(step))
                conclusions = ["".join(p.itertext()).split()[0] for p in article.iter("pre")]
                self.assertEqual(conclusions, ["!fusion"])
                headings = [" ".join("".join(h.itertext()).split()) for h in article.iter("h4")]
                self.assertEqual(headings, [role])
