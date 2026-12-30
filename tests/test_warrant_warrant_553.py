"""Which grounds for Mary's title survive the omission of Anathema 6?"""
import unittest

from casaubon.dialogue import elaborate, status
from casaubon.registry import DOCS, ROOT
from casaubon.supports import single_grant_comparisons
from casaubon.theory import closure


TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"
DIVINITY = "god(word)"


class ConstantinopleOmissions(unittest.TestCase):
    def test_title_and_shared_grounds(self):
        grants = set(DOCS["553"].claims)
        partners = {k: set(d.claims) for k, d in DOCS.items() if k != "553"}
        self.assertEqual((len(grants), len(partners)), (15, 21))
        full = closure(grants)
        self.assertEqual({g for g in grants if closure(grants - {g}) == full}, {TITLE})

        losses = single_grant_comparisons(grants, partners)["withdrawals"][TITLE]
        self.assertEqual(losses["separate"], {})
        self.assertEqual(losses["common"], {"Gregory101": {TITLE}, "681": {TITLE}})

        shared = (grants - {TITLE}) & partners["1994"]
        self.assertLessEqual({BIRTH, DIVINITY}, shared)
        self.assertIn(TITLE, closure(shared))
        for premise in (BIRTH, DIVINITY):
            self.assertNotIn(TITLE, closure(shared - {premise}))

        study = ROOT / "docs/studies/06-one-nature.md"
        self.assertTrue(study.is_file())
        lines = study.read_text(encoding="utf-8").splitlines()
        for key, other in partners.items():
            if TITLE in other:
                common = (grants - {TITLE}) & other
                cells = ["Yes" if p in common else "No" for p in (BIRTH, DIVINITY)]
                verdict = status(closure(common), TITLE).upper()
                row = f"| {key} | {cells[0]} | {cells[1]} | {verdict} |"
                self.assertTrue(row in lines, f"Missing comparison after omission: {row}")

    def test_fusion_denial_is_not_recoverable(self):
        grants = set(DOCS["553"].claims)
        questions = [elaborate("one nature", {"nature": sense})
                     for sense in ("union", "fusion", "number")]
        for omitted, expected in [(set(), ["supported", "opposed", "opposed"]),
                                  ({"!fusion"}, ["open", "open", "opposed"])]:
            known = closure(grants - omitted)
            self.assertEqual([status(known, q) for q in questions], expected)
