"""Independent signs can survive comparison by different routes."""
import unittest
from pathlib import Path

from casaubon import certify
from casaubon.compare import compare
from casaubon.dialogue import close, run, status
from casaubon.registry import DOCS


ROOT = Path(__file__).resolve().parents[1]
QUESTION = "suffered(word,human)"
MOVES = [f"{who} - {QUESTION}" for who in "AB"]
TRIAL = [
    "use none", "A uses Gregory101", "B uses Leo28", *MOVES,
    *(f"{who} ? {QUESTION}" for who in ("A", "B", "A&B")),
]
CYRIL_TRIAL = ["B uses Cyril12" if line == "B uses Leo28" else line for line in TRIAL]


class SharedEvidenceTests(unittest.TestCase):
    def test_shared_sign_declarations_and_trial(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        body = module.read_text(encoding="utf-8").partition("module VerdictMeet where")[2]
        article = guide.read_text(encoding="utf-8")
        for name in ("shared-sign", "shared-opposite"):
            self.assertTrue(any(line.startswith(f"  {name} :") for line in body.splitlines()), name)
            self.assertIn(f"`VerdictMeet.{name}`", article)

        section = article.partition("### Can both signs survive comparison?")[2]
        trial, end, _ = section.partition("```text\n")[2].partition("```")
        self.assertTrue(end)
        self.assertEqual(trial.splitlines(), TRIAL)

    def test_challenged_intersection_certificate(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        meet = module.read_text(encoding="utf-8").partition("module VerdictMeet where")[2]
        passion = meet.partition("  module Passion where")[2].splitlines()
        section = guide.read_text(encoding="utf-8").partition(
            "### Can both signs survive comparison?"
        )[2].split("\n### ", 1)[0]
        for name, signature in (
            ("CommonChallenge", "Grant → Set"),
            ("only-objection", "∀ {g} → CommonChallenge g → g ≡ local (opposite question)"),
            ("common-opposed", "Status CommonChallenge question opposed"),
            ("challenged-lower", "opposed ⊑ meet both both"),
            ("challenged-strict", "meet both both ⊑ opposed → ⊥"),
        ):
            self.assertIn(f"    {name} : {signature}", passion)
            self.assertIn(f"`VerdictMeet.Passion.{name}`", section)
        self.assertIn("    CommonChallenge g = Challenged Gregory g × Challenged Leo g", passion)

    def test_cyril_shared_direct_event(self):
        gregory = DOCS["Gregory101"].claims.keys()
        cyril = DOCS["Cyril12"].claims.keys()
        self.assertEqual(gregory & cyril, {QUESTION})
        for omitted in ((), MOVES[:1], MOVES[1:], MOVES):
            with self.subTest(omitted=omitted):
                session = run([line for line in CYRIL_TRIAL if line not in omitted], quiet=True)
                a, b = (session.voices[who] for who in "AB")
                self.assertEqual((a.books, b.books), (("Gregory101",), ("Cyril12",)))
                expected = ["supported" if move in omitted else "both" for move in MOVES]
                self.assertEqual([row[3] for row in session.samples[-3:]],
                                 expected + ["supported" if omitted == MOVES else "both"])
                shared = a.claims.keys() & b.claims.keys()
                self.assertEqual(shared, set() if omitted else {"!" + QUESTION})
                books = set(a.books) & set(b.books)
                self.assertEqual(status(close(books, dict.fromkeys(shared, "C")), QUESTION),
                                 "open" if omitted else "opposed")
                expanded = (gregory | a.claims.keys()) & (cyril | b.claims.keys())
                self.assertEqual(expanded, {QUESTION} | shared)
                self.assertEqual(set(compare(a, b)["common"]), expanded)
                self.assertEqual(status(close(local=dict.fromkeys(expanded, "C")), QUESTION),
                                 "supported" if omitted else "both")

    def test_cyril_intersection_certificate_and_guide(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        meet = module.read_text(encoding="utf-8").partition("module VerdictMeet where")[2]
        passion = meet.partition("  module Passion where")[2].splitlines()
        section = guide.read_text(encoding="utf-8").partition(
            "### Can different books grant the same event directly?"
        )[2].split("\n### ", 1)[0]
        for declaration in (
            "CyrilChallenge g = Challenged Gregory g × Challenged Cyril g",
            "cyril-only-objection : ∀ {g} → CyrilChallenge g → g ≡ local (opposite question)",
            "cyril-opposed : Status CyrilChallenge question opposed",
            "gregory-both : Status (Challenged Gregory) question both",
            "cyril-both : Status (Challenged Cyril) question both",
        ):
            self.assertTrue("    " + declaration in passion, declaration)
            self.assertIn(f"`VerdictMeet.Passion.{declaration.split()[0]}`", section)
        trial, end, _ = section.partition("```text\n")[2].partition("```")
        self.assertTrue(end)
        self.assertEqual(trial.splitlines(), CYRIL_TRIAL)

    def test_expanded_cyril_intersection_certificate(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        meet = module.read_text(encoding="utf-8").partition("module VerdictMeet where")[2]
        passion = meet.partition("  module Passion where")[2]
        section = guide.read_text(encoding="utf-8").partition(
            "### Can different books grant the same event directly?"
        )[2].split("\n### ", 1)[0]
        for key, context, count in (("Gregory101", "GregoryClaims", 5),
                                    ("Cyril12", "CyrilClaims", 2)):
            claims = DOCS[key].claims
            self.assertEqual(len(claims), count)
            header = f"    data {context} : Grant → Set where\n"
            _, found, body = passion.partition(header)
            self.assertTrue(found, header)
            signatures = [line.partition(" : ")[2] for line in body.split("\n\n", 1)[0].splitlines()]
            self.assertCountEqual(signatures, [
                f"{context} (local {certify._signed(claim)})" for claim in claims
            ])

        for declaration in (
            "Expanded g = Challenged GregoryClaims g × Challenged CyrilClaims g",
            "only-signs : Inclusion Expanded Example.Extended",
            "both-signs : Inclusion Example.Extended Expanded",
            "expanded-both : Status Expanded question both",
        ):
            self.assertIn("    " + declaration, passion.splitlines())
            self.assertIn(f"`VerdictMeet.Passion.{declaration.split()[0]}`", section)

        # Losing the direct event leaves Cyril's inference intact.
        cross_only = DOCS["Cyril12"].claims.keys() - {QUESTION}
        self.assertEqual(cross_only, {"crucified(word,human)"})
        objection = {"!" + QUESTION}
        b = cross_only | objection
        shared = (DOCS["Gregory101"].claims.keys() | objection) & b
        self.assertEqual(status(close(local=dict.fromkeys(b, "B")), QUESTION), "both")
        self.assertEqual(shared, objection)
        self.assertEqual(status(close(local=dict.fromkeys(shared, "C")), QUESTION), "opposed")

    def test_shared_denial_with_distinct_affirmation_proofs(self):
        def grants(voice):
            return DOCS[voice.books[0]].claims.keys() | voice.claims.keys()

        denial = "!" + QUESTION
        for omit in (None, *MOVES):
            with self.subTest(omit=omit):
                session = run([line for line in TRIAL if line != omit], quiet=True)
                a, b = (session.voices[who] for who in "AB")
                result = compare(a, b)
                expected = ["supported" if move == omit else "both" for move in MOVES]
                self.assertEqual([row[3] for row in session.samples[-3:]],
                                 expected + ["both"])
                self.assertEqual(set(result["common"]),
                                 {QUESTION} if omit else {QUESTION, denial})
                for side, move in zip(("left", "right"), MOVES):
                    self.assertEqual(denial in result[side], move != omit)
                    if move != omit:
                        self.assertTrue(result[side][denial]["origin"].startswith(move[0] + ","))
                common = grants(a) & grants(b)
                self.assertEqual(common, set() if omit else {denial})
                self.assertEqual(status(close(local=dict.fromkeys(common, "C")), QUESTION),
                                 "open" if omit else "opposed")
