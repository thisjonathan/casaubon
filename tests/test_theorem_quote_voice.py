"""Can a pooled query detect a reporter's new commitment?"""
import unittest
from pathlib import Path

from casaubon.dialogue import Session, close


ROOT = Path(__file__).resolve().parents[1]
P = "priorabsence(word)"
N = "!" + P


class QuoteVoiceTests(unittest.TestCase):
    def test_report_or_commit(self):
        for supplier, move, expected in [
            ("+", "~", ("both", "opposed")),
            ("+", "+", ("both", "both")),
            ("~", "~", ("opposed", "opposed")),
            ("~", "+", ("both", "both")),
        ]:
            with self.subTest(supplier=supplier, move=move):
                session = Session()
                session.turn(f"B {supplier} {P}")
                session.turn(f"A - {P}")
                reply = session.turn(f"A {move} {P}")
                if move == "~":
                    self.assertEqual(reply, [f"REPORTED  {P}  (no commitment)"])
                a = {N} if move == "~" else {N, P}
                b = {P} if supplier == "+" else set()
                for people, grants in [(("A",), a), (("B",), b), (("A", "B"), a | b)]:
                    self.assertEqual(set(close(*session.context(people))), grants)
                answers = []
                for name in ("A&B", "A"):
                    session.turn(f"{name} ? {P}")
                    answers.append(session.samples[-1][3])
                self.assertEqual(tuple(answers), expected)

    def test_document_backed_prior_absence(self):
        pools = []
        for move, private in [("~", "opposed"), ("+", "both")]:
            session = Session()
            session.turn("B uses Arius")
            session.turn("A uses 325")
            docs, local = session.context(("A", "B"))
            self.assertEqual(set(docs), {"Arius", "325"})
            self.assertEqual(local, {})
            self.assertEqual(close(*session.context(("B",)))[P].origin,
                             "Arius · Church History I.4, close of letter")
            session.turn(f"A {move} {P}")
            session.turn(f"A&B ? {P}")
            self.assertEqual(session.samples[-1][3], "both")
            pools.append(set(close(*session.context(("A", "B")))))
            session.turn(f"A ? {P}")
            self.assertEqual(session.samples[-1][:4],
                             (("325",), () if move == "~" else (P,), P, private))
            shared = (close(*session.context(("A",))).keys()
                      & close(*session.context(("B",))).keys())
            self.assertEqual(P in shared, move == "+")
        self.assertEqual(pools[0], pools[1])
        self.assertEqual(len(pools[0]), 7)
        self.assertEqual(pools[0], {P, N, "begotten(word,father)", "beforeages(word)",
                                    "!created(word)", "sameessence(word,father)", "god(word)"})

    def test_article_and_proof(self):
        module = ROOT / "agda/Attribution.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        imports = ROOT / "agda/All.agda"
        for path in (module, guide, imports):
            self.assertTrue(path.is_file(), path)
        self.assertIn("import Attribution", imports.read_text(encoding="utf-8").splitlines())
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("  sameVerdict :", source)
        self.assertIn("[RepeatedGrant.sameVerdict](../../agda/Attribution.agda)", article)
        self.assertIn("module PriorAbsence where", source.splitlines())
        self.assertIn("  separation :", source.splitlines())
        self.assertIn("[PriorAbsence.separation](../../agda/Attribution.agda)", article)
        self.assertIn(f"B + {P}\nA - {P}\nA ~ {P}\nA&B ? {P}\nA ? {P}\n", article)
        self.assertIn("module Documentary where", source.splitlines())
        self.assertIn("  documentarySeparation :", source.splitlines())
        self.assertIn("[Documentary.documentarySeparation](../../agda/Attribution.agda)", article)
        self.assertIn(f"B uses Arius\nA uses 325\nA ~ {P}\nA&B ? {P}\nA ? {P}\n", article)
