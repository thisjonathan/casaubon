"""Can a pooled query detect a reporter's new commitment?"""
import unittest
from pathlib import Path

from casaubon.dialogue import Session, close


ROOT = Path(__file__).resolve().parents[1]
P = "priorabsence(word)"
N = "!" + P
TITLE = "theotokos(mary)"
WORD_BIRTH = "born(word,mary,human)"
GAMMA3 = ("A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)")


class QuoteVoiceTests(unittest.TestCase):
    def test_grant_and_private_transport(self):
        module = ROOT / "agda/Attribution.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        for name, lemmas in [
            ("ReturnConditions", ("grantEquivalence", "privateEquivalence")),
            ("Documentary", ("noPrivateBackward",)),
            ("Distributed", ("noPrivateBackward", "noReverseInclusion", "replaceCommitment")),
            ("WithoutIdentity", ("noBackward",)),
        ]:
            body = source.partition(f"module {name} ")[2].partition("\nmodule ")[0]
            for lemma in lemmas:
                self.assertIn(f"  {lemma} :", body, name)
                self.assertIn(f"[{name}.{lemma}](../../agda/Attribution.agda)", article)

    def test_local_supplier_and_private_proof_are_independent(self):
        for setup, local_supplier, private_proof in [
            ((f"B + {P}", "A uses 325"), True, False),
            (("B uses 325", "A uses Arius"), False, True),
            (("B uses Arius", "A uses 325"), False, False),
        ]:
            for move in ("~", "+"):
                with self.subTest(setup=setup, move=move):
                    session = Session()
                    for line in setup:
                        session.turn(line)
                    pool = ("A", "B")
                    docs, grants = session.context(pool)
                    self.assertEqual(P in grants, local_supplier)
                    initial = set(close(docs, grants))
                    private = set(close(*session.context(("A",))))
                    self.assertEqual(P in private, private_proof)
                    session.turn(f"A {move} {P}")
                    self.assertEqual(set(close(*session.context(pool))), initial)
                    self.assertEqual(set(close(*session.context(("A",)))),
                                     private if move == "~" else private | {P})
                    session.turn(f"A&B ? {P}")
                    self.assertEqual(session.samples[-1][3], "both")
                    session.turn(f"A ? {P}")
                    expected = "supported" if private_proof else (
                        "opposed" if move == "~" else "both")
                    self.assertEqual(session.samples[-1][3], expected)

    def test_prior_derivation_same_verdict(self):
        module = ROOT / "agda/Attribution.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        prior = source.partition("module PriorDerivation ")[2].partition("\nmodule ")[0]
        self.assertIn("  sameVerdict : Derive (Pool Γ) p →", prior)
        self.assertIn("[PriorDerivation.sameVerdict](../../agda/Attribution.agda)", article)
        repeated = source.partition("module RepeatedGrant ")[2].partition("\nmodule ")[0]
        self.assertIn("  sameVerdict :", repeated)
        for witness in ("Documentary.letterVerdict", "Distributed.titleVerdict",
                        "Distributed.titleAfterBirth"):
            self.assertIn(f"[{witness}](../../agda/Attribution.agda)", article)

        extra = (("beforeages(word)", "supported"), ("created(word)", "opposed"),
                 (TITLE, "open"))
        self.assertIn("\n".join(f"A&B ? {q}" for q, _ in extra), article)

        for setup, claim, private, joint, control, missing in [
            (("B uses Arius", "A uses 325"), P, "opposed", "both",
             (f"B ~ {P}", "A uses 325"), "opposed"),
            (GAMMA3, TITLE, "open", "supported", GAMMA3[:-1], "open"),
        ]:
            for lines, expected in [(setup, joint), (control, missing)]:
                with self.subTest(lines=lines):
                    pools = []
                    for move in ("~", "+"):
                        session = Session()
                        trial = (*lines, f"A {move} {claim}", f"A&B ? {claim}", f"A ? {claim}")
                        if lines == setup:
                            self.assertIn("\n".join(trial), article)
                        for line in trial:
                            session.turn(line)
                        pools.append(set(close(*session.context(("A", "B")))))
                        self.assertEqual([row[3] for row in session.samples[-2:]],
                                         [expected, private] if move == "~" else [joint, joint])
                        if lines == setup and claim == P:
                            for question, verdict in extra:
                                session.turn(f"A&B ? {question}")
                                self.assertEqual(session.samples[-1][3], verdict)
                    if lines == setup:
                        self.assertEqual(pools[0], pools[1])
                    else:
                        self.assertNotIn(claim, pools[0])
                        self.assertEqual(pools[1], pools[0] | {claim})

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
            initial = set(close(docs, local))
            self.assertEqual(close(*session.context(("B",)))[P].origin,
                             "Arius · Church History I.4, close of letter")
            session.turn(f"A {move} {P}")
            session.turn(f"A&B ? {P}")
            self.assertEqual(session.samples[-1][3], "both")
            pool = close(*session.context(("A", "B")))
            self.assertEqual(pool[P].origin, "Arius · Church History I.4, close of letter")
            pools.append(set(pool))
            self.assertEqual(pools[-1], initial)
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

    def test_distributed_title_and_birth(self):
        expected = {"born(child,mary,human)", "god(word)", "sameperson(child,word)",
                    WORD_BIRTH, TITLE}
        for claim in (TITLE, WORD_BIRTH):
            for move in ("~", "+"):
                with self.subTest(claim=claim, move=move):
                    session = Session()
                    for line in GAMMA3:
                        session.turn(line)
                    docs, local = session.context(("A", "B"))
                    self.assertEqual(docs, ())
                    self.assertEqual(set(local), expected - {WORD_BIRTH, TITLE})
                    self.assertEqual(set(close(docs, local)), expected)
                    session.turn(f"A {move} {claim}")
                    pool = close(*session.context(("A", "B")))
                    self.assertEqual(set(pool), expected)
                    session.turn(f"A&B ? {TITLE}")
                    self.assertEqual(session.samples[-1][3], "supported")
                    session.turn(f"A ? {TITLE}")
                    direct = move == "+" and claim == TITLE
                    self.assertEqual(session.samples[-1][3], "supported" if direct else "open")
                    session.turn(f"B ? {TITLE}")
                    self.assertEqual(session.samples[-1][3], "open")
                    if direct:
                        self.assertEqual(pool[TITLE].origin, "A, turn 4")
                    else:
                        self.assertTrue(pool[TITLE].origin.startswith("title · "))
                        birth, deity = pool[TITLE].premises
                        self.assertEqual((birth.claim, deity.claim), (WORD_BIRTH, "god(word)"))
                        if move == "+":
                            self.assertEqual(birth.origin, "A, turn 4")
                            self.assertEqual(birth.premises, ())
                        else:
                            self.assertTrue(birth.origin.startswith("birth · "))

    def test_without_prior_derivation(self):
        for setup, claim, before, after in [
            ((f"B ~ {P}", "A uses 325"), P, "opposed", "both"),
            (("B uses none", "A uses 325"), P, "opposed", "both"),
            (GAMMA3[:-1], TITLE, "open", "supported"),
        ]:
            pools = []
            for move, expected in [("~", before), ("+", after)]:
                with self.subTest(setup=setup, claim=claim, move=move):
                    session = Session()
                    for line in setup:
                        session.turn(line)
                    session.turn(f"A {move} {claim}")
                    session.turn(f"A&B ? {claim}")
                    self.assertEqual(session.samples[-1][3], expected)
                    pools.append(set(close(*session.context(("A", "B")))))
            self.assertNotIn(claim, pools[0])
            self.assertEqual(pools[1], pools[0] | {claim})
            if claim == TITLE:
                self.assertEqual(pools[0], {"born(child,mary,human)", "god(word)"})
                self.assertNotIn(WORD_BIRTH, pools[1])

    def test_substitution_at_local_leaves(self):
        guide = ROOT / "docs/laws/Conversation.md"
        self.assertTrue(guide.is_file(), guide)
        article = guide.read_text(encoding="utf-8")
        section = article.partition("[PriorDerivation.equivalence]")[2].partition("\n## ")[0]
        prose = " ".join(section.split())
        self.assertNotIn("a proof tree can use the new grant many times", prose)
        self.assertIn("at every local leaf that uses the new grant", prose)
        self.assertIn("Under `rule-title`, A’s new birth leaf expands to `rule-birth`", prose)

    def test_prior_derivability_law(self):
        module = ROOT / "agda/Attribution.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        source = module.read_text(encoding="utf-8")
        article = guide.read_text(encoding="utf-8")
        for theorem in ("PriorDerivation.equivalence", "PriorDerivation.necessary",
                        "PriorDerivation.backward", "PriorDerivation.forwardStatus",
                        "PriorDerivation.backwardStatus", "Documentary.backward",
                        "Documentary.replaceCommitment", "WithoutLetter.noBackward",
                        "Distributed.collapse", "Distributed.nested"):
            name, lemma = theorem.split(".")
            with self.subTest(theorem=theorem):
                _, marker, body = source.partition(f"module {name} ")
                self.assertTrue(marker, name)
                self.assertIn(f"  {lemma} :", body.partition("\nmodule ")[0])
                self.assertIn(f"[{theorem}](../../agda/Attribution.agda)", article)
        documentary = source.partition("module Documentary where")[2].partition("\nmodule ")[0]
        self.assertIn("  backward : Transport (Pool accepted) (Pool quoted)", documentary)
        self.assertIn("  noReverseInclusion : Inclusion (Pool accepted) (Pool quoted) → ⊥",
                      documentary)
        self.assertIn("`B uses none`", article)
        trial = (*GAMMA3, f"A ~ {TITLE}", f"A&B ? {TITLE}", f"A ? {TITLE}")
        self.assertIn("\n".join(trial), article)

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
