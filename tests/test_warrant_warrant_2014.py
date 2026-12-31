"""Which omissions change Cairo’s own answer or its agreements?"""
import unittest

from casaubon.dialogue import status
from casaubon.registry import DOCS, ROOT
from casaubon.supports import single_grant_comparisons
from casaubon.theory import closure, supports


PERSONAL = "count(personalwills,one)"
NATURAL = "count(naturalwills,two)"
SUBJECT = "count(subjects,one)"


class CairoOmissions(unittest.TestCase):
    def test_personal_answer_and_shared_signs(self):
        partners = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
        grants = partners.pop("2014")
        full = closure(grants)
        self.assertEqual((len(grants), len(full), len(partners)), (8, 17, 21))
        stock = grants.union(*partners.values())
        self.assertEqual(len(stock), 46)
        self.assertEqual(status(full, PERSONAL), "supported")
        self.assertEqual(status(full, NATURAL), "supported")
        requirements = supports(stock).requirements
        for sign in full:
            self.assertEqual(len(requirements[sign]), 1, sign)

        comparison = single_grant_comparisons(grants, partners)
        self.assertEqual(comparison["separate"], comparison["common"])
        rows = comparison["withdrawals"]
        self.assertEqual(set(rows), grants)
        for grant, row in rows.items():
            with self.subTest(grant=grant):
                remaining = closure(grants - {grant})
                self.assertFalse(row["recoverable"])
                self.assertNotIn(grant, remaining)
                self.assertEqual(row["separate"], row["common"])
                self.assertEqual(status(remaining, PERSONAL),
                                 "open" if grant == PERSONAL else "supported")
                self.assertEqual(status(remaining, NATURAL),
                                 "open" if grant == NATURAL else "supported")
                self.assertEqual(status(remaining, "count(naturalwills,one)"),
                                 "open" if grant == NATURAL else "opposed")

        five = {"431", "451", "553", "681", "1994"}
        union = rows["union"]["separate"]
        subject = rows[SUBJECT]["separate"]
        self.assertEqual(union, {
            key: {"union", "united"} if key in {"451", "553"} else {"union"}
            for key in five | {"Vincent14"}
        })
        subject_signs = {SUBJECT, "!count(subjects,two)", "!count(subjects,three)"}
        self.assertEqual(subject, {key: subject_signs for key in five})
        self.assertEqual(rows[PERSONAL]["separate"], {})
        self.assertEqual({g for g in grants if len(rows[g]["separate"]) >= 5},
                         {"union", SUBJECT})
        self.assertEqual(sum(map(len, union.values())), 8)
        self.assertEqual(sum(map(len, subject.values())), 15)
        self.assertEqual(comparison["common"]["Vincent14"], {"union", "!fusion"})

        partners["Vincent14"] -= {"union"}
        trial = single_grant_comparisons(grants, partners)
        self.assertEqual(trial["common"]["Vincent14"], {"!fusion"})
        losses = trial["withdrawals"]
        for method in ("separate", "common"):
            self.assertEqual(set(losses["union"][method]), five)
            self.assertEqual(losses[SUBJECT][method], subject)

        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        prose = " ".join(study.read_text(encoding="utf-8").split())
        self.assertIn(f"Withholding union changes {len(union)} comparisons but costs "
                      f"only {sum(map(len, union.values()))} shared signs", prose)
