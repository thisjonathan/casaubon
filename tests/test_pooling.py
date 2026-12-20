"""Reproduce the two worlds in Pooling.agda in the dialogue interpreter."""

import unittest

from casaubon.dialogue import run
from casaubon.registry import ROOT


class PoolingTests(unittest.TestCase):
    def test_identical_inputs_require_distinct_answers(self):
        self.assertIn("import Pooling", (ROOT / "agda/All.agda").read_text().splitlines())
        questions = [f"{voice} ? theotokos(mary)" for voice in ("A", "B", "A&B")]
        grants = ["A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)"]
        rows = run(["use none", *questions, *grants, *questions], quiet=True).samples
        verdicts = [v for _, _, claim, v, *_ in rows if claim == "theotokos(mary)"]
        self.assertEqual(verdicts[:3], ["open", "open", "open"])
        self.assertEqual(verdicts[3:], ["open", "open", "supported"])
