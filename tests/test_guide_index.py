"""Follow the source guide's personal reading from the transcript to Cairo."""
import re
import unittest

from casaubon import dialogue, index
from casaubon.registry import CASES, DOCS, ROOT
from tests.test_source_index import sections


class IndexGuideTests(unittest.TestCase):
    def test_one_will_before_and_after_cairo(self):
        guide = ROOT / "docs/index/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")

        def cited_lines(path):
            target = "../../" + path.relative_to(ROOT).as_posix()
            link = re.search(r"\]\(" + re.escape(target) + r"#L(\d+)-L(\d+)\)", text)
            self.assertIsNotNone(link, target)
            start, end = map(int, link.groups())
            lines = path.read_text(encoding="utf-8").splitlines()
            self.assertTrue(1 <= start <= end <= len(lines))
            return lines[start - 1:end]

        transcript = CASES["07"].path
        session = dialogue.Session()
        answers = []
        for line in cited_lines(transcript):
            session.turn(line)
            if line.strip() == "B ? one will":
                answers.append(session.samples[-1][:4])
        claim = "count(personalwills,one)"
        self.assertEqual(answers, [
            (("681",), (), claim, "open"),
            (("681", "2014"), (), claim, "supported"),
        ])

        locator = DOCS["2014"].claims[claim]
        passage = cited_lines(transcript.with_name("case.json"))
        self.assertIn(f'"{locator}"', passage[0])
        self.assertIn(f'"{claim}"', "\n".join(passage))
        blocks = sections(index.render())
        anchor = "ref-claim-affirm-count-personalwills-one"
        self.assertIn("#" + anchor, text)
        self.assertIn(f"(#{index.passage_id('2014', locator)})", blocks[anchor])
        question = re.search(r"#(ref-question-one-will-[a-f0-9]+)", text)
        self.assertIsNotNone(question)
        for number in (11, 14):
            self.assertIn(f"(#{question[1]})", blocks[f"ref-line-07-{number}"])
            row = next(r for r in blocks[question[1]].splitlines()
                       if f"#ref-line-07-{number})" in r)
            self.assertIn(f"(#{anchor})", row)
