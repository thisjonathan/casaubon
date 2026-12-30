"""Which grounds for the Word's suffering can a reader find in §2?"""
import unittest
from itertools import combinations
from unittest.mock import patch

from casaubon import agreement, dialogue, theory
from casaubon.registry import DOCS, ROOT


IDENTITY = "sameperson(child,word)"
CHILD = "suffered(child,human)"
WORD = "suffered(word,human)"
BIRTH = "Cyril II, union and birth"
SUFFERING = "Cyril II, suffering"
SON = "Cyril II, one Son"


class EphesusPassages(unittest.TestCase):
    def setUp(self):
        self.units = {}
        for sign, label in DOCS["431"].claims.items():
            self.units.setdefault(label, set()).add(sign)
        self.partners = {key: set(doc.claims) for key, doc in DOCS.items() if key != "431"}
        self.letter = theory.closure(DOCS["431"].claims)
        stock = set(DOCS["431"].claims).union(*self.partners.values())
        self.requirements = theory.supports(stock).requirements

    def compare(self, extra):
        units = {**self.units, SUFFERING: self.units[SUFFERING] | extra}
        pooled = set().union(*units.values())
        whole = theory.closure(pooled)
        self.assertEqual(whole, self.letter)
        separate = set().union(*(theory.closure(g) for g in units.values()))
        self.assertEqual(whole - separate, set() if extra else {WORD})
        gains = {(key, sign) for key, grants in self.partners.items()
                 for sign in (whole - separate) & theory.closure(grants)}

        # Keep the passage labels until each complete support has been checked.
        grants = {**self.partners, **units, "431": pooled}
        distributed = set()
        proofs = set()
        for sign, supports in self.requirements.items():
            for route in agreement.complex_data(grants, supports)["routes"]:
                witnesses = set(route["witnesses"])
                if "431" not in witnesses:
                    continue
                support = tuple(route["leaves"])
                partners = witnesses.intersection(self.partners)
                if witnesses.isdisjoint(units):
                    distributed.add((sign, support))
                    self.assertFalse(partners, (sign, support))
                if sign == WORD:
                    proofs.update((key, support) for key in partners)
        shared = {key for key, g in self.partners.items() if WORD in theory.closure(pooled & g)}
        self.assertEqual(proofs, {(key, (WORD,)) for key in shared})
        local = dialogue.status(theory.closure(units[SUFFERING]), WORD)
        return local, gains, distributed, shared

    def test_suffering_across_passages(self):
        self.assertEqual(set(self.units), {BIRTH, SUFFERING, "Cyril II, one Son"})
        self.assertIn(IDENTITY, self.units[BIRTH])
        self.assertIn(CHILD, self.units[SUFFERING])
        self.assertIn("theotokos(mary)", theory.closure(self.units[BIRTH]))
        self.assertEqual(len(self.partners), 21)
        self.assertEqual(len(self.letter), 14)
        transfer = {(WORD, (IDENTITY, CHILD))}
        gains = {(key, WORD) for key in ("553", "Cyril12", "Gregory101", "Leo28")}
        self.assertEqual(self.compare(set()), ("open", gains, transfer, set()))
        self.assertEqual(self.compare({IDENTITY}), ("supported", set(), set(), set()))
        self.assertEqual(self.compare({WORD}),
                         ("supported", set(), transfer, {"Cyril12", "Gregory101"}))

    def test_passage_union(self):
        self.assertTrue(hasattr(agreement, "passage_union"))
        report = agreement.passage_union(self.units, self.partners)
        self.assertEqual(report["gained"], {WORD})
        self.assertEqual(report["agreements_gained"],
                         {(key, WORD) for key in ("553", "Cyril12", "Gregory101", "Leo28")})
        self.assertEqual(report["supports_gained"], set())
        self.assertEqual(report["supports_lost"], set())
        expected = {(key, sign, tuple(sorted(route)))
                    for sign, routes in self.requirements.items() for route in routes
                    for key, grants in self.partners.items()
                    if route <= grants and any(route <= unit for unit in self.units.values())}
        self.assertEqual(report["supports_retained"], expected)
        selections = report["selections"]
        self.assertEqual(selections["Nestorius"], {frozenset({BIRTH, SUFFERING})})
        self.assertEqual(selections["451"], {frozenset({BIRTH, SON, SUFFERING})})
        self.assertEqual(selections["Leo28"], {frozenset()})

        for extra, shared in ((IDENTITY, set()), (WORD, {"Cyril12", "Gregory101"})):
            with self.subTest(extra=extra):
                units = {**self.units, SUFFERING: self.units[SUFFERING] | {extra}}
                trial = agreement.passage_union(units, self.partners)
                self.assertFalse(trial["gained"])
                self.assertFalse(trial["agreements_gained"])
                self.assertFalse(trial["supports_gained"] | trial["supports_lost"])
                self.assertEqual(trial["supports_retained"],
                                 expected | {(key, WORD, (WORD,)) for key in shared})

    def test_indispensable_singleton_passages(self):
        self.assertTrue(hasattr(agreement, "passage_union"))
        grants = set(DOCS["431"].claims)
        self.assertEqual(len(grants), 9)
        units = {sign: {sign} for sign in grants}
        with patch.object(theory, "closure", wraps=theory.closure) as close:
            report = agreement.passage_union(units, {"copy": grants})
        self.assertEqual(report["selections"]["copy"], {frozenset(units)})
        self.assertLess(close.call_count, 100)

    def test_new_support_for_an_old_conclusion(self):
        self.assertTrue(hasattr(agreement, "passage_union"))
        units = {"first": {IDENTITY}, "second": {CHILD}, "direct": {WORD}}
        partner = {"reader": {IDENTITY, CHILD, WORD}}
        report = agreement.passage_union(units, partner)
        self.assertFalse(report["agreements_gained"])
        self.assertEqual(report["supports_gained"], {("reader", WORD, (IDENTITY, CHILD))})
        self.assertIn(("reader", WORD, (WORD,)), report["supports_retained"])
        # The two premises already recover the direct event among the common signs.
        self.assertEqual(report["selections"]["reader"], {frozenset({"first", "second"})})

        units["both"] = {IDENTITY, CHILD}
        choices = agreement.passage_union(units, partner)["selections"]["reader"]
        self.assertEqual(choices, {frozenset({"both"}), frozenset({"first", "second"})})

        # A direct affirmation becomes indispensable if the partner lacks the premises.
        partners = {**partner, "event only": {WORD}}
        selections = agreement.passage_union(units, partners)["selections"]
        for key, grants in partners.items():
            target = theory.closure(grants & set().union(*units.values()))
            sufficient = set()
            for size in range(len(units) + 1):
                for names in combinations(units, size):
                    selected = set().union(*(units[name] for name in names))
                    if theory.closure(grants & selected) == target:
                        sufficient.add(frozenset(names))
            expected = {s for s in sufficient if not any(t < s for t in sufficient)}
            self.assertEqual(selections[key], expected, key)
        self.assertEqual(selections["event only"], {frozenset({"direct"})})

    def test_documented_comparison(self):
        study = ROOT / "docs/studies/04-ephesus.md"
        self.assertTrue(study.is_file())
        lines = study.read_text(encoding="utf-8").splitlines()
        for reading, extra in (("H", set()), ("H and I", {IDENTITY}), ("H and P", {WORD})):
            with self.subTest(reading=reading):
                local, gains, _, shared = self.compare(extra)
                names = ", ".join(sorted(shared)) or "None"
                row = f"| {reading} | `{local.upper()}` | {len(gains)} | {names} |"
                self.assertIn(row, lines, f"Missing comparison in the Ephesus study: {row}")
