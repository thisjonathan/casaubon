"""Compare six individual answers with a fresh pooled title query."""

import unittest
from collections import Counter
from itertools import product
from pathlib import Path

from casaubon.dialogue import Session


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
PREMISES = ("born(child,mary,human)", "sameperson(child,word)", "god(word)")
QUESTIONS = tuple(product(("A", "B"), PREMISES))


def observe(grants):
    session = Session()
    session.turn("use none")
    for speaker, claim in grants:
        session.turn(f"{speaker} + {claim}")

    def ask(speaker, claim):
        session.turn(f"{speaker} ? {claim}")
        return session.samples[-1][3]

    answers = {key: ask(*key) for key in QUESTIONS}
    titles = tuple(ask(s, TITLE) for s in ("A", "B", "A&B"))
    return answers, titles


class TitleObservationsTests(unittest.TestCase):
    def test_all_distributions(self):
        counts = Counter()
        for mask in product((False, True), repeat=len(QUESTIONS)):
            grants = [q for q, include in zip(QUESTIONS, mask) if include]
            answers, (a, b, pool) = observe(grants)
            for key, verdict in answers.items():
                self.assertEqual(verdict, "supported" if key in grants else "open")
            for voice, verdict in zip(("A", "B"), (a, b)):
                complete = all((voice, p) in grants for p in PREMISES)
                self.assertEqual(verdict, "supported" if complete else "open", grants)
            covered = all("supported" in (answers["A", p], answers["B", p])
                          for p in PREMISES)
            self.assertEqual(pool, "supported" if covered else "open", grants)
            counts[pool] += 1
        self.assertEqual(counts, {"supported": 27, "open": 37})

    def test_each_individual_answer_can_matter(self):
        for voice, other in (("A", "B"), ("B", "A")):
            for p in PREMISES:
                rest = [(other, q) for q in PREMISES if q != p]
                before, titles = observe(rest)
                after, more = observe(rest + [(voice, p)])
                self.assertEqual(titles, ("open", "open", "open"))
                self.assertEqual(more, ("open", "open", "supported"))
                self.assertEqual(before[voice, p], "open")
                self.assertEqual(after, {**before, (voice, p): "supported"})

    def test_direct_title_bypasses_questions(self):
        answers, titles = observe([("A", TITLE)])
        self.assertEqual(set(answers.values()), {"open"})
        self.assertEqual(titles, ("supported", "open", "supported"))

    def test_direct_word_birth_bypasses_identity(self):
        answers, titles = observe([("A", "born(word,mary,human)"), ("B", "god(word)")])
        self.assertEqual(answers, {q: "supported" if q == ("B", "god(word)") else "open"
                                   for q in QUESTIONS})
        self.assertEqual(titles, ("open", "open", "supported"))

    def test_article_tracks_pooling_declarations(self):
        module = ROOT / "agda/Pooling.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("noVerdictCombiner :", source)
        self.assertIn("[Pooling.noVerdictCombiner](../../agda/Pooling.agda)", article)
        namespace = "module TitleObservations where"
        self.assertIn(namespace, source.splitlines())
        body = source.partition(namespace)[2]
        for name in ("reconstruct", "predict"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[TitleObservations.{name}](../../agda/Pooling.agda)", article)

    def test_article_trial_and_deletions(self):
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        _, heading, section = article.partition("## Which questions recover the pooled proof?")
        self.assertTrue(heading)
        _, fence, rest = section.partition("\n## ")[0].partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = rest.partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        grants = ["A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)"]
        self.assertEqual(lines[:4], ["use none", *grants])
        questions = [(s, p) for p in PREMISES for s in ("A", "B")]
        questions.extend((s, TITLE) for s in ("A", "B", "A&B"))
        self.assertEqual(lines[4:], [f"{s} ? {p}" for s, p in questions])
        for omitted in [None, *grants]:
            session = Session()
            actual = []
            for line in lines:
                if line != omitted:
                    session.turn(line)
                    if " ? " in line:
                        actual.append(session.samples[-1][3])
            retained = set(grants) - {omitted}
            expected = ["supported" if f"{s} + {p}" in retained else "open"
                        for s, p in questions[:6]]
            expected.extend(["open", "open", "open" if omitted else "supported"])
            self.assertEqual(actual, expected, omitted)
