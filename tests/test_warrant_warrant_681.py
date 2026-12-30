"""What can the Exposition leave implicit when compared with other witnesses?"""
import unittest

from casaubon.corpus import Rule
from casaubon.registry import DOCS, ROOT
from casaubon.supports import single_grant_comparisons
from casaubon.theory import closure


DIVINITY = "god(word)"
TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"


class ExpositionOmissions(unittest.TestCase):
    def test_registered_withdrawals_and_hypothetical_birth(self):
        partners = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
        grants = partners.pop("681")
        self.assertEqual((len(grants), len(closure(grants)), len(partners)), (10, 18, 21))
        rows = single_grant_comparisons(grants, partners)["withdrawals"]
        self.assertEqual(set(rows), grants)
        self.assertFalse(any(row["recoverable"] for row in rows.values()))

        divine = {"325", "381", "431", "Nestorius", "1994", "451", "553"}
        for measure in ("separate", "common"):
            self.assertEqual(rows[DIVINITY][measure], {k: {DIVINITY} for k in divine})
            self.assertEqual({g for g in grants if len(rows[g][measure]) >= 7}, {DIVINITY})

        direct = {"1994", "553", "Gregory101"}
        inferred = {"431", "451"}
        self.assertEqual(rows[TITLE]["separate"], {k: {TITLE} for k in direct | inferred})
        self.assertEqual(rows[TITLE]["common"], {k: {TITLE} for k in direct})
        for key in inferred:
            self.assertNotIn(TITLE, partners[key])
            self.assertIn(TITLE, closure(partners[key]))

        self.assertNotIn(BIRTH, closure(grants))
        wider = grants | {BIRTH}
        implicit = wider - {TITLE}
        self.assertEqual(closure(implicit), closure(wider))
        trial = single_grant_comparisons(wider, partners)["withdrawals"][TITLE]
        self.assertTrue(trial["recoverable"])
        self.assertEqual(trial["separate"], {})
        self.assertEqual(trial["common"], {"Gregory101": {TITLE}})
        for key in ("553", "1994"):
            self.assertIn(TITLE, closure(implicit & partners[key]))

        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        lines = study.read_text(encoding="utf-8").splitlines()
        for label, grant, row in (("Registered", DIVINITY, rows[DIVINITY]),
                                  ("Registered", TITLE, rows[TITLE]),
                                  ("Hypothetical human birth", TITLE, trial)):
            self.assertIn(f"| {label} | `{grant}` | {len(row['separate'])} | "
                          f"{len(row['common'])} |", lines)

    def test_supplied_rules_and_one_shot_inputs(self):
        rules = {"deny": Rule(("p",), "!q", "trial")}
        report = single_grant_comparisons(iter(["p"]), {"other": iter(["p", "q"])}, rules)
        for measure in ("separate", "common"):
            self.assertEqual(report[measure], {"other": {"p", "!q"}})
            self.assertEqual(report["withdrawals"]["p"][measure], report[measure])
        rules["cycle"] = Rule(("!q",), "p", "trial")
        with self.assertRaisesRegex(ValueError, "cycle"):
            single_grant_comparisons([], {}, rules)
