"""A private answer can change twice inside a discharged block."""
from pathlib import Path
import unittest

from casaubon.dialogue import Session, close


ROOT = Path(__file__).resolve().parents[1]
TITLE = "theotokos(mary)"
ASK = f"B ? {TITLE}"
ASSENT = f"B + {TITLE}"
DENIAL = f"B - {TITLE}"
TRIAL = [ASK, "A uses 431", "push", ASSENT, ASK, "push", DENIAL, ASK,
         "pop", ASK, "pop", ASK, f"A&B ? {TITLE}", ASSENT, ASK]
REPEAT = [ASK, ASSENT, ASK, "push", DENIAL, ASK, "push", "B uses 681",
          "pop", "pop", ASK, ASSENT, ASK]


def answers(lines):
    session = Session()
    for line in lines:
        session.turn(line)
        if " ? " in line:
            yield session.samples[-1][:4]


class PrivatePathTests(unittest.TestCase):
    def test_other_speaker_preserves_each_verdict(self):
        for start, verdict in [([], "open"), ([ASSENT], "supported"),
                               ([DENIAL], "opposed"), ([ASSENT, DENIAL], "both")]:
            with self.subTest(verdict=verdict):
                before, after = answers([*start, ASK, "A uses 431", f"A - {TITLE}", ASK])
                self.assertEqual(before[3], verdict)
                self.assertEqual(after, before)

    def test_nested_and_permanent(self):
        empty = ((), (), TITLE, "open")
        supported = ((), (TITLE,), TITLE, "supported")
        self.assertEqual(list(answers(TRIAL)), [
            empty, supported, ((), (TITLE, "!" + TITLE), TITLE, "both"),
            supported, empty, (("431",), (), TITLE, "supported"), supported,
        ])
        self.assertEqual(list(answers([ASK, ASSENT, ASK])), [empty, supported])

    def test_prior_and_repeated_title(self):
        for book, size, initial, origin in [
            ("431", 14, "supported", "title"),
            ("Nestorius", 4, "open", None),
        ]:
            with self.subTest(book=book):
                session = Session()
                closures = []
                verdicts = []
                discharges = []
                for line in [f"B uses {book}", *REPEAT]:
                    session.turn(line)
                    if line == "B uses 681":
                        self.assertEqual(session.context(["B"]),
                                         (("681",), {TITLE: "B, turn 3", "!" + TITLE: "B, turn 6"}))
                    if line == "pop":
                        discharges.append(close(*session.context(["B"])))
                    if line == ASK:
                        closures.append(close(*session.context(["B"])))
                        verdicts.append(session.samples[-1][3])
                self.assertEqual(verdicts, [initial, "supported", "both",
                                            "supported", "supported"])
                before, first, conflict, restored, repeated = closures
                self.assertEqual(discharges, [conflict, first])
                self.assertEqual(session.stack, [])
                self.assertEqual(len(before), size)
                if book == "431":
                    birth = before["born(word,mary,human)"]
                    self.assertEqual(before[TITLE].premises, (birth, before["god(word)"]))
                    self.assertEqual(birth.premises, (before["sameperson(child,word)"],
                                                      before["born(child,mary,human)"]))
                else:
                    self.assertEqual(set(before), {"god(word)", "christotokos(mary)",
                                                   "!suffered(word,divine)", "!born(word,mary,divine)"})
                for local in (first, repeated):
                    self.assertEqual(local[TITLE].premises, ())
                expected = set(before) if book == "431" else set(before) | {TITLE}
                self.assertEqual(set(first), expected)
                self.assertEqual(set(conflict), expected | {"!" + TITLE})
                self.assertEqual(restored, first)
                self.assertEqual(set(repeated), expected)
                for sign in set(before) - {TITLE}:
                    self.assertEqual(first[sign], before[sign])
                    self.assertEqual(repeated[sign], before[sign])
                self.assertEqual([c[TITLE].origin.split(" · ")[0] if TITLE in c else None
                                  for c in closures],
                                 [origin, "B, turn 3", "B, turn 3", "B, turn 3", "B, turn 13"])
                self.assertEqual(conflict["!" + TITLE].origin, "B, turn 6")

    def test_fresh_letter_and_minimal_commitment(self):
        empty = ((), (), TITLE, "open")
        for move, result in [("B uses 431", (("431",), (), TITLE, "supported")),
                             (ASSENT, ((), (TITLE,), TITLE, "supported"))]:
            with self.subTest(move=move):
                self.assertEqual(list(answers([ASK, move, ASK])), [empty, result])
                self.assertEqual(list(answers([ASK, ASK])), [empty, empty])

    def test_private_step_conditions_and_grant_boundary(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file())
        proof = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        for namespace, names in [
            ("FactPath", ("commitment", "adoption", "necessary", "back",
                          "forwardStatus", "backwardStatus")),
            ("TitlePath", ("firstBack", "noInclusion", "repeatInclusion", "freshBook")),
        ]:
            _, marker, body = proof.partition(f"module {namespace} where")
            self.assertTrue(marker, namespace)
            body = body.partition("\nmodule ")[0]
            for name in names:
                self.assertIn(f"\n  {name} :", body)
                self.assertIn(f"[{namespace}.{name}](../../agda/Conversation.agda)", article)
        self.assertIn("noInclusion : Inclusion (once B) (letter B) → ⊥", body)
        self.assertIn("repeatInclusion : Inclusion (twice B) (once B)", body)
        self.assertIn("freshBook : Transport (letter B) (Empty B) → ⊥", body)
        self.assertIn(f"```text\n{ASK}\nB uses 431\n{ASK}\n```", article)

    def test_article_and_proof(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file())
        _, namespace, body = module.read_text(encoding="utf-8").partition("module PrivatePath where")
        self.assertTrue(namespace)
        article = guide.read_text(encoding="utf-8")
        for name in ("forward", "backward", "trial", "noReturn"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[PrivatePath.{name}](../../agda/Conversation.agda)", article)
        self.assertIn("```text\n" + "\n".join(TRIAL) + "\n```", article)
        _, namespace, prior = body.partition("module PriorPath where")
        self.assertTrue(namespace, "missing PriorPath theorem declarations")
        prior = prior.partition("\nmodule ")[0]
        self.assertIn("  readyExample : Ready B example", prior)
        for name in ("Ready", "OtherBooks", "necessary", "back", "forwardStatus",
                     "backwardStatus", "inferred", "noLocal", "repeated", "example"):
            self.assertRegex(prior, rf"(?m)^ +{name} :")
            self.assertIn(f"[PriorPath.{name}](../../agda/Conversation.agda)", article)
        self.assertIn("[Attribution.substitute](../../agda/Attribution.agda)", article)
        self.assertIn("```text\n" + "\n".join(["B uses 431", *REPEAT]) + "\n```", article)
