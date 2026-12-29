"""Replay the two records of Anathema XII under the same intervention."""
import unittest

from casaubon import dialogue, theory
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT


K = "crucified(word,human)"
P = "suffered(word,human)"
IDENTITY = "sameperson(child,word)"
CHILD = "suffered(child,human)"


class SamePolicy(unittest.TestCase):
    def test_article_trials(self):
        article = ROOT / "docs/research/alternative-grants.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "## Can the editor still omit suffering?")[2].partition("\n## ")[0]
        blocks = [part.partition("```")[0].splitlines()
                  for part in section.split("```text\n")[1:]]
        self.assertEqual(len(blocks), 2)
        full, short = blocks
        self.assertEqual(full, [f"A + {P}", f"A + {K}", f"A ? {P}"])
        self.assertEqual(short, full[1:])
        self.assertTrue({IDENTITY, CHILD} <= DOCS["431"].claims.keys())
        for sign in (IDENTITY, CHILD):
            self.assertIn(f"`A + {sign}`", section)
        for lines, grants, after in ((full, {K, P}, "supported"), (short, {K}, "open")):
            bracketed = [s for s in lines if s != f"A + {K}"]
            remaining = grants - {K}
            for trial, expected, verdict in (
                (lines, grants, "supported"),
                (lines[:-1] + [f"A - {P}", lines[-1]], grants | {"!" + P}, "both"),
                (bracketed, remaining, after),
                (bracketed[:-1] + [f"A + {IDENTITY}", f"A + {CHILD}", lines[-1]],
                 remaining | {IDENTITY, CHILD}, "supported"),
                (bracketed[:-1] + [f"A + {CHILD}", lines[-1]], remaining | {CHILD}, after),
            ):
                with self.subTest(trial=trial):
                    row = dialogue.trace_judgments(trial)[-1]
                    self.assertEqual(row.answer.documents, ())
                    self.assertEqual(set(row.answer.assumptions), expected)
                    self.assertEqual(row.answer.query, P)
                    self.assertEqual(row.answer.verdict, verdict)
                    self.assertEqual(row.move.reply[0].split()[0], verdict.upper())

    def test_commuting_deletions(self):
        full = set(DOCS["Cyril12"].claims)
        self.assertEqual(full, {K, P})
        self.assertEqual(set(DOCS["Leo28"].claims), {K})
        self.assertEqual(set(dialogue.close(["Leo28"])), full)
        self.assertEqual(set(dialogue.close(["Cyril12"])), full)

        def shorten(record):
            return record - {P}

        # Independent calculation on this fragment, with two routes to P.
        def consequences(record):
            return record | ({P} if K in record or {IDENTITY, CHILD} <= record else set())

        for intervene, neutral in ((lambda x: x | {"!" + P}, True),
                                   (lambda x: (x - {K}) | {IDENTITY, CHILD}, True),
                                   (lambda x: (x - {K}) | {CHILD}, False),
                                   (lambda x: x - {K}, False)):
            changed = intervene(full)
            edited = intervene(shorten(full))
            self.assertEqual(edited, shorten(changed))
            for record in (full, shorten(full), changed, edited):
                self.assertEqual(theory.closure(record), consequences(record))
            self.assertEqual(theory.closure(changed) == theory.closure(edited), neutral)

        # Rechecking redundancy preserves closure but breaks commutation.
        def compress(record):
            return shorten(record) if K in record else record

        self.assertEqual(compress(full) - {K}, set())
        self.assertEqual(compress(full - {K}), {P})
        for record in (full, full - {K}):
            self.assertEqual(theory.closure(compress(record)), theory.closure(record))

        without_cross = {name: r for name, r in RULES.items() if name != "cross"}
        self.assertEqual(theory.closure(full, without_cross), full)
        self.assertEqual(theory.closure(shorten(full), without_cross), {K})
