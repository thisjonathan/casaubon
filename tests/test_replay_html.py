"""Check physical lines and judgment boundaries against ordinary replay."""
import importlib.util
from contextlib import redirect_stderr
from html import escape
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import dialogue
from casaubon.registry import CASES, DOCS


class ReplayHTMLTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.replay_html"),
                             "missing offline replay viewer")
        from casaubon import replay_html
        self.viewer = replay_html

    def steps(self, key):
        case = CASES[key]
        return self.viewer.trace(case.path.read_text(encoding="utf-8").splitlines(),
                                 case.name + "/dialogue.txt")

    def test_commit_then_clash(self):
        step = self.steps("05")[15]
        before, clash = step.answers
        self.assertEqual(before.sample[1:4], ((), "fusion", "opposed"))
        self.assertEqual(clash.sample[1:4], (("fusion",), "fusion", "both"))
        self.assertEqual([p.origin for p in clash.proofs],
                         ["B, turn 16", "451 · Definition, final confession"])
        html = self.viewer.article(step)
        self.assertLess(html.index("BEFORE COMMITMENT"), html.index("OPPOSED"))
        self.assertLess(html.index("OPPOSED"), html.index("BOTH"))
        self.assertEqual(html.count("451 · Definition, final confession"), 2)

    def test_every_line_and_judgment(self):
        for key, case in CASES.items():
            with self.subTest(case=key):
                steps = self.steps(key)
                expected = dialogue.replay(case.path, quiet=True)
                self.assertEqual([a.sample for s in steps for a in s.answers], expected.samples)
                lines = case.path.read_text(encoding="utf-8").splitlines()
                self.assertEqual([s.text for s in steps], lines)
                session = dialogue.Session()
                for step in steps:
                    people = step.text.split()[0].split("&") if step.text.strip() else []
                    prior = session.context(people)
                    self.assertEqual(step.reply, session.turn(step.text))
                    self.assertEqual((step.line, step.shared, step.voices, step.depth),
                                     (session.line, session.books, session.voices, len(session.stack)))
                    html = self.viewer.article(step)
                    for index, answer in enumerate(step.answers):
                        docs, local, claim, verdict, _ = answer.sample
                        context = session.context(people) if index else prior
                        self.assertEqual((docs, local), (context[0], tuple(context[1])))
                        known = dialogue.close(*context)
                        proofs = tuple(known[p] for p in (claim, dialogue.flip(claim)) if p in known)
                        self.assertEqual(answer.proofs, proofs)
                        self.assertIn(f"<strong>{verdict.upper()}</strong>", html)
                        for proof in answer.proofs:
                            self.assertIn(escape("\n".join(proof.lines())), html)

    def test_speaker_identifiers_preserve_case(self):
        steps = self.viewer.trace(["A uses 681", "a uses 2014"])
        page = self.viewer.render("session", "Speaker documents", steps)
        style = page.split("<style>")[1].split("</style>")[0]
        self.assertRegex(style, r"\.speaker-id\s*\{[^}]*text-transform:\s*none\b")
        sections = self.viewer.article(steps[-1]).split("<section>")[1:]
        self.assertEqual(len(sections), 2)
        for section, name, key in zip(sections, ("A", "a"), ("681", "2014")):
            self.assertIn(f'<h3>Speaker <span class="speaker-id">{name}</span></h3>', section)
            self.assertIn(f"<summary>{key} ·", section)

    def test_readings_reports_and_restoration(self):
        steps = self.steps("07")
        self.assertEqual([steps[n-1].reply[0].split()[0] for n in (3, 5, 11, 14)],
                         ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
        self.assertIn("AMBIGUOUS", self.viewer.article(steps[2]))
        report = self.steps("05")[12]
        self.assertIn("REPORTED", self.viewer.article(report))
        self.assertFalse(report.answers or report.voices["B"].claims)
        steps = self.steps("13")
        self.assertEqual(steps[17].voices, steps[21].voices)
        self.assertEqual(steps[20].depth, 1)
        self.assertEqual(steps[21].depth, 0)
        self.assertEqual([steps[i].answers[0].sample[3] for i in (20, 22)], ["both", "opposed"])
        self.assertIn("Q, turn 20", self.viewer.article(steps[20]))
        self.assertNotIn("Q, turn 20", self.viewer.article(steps[21]))

    def test_rule_and_first_proofs(self):
        steps = self.viewer.trace(["use 681 431", "A - theotokos(mary)", "A by title"])
        html = self.viewer.article(steps[-1])
        self.assertIn("APPLIES", html)
        self.assertIn("theotokos(mary)  ←  title ·", html)
        self.assertIn("theotokos(mary)  ←  681 ·", html)
        self.assertIn("BOTH", html)
        self.assertIn("A, turn 2", html)

    def test_escape_and_static_transcript(self):
        hostile = '</title></script><img src=x onerror="alert(1)"> & Ω'
        with patch.dict(DOCS["451"].claims, {"!fusion": hostile}):
            steps = self.viewer.trace(["# " + hostile, "", "use 451", "A ? fusion"])
            html = self.viewer.render(hostile, hostile, steps)
        self.assertNotIn("<img", html)
        self.assertEqual(html.count("<script>"), 1)
        static = html.split("<script>")[0]
        self.assertGreaterEqual(static.count(escape(hostile)), 4)
        self.assertEqual(static.count("<article"), 4)
        self.assertIn("OPPOSED", static)
        self.assertNotIn("<article hidden", static)

    def test_exclusive_output_and_errors(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "δοκιμή.html"
            args = ["premises", "--output", str(path)]
            self.viewer.main(args)
            self.assertIn("A&amp;B", path.read_text(encoding="utf-8"))
            path.write_text("keep", encoding="utf-8")
            with redirect_stderr(StringIO()), self.assertRaises(SystemExit):
                self.viewer.main(args)
            self.assertEqual(path.read_bytes(), b"keep")
            with self.assertRaisesRegex(ValueError, "trial:2"):
                self.viewer.trace(["", "pop"], "trial")
            with self.assertRaisesRegex(ValueError, "unclosed"):
                self.viewer.trace(["push"])
