"""Which arguments become available only across anathemas?"""
import unittest

from casaubon import agreement, theory
from casaubon.registry import DOCS, ROOT


TITLE = "theotokos(mary)"
BIRTH_AND_DIVINITY = ("born(word,mary,human)", "god(word)")
UNION = ("!divided", "!fusion", "union")
CROSS = "crucified(word,human)"


class ConstantinoplePassages(unittest.TestCase):
    def setUp(self):
        self.units = {}
        for sign, label in DOCS["553"].claims.items():
            self.units.setdefault(label, set()).add(sign)
        self.partners = {k: set(d.claims) for k, d in DOCS.items() if k != "553"}
        self.assertEqual((len(self.units), len(self.partners)), (6, 21))

    def changes(self, units, sign):
        pooled = set().union(*units.values())
        supports = theory.supports(pooled).requirements[sign]
        before = agreement.complex_data({**self.partners, **units}, supports)["routes"]
        # Identify the labels only after checking each complete set of premises.
        for route in before:
            route["witnesses"] = {"553" if k in units else k for k in route["witnesses"]}
        after = agreement.complex_data({**self.partners, "553": pooled}, supports)["routes"]
        return agreement.support_changes(before, after)

    def test_union_and_title(self):
        self.assertLessEqual({"union", "!divided"}, self.units["Anathemas 4–5"])
        self.assertIn("!fusion", self.units["Anathemas 7–8"])
        self.assertIn("born(word,mary,human)", self.units["Anathemas 2–3"])
        self.assertEqual(self.units["Anathema 6"], {TITLE})
        self.assertEqual(self.units["Anathema 10"], {CROSS, "god(word)"})
        self.assertEqual(self.partners["Leo28"], {CROSS})
        union_pairs = {(k, "united") for k in ("451", "2014")}
        for keep in (True, False):
            with self.subTest(anathema_6=keep):
                units = {k: g for k, g in self.units.items() if keep or k != "Anathema 6"}
                report = agreement.passage_union(units, self.partners)
                self.assertEqual(report["gained"], {"united"} if keep else {"united", TITLE})
                titles = set() if keep else {"431", "451", "681", "1994", "Gregory101"}
                self.assertEqual(report["agreements_gained"],
                                 union_pairs | {(k, TITLE) for k in titles})
                self.assertEqual(self.changes(units, "united"), {
                    (k, "553"): dict(gained=[UNION], lost=[], retained=[])
                    for k in ("451", "2014")})
                self.assertEqual(self.changes(units, TITLE), {
                    ("1994", "553"): dict(gained=[BIRTH_AND_DIVINITY], lost=[],
                                          retained=[(TITLE,)] if keep else [])})
                self.assertEqual(report["supports_gained"],
                                 {(k, sign, UNION) for k, sign in union_pairs}
                                 | {("1994", TITLE, BIRTH_AND_DIVINITY)})
                self.assertFalse(report["supports_lost"])
                self.assertEqual(("1994", TITLE, (TITLE,)) in report["supports_retained"], keep)
                leo = {row for row in report["supports_retained"] if row[0] == "Leo28"}
                self.assertEqual(leo, {("Leo28", sign, (CROSS,))
                                       for sign in (CROSS, "suffered(word,human)")})

    def test_union_in_7_8(self):
        study = ROOT / "docs/studies/06-one-nature.md"
        self.assertTrue(study.is_file())
        lines = study.read_text(encoding="utf-8").splitlines()
        label = "Anathemas 7–8"
        shared = {(k, "united", UNION) for k in ("451", "2014")}
        for extra, sufficient in [((), False), (("!divided",), False),
                                  (("!divided", "union"), True)]:
            with self.subTest(extra=extra):
                grants = self.units[label].union(extra)
                units = {**self.units, label: grants}
                self.assertEqual(set().union(*units.values()), set(DOCS["553"].claims))
                signs = theory.closure(grants)
                self.assertEqual("united" in signs, sufficient)
                self.assertNotIn("!united", signs)
                report = agreement.passage_union(units, self.partners)
                self.assertEqual(report["gained"], set() if sufficient else {"united"})
                self.assertEqual(report["supports_gained"],
                                 {("1994", TITLE, BIRTH_AND_DIVINITY)}
                                 | (set() if sufficient else shared))
                self.assertFalse(report["supports_lost"])
                local = agreement.passage_union({label: grants}, self.partners)
                proofs = {row for row in local["supports_retained"] if row[1] == "united"}
                self.assertEqual(proofs, shared if sufficient else set())
                additions = ", ".join(f"`{p}`" for p in extra) or "None"
                answer = "SUPPORTED" if "united" in signs else "OPEN"
                partners = ", ".join(sorted(k for k, _, _ in proofs)) or "None"
                row = f"| {additions} | {answer} | {partners} |"
                self.assertTrue(row in lines, f"Missing union comparison: {row}")

    def test_title_comparison_in_study(self):
        study = ROOT / "docs/studies/06-one-nature.md"
        self.assertTrue(study.is_file())
        lines = study.read_text(encoding="utf-8").splitlines()
        for label in ("All six", "Without 6"):
            units = self.units.copy()
            if label == "Without 6":
                del units["Anathema 6"]
            report = agreement.passage_union(units, self.partners)
            agreements = sorted(k for k, sign in report["agreements_gained"] if sign == TITLE)
            proofs = sorted(k for k, sign, _ in report["supports_gained"] if sign == TITLE)
            row = f"| {label} | {', '.join(agreements) or 'None'} | {', '.join(proofs)} |"
            self.assertTrue(row in lines, f"Missing title comparison: {row}")
