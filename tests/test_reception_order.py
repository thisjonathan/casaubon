"""Private readings of the quotations in Maxentius and a substitute."""
from fractions import Fraction
from pathlib import Path
import unittest

from casaubon import dialogue, theory
from casaubon.corpus import DOCS


P = "suffered(word,human)"
K = "crucified(word,human)"
D = "suffered(word,divine)"
NO_D = "!" + D
V = frozenset(DOCS["Leo28"].claims)
XII = frozenset(DOCS["Cyril12"].claims)
# Private annotations. Only the continuing reading excludes a divine Passion.
CAPACITY = frozenset({"human capacity", "impassible at outset"})
IV = CAPACITY | {NO_D}

READINGS = {
    "IV": {"continuing": IV, "outset": CAPACITY},
    "V": {"attribution": V, "report": frozenset(), "exclusive": V | {NO_D}},
    "XII": {"silent": XII, "exclusive": XII | {NO_D}, "also divine": XII | {D}},
}


def survivors(first, candidates):
    """A second reading needs one compatible first reading."""
    return {name for name, grants in candidates.items()
            if any(not dialogue.clashes(theory.closure(a) | theory.closure(grants))
                   for a in first)}


def row(label, first, target, candidates):
    common = theory.closure(first & target)
    kept = survivors([first], candidates)
    excluded = len(candidates) - len(kept)
    score = f"{excluded}/{len(candidates)}" if kept else "conflict"
    names = ", ".join(name for name in candidates if name in kept) or "none"
    return f"| {label} | {len(common)} | {names} | {score} |"


class ReceptionOrderTests(unittest.TestCase):
    def test_published_comparisons(self):
        study = Path(__file__).resolve().parents[1] / "docs/history/reception.md"
        section = study.read_text(encoding="utf-8").split("## Why this passage")[1]
        rows = [row(label, first, target, READINGS[key]) for label, first, target, key in (
            ("IV continuing → XII", IV, XII, "XII"),
            ("XII silent → IV", XII, IV, "IV"),
            ("V attribution → XII", V, XII, "XII"),
            ("XII silent → V", XII, V, "V"),
            ("IV outset → XII", CAPACITY, XII, "XII"),
            ("V exclusive → XII", V | {NO_D}, XII, "XII"),
            ("Denial of P → XII", frozenset({"!" + P}), XII, "XII"),
        )]
        self.assertEqual([line for line in section.splitlines() if line.startswith("| ")
                          and " → " in line], rows)

    def test_event_and_common_proof(self):
        self.assertEqual(V, {K})
        self.assertEqual(XII, {P, K})
        self.assertEqual(theory.closure(IV), IV)
        self.assertEqual(theory.closure(CAPACITY), CAPACITY)
        for key in ("Leo28", "Cyril12"):
            known = dialogue.close([key])
            self.assertEqual(set(known), {P, K})
            self.assertEqual(dialogue.status(known, D), "open")
        for a, b in ((IV, XII), (V, XII), (V | {NO_D}, XII)):
            expected = {P, K} if K in a else set()
            self.assertEqual(theory.closure(a & b), expected)
            self.assertEqual(theory.closure(b & a), expected)

    def test_compatibility_in_both_directions(self):
        # Independent enumeration by the only possible clash in these menus.
        for key, exclusive in (("IV", "continuing"), ("V", "exclusive")):
            leo, cyril = READINGS[key], READINGS["XII"]
            for left, a in leo.items():
                for right, b in cyril.items():
                    compatible = (left, right) != (exclusive, "also divine")
                    self.assertEqual(right in survivors([a], cyril), compatible)
                    self.assertEqual(left in survivors([b], leo), compatible)
            self.assertEqual(survivors(leo.values(), cyril), set(cyril))
            self.assertEqual(survivors(cyril.values(), leo), set(leo))
            self.assertEqual(Fraction(len(leo) - len(survivors([XII | {D}], leo)), len(leo)),
                             Fraction(1, 2 if key == "IV" else 3))

    def test_denial_and_redundant_clause(self):
        cyril = READINGS["XII"]
        shorter = {name: grants - {P} for name, grants in cyril.items()}
        for first in (IV, V, V | {NO_D}, {"!" + P}):
            self.assertEqual(survivors([first], cyril), survivors([first], shorter))
        self.assertFalse(survivors([{"!" + P}], shorter))
        self.assertEqual(survivors([IV], {"also divine": XII | {D}}), set())
        self.assertEqual(survivors([IV], {"silent": XII}), {"silent"})
