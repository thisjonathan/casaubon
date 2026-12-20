"""Check the knowledge bounds against pooling and comparison."""
import unittest
from itertools import product
from pathlib import Path

from casaubon.compare import compare
from casaubon.dialogue import Speaker, close, run, status
from casaubon.registry import DOCS


ROOT = Path(__file__).resolve().parents[1]
QUESTION = "honourreaches(icon,word)"
DENIAL = "!" + QUESTION
SIGNS = {
    "open": set(), "supported": {QUESTION},
    "opposed": {DENIAL}, "both": {QUESTION, DENIAL},
}


class VerdictJoinTests(unittest.TestCase):
    def test_least_bound_and_reversal(self):
        # Only direct signs are available, so no mixed rule can fire.
        def observe(signs):
            facts = close(local=dict.fromkeys(signs, "A"))
            return tuple(SIGNS[status(facts, q)] for q in (QUESTION, DENIAL))

        flip = {QUESTION: DENIAL, DENIAL: QUESTION}
        for a, b in product(SIGNS.values(), repeat=2):
            with self.subTest(a=a, b=b):
                joined, reversed_join = observe(a | b)
                self.assertTrue(a <= joined and b <= joined)
                for bound in SIGNS.values():
                    if a <= bound and b <= bound:
                        self.assertLessEqual(joined, bound)
                self.assertEqual(reversed_join, {flip[q] for q in joined})
                self.assertEqual(reversed_join, observe(a)[1] | observe(b)[1])

    def test_article_and_split_honour(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        namespace = "module VerdictJoin where"
        self.assertIn(namespace, source.splitlines())
        body = source.partition(namespace)[2]
        for name in ("join", "left", "right", "least", "swap-join", "joint-bound"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`VerdictJoin.{name}`", article)

        self.assertIn("\n  module SplitHonour where", body)
        self.assertIn("\n    strict : supported ⊑ join unsettled unsettled → ⊥", body)
        self.assertIn("`VerdictJoin.SplitHonour`", article)

        _, heading, section = article.partition("## Can two open answers settle where honour goes?")
        self.assertTrue(heading)
        _, fence, tail = section.partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        grants = ["A + represents(icon,word)", "B + permitted(veneration,icon)"]
        questions = [f"{voice} ? {QUESTION}" for voice in ("A", "B", "A&B")]
        self.assertEqual(lines, ["use none", *grants, *questions])
        for omitted in (None, *grants):
            samples = run([line for line in lines if line != omitted], quiet=True).samples
            a, b, pool = [row[3] for row in samples if row[2] == QUESTION]
            self.assertEqual((a, b), ("open", "open"))
            self.assertEqual(SIGNS[a] | SIGNS[b], set())
            self.assertEqual(pool, "open" if omitted else "supported", omitted)


class VerdictMeetTests(unittest.TestCase):
    def test_greatest_bound_and_reversal(self):
        for a, b in product(SIGNS.values(), repeat=2):
            with self.subTest(a=a, b=b):
                left = Speaker(claims=dict.fromkeys(a, "A"))
                right = Speaker(claims=dict.fromkeys(b, "B"))
                result = compare(left, right)
                common = result["common"]
                meet = SIGNS[status(common, QUESTION)]
                self.assertEqual(meet, a & b)
                self.assertLessEqual(meet, a)
                self.assertLessEqual(meet, b)
                for bound in SIGNS.values():
                    self.assertEqual(bound <= meet, bound <= a and bound <= b)
                self.assertEqual(SIGNS[status(common, DENIAL)],
                                 SIGNS[status(result["left"], DENIAL)] &
                                 SIGNS[status(result["right"], DENIAL)])

    def test_common_conclusion_without_common_direct_claim(self):
        question = "suffered(word,human)"
        gregory = DOCS["Gregory101"].claims.keys()
        leo = DOCS["Leo28"].claims.keys()
        self.assertEqual(gregory & leo, set())
        initial = close(local=dict.fromkeys(gregory & leo, "C"))
        self.assertEqual(status(initial, question), "open")
        result = compare("Gregory101", "Leo28", question)
        self.assertEqual(result["common"], [question])
        self.assertEqual(result["left"].keys() & result["right"].keys(), {question})
        for side in ("left", "right"):
            self.assertEqual(result["query"][side], "supported")
        self.assertIn(question, gregory)
        self.assertEqual(result["left"][question]["premises"], [])
        self.assertEqual(result["right"][question]["origin"].split()[0], "cross")
        self.assertEqual(result["right"][question]["premises"], ["crucified(word,human)"])
        # Withhold the event attribution while retaining Gregory's other grants.
        capacity = close(local=dict.fromkeys(gregory - {question}, "A"))
        self.assertEqual(status(capacity, question), "open")

    def test_meet_laws_and_documented_trial(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        _, namespace, body = module.read_text(encoding="utf-8").partition("module VerdictMeet where")
        self.assertTrue(namespace, "missing VerdictMeet")
        article = guide.read_text(encoding="utf-8")
        for name in ("meet", "left", "right", "greatest", "swap-meet", "common-bound"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`VerdictMeet.{name}`", article)
        self.assertIn("\n  module Passion where", body)
        self.assertIn("\n    strict : meet supported supported ⊑ unsettled → ⊥", body)
        _, heading, section = article.partition("## Can two letters agree without sharing a premise?")
        self.assertTrue(heading)
        _, fence, tail = section.partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        question = "suffered(word,human)"
        books = ["A uses Gregory101", "B uses Leo28"]
        self.assertEqual(lines, ["use none", *books, *[f"{v} ? {question}" for v in "ABC"]])
        for omitted in (None, *books):
            rows = run([line for line in lines if line != omitted], quiet=True).samples
            expected = [() if line == omitted else (line.split()[-1],) for line in books] + [()]
            self.assertEqual([row[:4] for row in rows], [
                (docs, (), question, "supported" if docs else "open") for docs in expected
            ])

    def test_gregory_capacity_reading(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        passion = module.read_text(encoding="utf-8").partition("module Passion where")[2]
        _, declaration, body = passion.partition("data Capacity : Grant → Set where")
        self.assertTrue(declaration, "missing Passion.Capacity")
        grants = body.split("\n\n", 1)[0].strip().splitlines()
        self.assertCountEqual([line.split(" : ")[-1] for line in grants], [
            "Capacity (local (affirm (p-mind t-word)))",
            "Capacity (local (affirm (p-requires t-intellect)))",
            "Capacity (local (deny (p-suffered t-word t-divine)))",
            "Capacity (local (affirm (p-theotokos t-mary)))",
        ])
        for signature in (
            "capacity-human : Status Capacity question unsettled",
            "capacity-divine : Status Capacity (affirm (p-suffered t-word t-divine)) opposed",
            "capacity-meet : meet unsettled supported ≡ unsettled",
        ):
            self.assertIn(signature, body)

        article = guide.read_text(encoding="utf-8")
        _, marker, section = article.partition("`VerdictMeet.Passion.Capacity`")
        self.assertTrue(marker)
        trial, end, _ = section.partition("```text\n")[2].partition("```")
        self.assertTrue(end)
        lines = trial.splitlines()
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        retained = DOCS["Gregory101"].claims.keys() - {human}
        self.assertEqual(len(retained), 4)
        self.assertEqual(lines[0], "use none")
        self.assertEqual(lines[5:], ["B uses Leo28", f"A ? {human}", f"A ? {divine}",
                                     f"B ? {human}", f"A&B ? {human}"])
        for extra, expected in (([f"A + {human}"], "supported"), ([], "open")):
            session = run(lines[:5] + extra + lines[5:], quiet=True)
            a, b = session.voices["A"], session.voices["B"]
            self.assertEqual(session.context(("A",))[0], ())
            self.assertEqual(set(a.claims), retained | ({human} if extra else set()))
            self.assertEqual([row[3] for row in session.samples[-4:]],
                             [expected, "opposed", "supported", "supported"])
            self.assertEqual(status(compare(a, b)["common"], human), expected)

    def test_gregory_without_either_passion_grant(self):
        source = (ROOT / "agda/KnowledgeOrder.agda").read_text(encoding="utf-8")
        passion = source.partition("module Passion where")[2]
        _, declaration, body = passion.partition("data WithoutPassion : Grant → Set where")
        self.assertTrue(declaration, "missing Passion.WithoutPassion")
        grants = body.split("\n\n", 1)[0].strip().splitlines()
        self.assertCountEqual([line.split(" : ")[-1] for line in grants], [
            "WithoutPassion (local (affirm (p-mind t-word)))",
            "WithoutPassion (local (affirm (p-requires t-intellect)))",
            "WithoutPassion (local (affirm (p-theotokos t-mary)))",
        ])
        self.assertIn("without-human : Status WithoutPassion question unsettled", body)
        self.assertIn("without-divine : Status WithoutPassion "
                      "(affirm (p-suffered t-word t-divine)) unsettled", body)

        article = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")

        def trial(context):
            _, marker, section = article.partition(f"`VerdictMeet.Passion.{context}`")
            self.assertTrue(marker)
            text, end, _ = section.partition("```text\n")[2].partition("```")
            self.assertTrue(end)
            return text.splitlines()

        original = trial("Capacity")
        reduced = trial("WithoutPassion")
        denial = "A - suffered(word,divine)"
        self.assertEqual(original.count(denial), 1)
        self.assertEqual(reduced, [line for line in original if line != denial])
        for lines, divine in ((original, "opposed"), (reduced, "open")):
            session = run(lines, quiet=True)
            self.assertEqual([row[3] for row in session.samples[-4:]],
                             ["open", divine, "supported", "supported"])
            self.assertEqual(compare(session.voices["A"], session.voices["B"])["common"], [])
