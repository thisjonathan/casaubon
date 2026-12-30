"""Single withdrawals from the Definition and a redundant birth premise."""
import unittest

from casaubon import supports
from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import status
from casaubon.theory import closure


CHILD = "born(child,mary,human)"
WORD = "born(word,mary,human)"
TITLE = "theotokos(mary)"
SUBJECT = "count(subjects,one)"
NATURE = "count(natures,two)"
GRANTS = frozenset(DOCS["451"].claims)
PARTNERS = {k: frozenset(d.claims) for k, d in DOCS.items() if k != "451"}


class ChalcedonComparisons(unittest.TestCase):
    def report(self, grants, partners):
        compare = getattr(supports, "single_grant_comparisons", None)
        self.assertTrue(callable(compare), "missing single_grant_comparisons")
        return compare(grants, partners)

    def test_registered_withdrawals(self):
        report = self.report(GRANTS, PARTNERS)
        self.assertEqual(len(PARTNERS), 21)
        self.assertTrue(GRANTS.isdisjoint(r.conclusion for r in RULES.values()))
        self.assertEqual(set(report["separate"]), set(PARTNERS))
        self.assertEqual(set(report["common"]), set(PARTNERS))
        self.assertEqual([sum(map(len, report[k].values()))
                          for k in ("separate", "common")], [67, 61])
        # Partner counts, then signed incidences, each separate then common.
        expected = {
            "!changed": (2, 2, 2, 2),
            "!divided": (2, 2, 4, 4),
            "!fusion": (3, 3, 5, 5),
            "!separated": (2, 2, 2, 2),
            "!suffered(word,divine)": (3, 3, 3, 3),
            "assumed(word,human)": (0, 0, 0, 0),
            CHILD: (5, 1, 9, 3),
            NATURE: (2, 2, 6, 6),
            SUBJECT: (5, 5, 15, 15),
            "god(word)": (8, 7, 12, 8),
            "mind(word)": (4, 4, 4, 4),
            "sameessence(word,father)": (4, 4, 4, 4),
            "sameperson(child,word)": (5, 2, 10, 4),
            "union": (6, 6, 8, 8),
        }
        rows = report["withdrawals"]
        self.assertEqual(set(rows), GRANTS)
        self.assertEqual(set(rows), set(expected))
        for grant, row in rows.items():
            with self.subTest(grant=grant):
                self.assertFalse(row["recoverable"])
                self.assertIn(grant, row["lost"])
                a, b = row["separate"], row["common"]
                self.assertEqual((len(a), len(b), sum(map(len, a.values())),
                                  sum(map(len, b.values()))), expected[grant])
        self.assertEqual(rows[CHILD]["separate"], {
            "431": {CHILD, WORD, TITLE}, "1994": {WORD, TITLE},
            "553": {WORD, TITLE}, "681": {TITLE}, "Gregory101": {TITLE},
        })
        self.assertEqual(rows[CHILD]["common"], {"431": {CHILD, WORD, TITLE}})
        for mode in ("separate", "common"):
            for signs in rows[SUBJECT][mode].values():
                self.assertEqual(signs, {SUBJECT, "!count(subjects,two)",
                                         "!count(subjects,three)"})

    def test_redundant_word_birth(self):
        partners = {k: PARTNERS[k] for k in ("1994", "431")}
        original = self.report(GRANTS, partners)
        trial = self.report(GRANTS | {WORD}, partners)
        row = trial["withdrawals"][WORD]
        self.assertTrue(row["recoverable"])
        self.assertEqual(row["lost"], set())
        self.assertEqual(row["separate"], {})
        self.assertEqual(trial["separate"], original["separate"])
        self.assertEqual(row["common"], {"1994": {WORD, TITLE}})
        self.assertEqual(trial["common"]["431"], original["common"]["431"])
        self.assertTrue({WORD, TITLE} <= original["common"]["431"])
        self.assertTrue({WORD, TITLE}.isdisjoint(original["common"]["1994"]))
        self.assertTrue({WORD, TITLE} <= trial["common"]["1994"])

    def test_counts_alone(self):
        known = closure({SUBJECT, NATURE})
        for query in ("count(subjects,two)", "count(natures,one)"):
            self.assertEqual(status(known, query), "opposed")
        for query in ("union", "united", "fusion", "changed", "divided", "separated"):
            self.assertEqual(status(known, query), "open")
