"""Check the case 02 alternatives against signed counts and document subsets."""
from itertools import combinations, product
import re
import unittest

from casaubon import dialogue
from casaubon.observations import assess, distinctions
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/02-hypostasis.md"
E = "count(essences,one)"
H = "count(hypostases,three)"
D = "!count(hypostases,one)"
R = "sameessence(word,father)"
ALEXANDRIA = {"Agreement": (R, E, H), "Essence": (R, E),
              "Subsistences": (R, H), "Accommodation": (R,)}
LATIN = {"Substance": (E,), "Gloss": (E, D), "Three": (E, H),
         "Sharing": (), "Denial": (D,)}
ONE = ("one hypostasis", "essence", "person")
THREE = ("three hypostases", "essence", "person")


def minima(rows, required, bound):
    witnesses = [{key for key, row in rows.items() if pair in row}
                 for pair in set().union(*rows.values())]
    for size in range(bound + 1):
        winners = {group for group in map(frozenset, combinations(rows, size))
                   if all(len(group & keys) >= required for keys in witnesses)}
        if winners:
            return winners
    raise AssertionError("No selection within bound")


class HypostasisWitnesses(unittest.TestCase):
    def test_subsistences(self):
        self.assertIn("| Subsistences | R H | OPEN | OPPOSED | OPEN | SUPPORTED |",
                      GUIDE.read_text(encoding="utf-8").splitlines())
        agreement = distinctions()["362"]
        self.assertEqual(agreement, {ONE, THREE})
        for name, positive, negative in (("Essence", ONE, THREE), ("Subsistences", THREE, ONE)):
            replacement = {"362": ALEXANDRIA[name]}
            self.assertEqual(distinctions(replacements=replacement)["362"], agreement, name)
            for coordinate, pair in (("positive", positive), ("negative", negative)):
                rows = distinctions(replacements=replacement, coordinate=coordinate)
                self.assertEqual(rows["362"], {pair}, (name, coordinate))

    def test_joint_choices(self):
        self.assertEqual(set(DOCS["362"].claims), {R, E, H})
        self.assertEqual(set(DOCS["Tert25"].claims), {E})
        baseline = distinctions()
        target = set().union(*baseline.values())
        self.assertEqual((len(baseline), len(target)), (22, 11))
        self.assertEqual({k for k, row in baseline.items() if row & {ONE, THREE}},
                         {"362", "Tert25", "382", "553"})
        pairs = minima(baseline, 1, 2)
        fives = minima(baseline, 2, 5)
        self.assertEqual(pairs, {frozenset(("553", k)) for k in ("681", "2014")})
        suffering = ("431", "Nestorius", "Cyril12", "Leo28", "451", "Gregory101")
        self.assertEqual(fives, {
            frozenset(("553", "681", "2014", h, s))
            for h, s in product(("362", "Tert25", "382"), suffering)
        })

        family = ALEXANDRIA | LATIN
        queries = (E, D[1:], "count(essences,three)", H)
        columns = [assess(q, family).verdicts for q in queries]
        table = []
        separated = {}
        labels = {R: "R", E: "E", H: "H", D: "D"}
        for name, grants in family.items():
            # Only positive exact counts exclude other numbers on their axis.
            expected = ("supported" if E in grants else "open",
                        "opposed" if H in grants or D in grants else "open",
                        "opposed" if E in grants else "open",
                        "supported" if H in grants else "open")
            self.assertEqual(tuple(c[name] for c in columns), expected, name)
            separated[name] = {p for p, i in ((ONE, 0), (THREE, 2))
                               if expected[i] != expected[i + 1]}
            codes = " ".join(labels[g] for g in grants) or "—"
            table.append(f"| {name} | {codes} | " + " | ".join(v.upper() for v in expected) + " |")

        # Every replacement only loses comparisons. No earlier loser can win.
        survivors = {}
        local_failures = {}
        fragile = frozenset(("Tert25", "553", "681", "2014", "451"))
        for a, t in product(ALEXANDRIA, LATIN):
            rows = distinctions(replacements={"362": family[a], "Tert25": family[t]})
            self.assertEqual(rows, baseline | {"362": separated[a], "Tert25": separated[t]})
            self.assertTrue(all(row <= baseline[k] for k, row in rows.items()))
            local = rows["362"] | rows["Tert25"]
            if local != {ONE, THREE}:
                local_failures[a, t] = local
            else:
                self.assertIn(local, (rows["362"], rows["Tert25"]))
            if (a, t) == ("Agreement", "Denial"):
                remaining = set().union(*(rows[k] for k in fragile - {"553"}))
                self.assertEqual(target - remaining, {THREE})
            self.assertTrue(all(set().union(*(rows[k] for k in pair)) == target for pair in pairs))
            survivors[a, t] = {
                group for group in fives
                if all(set().union(*(rows[k] for k in group - {lost})) == target for lost in group)
            }
        # The Substance column holds Tert25 at its registered E throughout.
        lost = {group for group in fives if "362" in group}
        self.assertEqual(len(lost), 6)
        for name, grants in ALEXANDRIA.items():
            rows = distinctions(replacements={"362": grants})
            self.assertEqual(minima(rows, 1, 2), pairs, name)
            expected = fives - lost if name == "Accommodation" else fives
            self.assertEqual(survivors[name, "Substance"], expected, name)

        common = set.intersection(*survivors.values())
        self.assertEqual(common, {frozenset(("382", "553", "681", "2014", s)) for s in suffering})
        self.assertIn(fragile, survivors["Agreement", "Gloss"])
        self.assertNotIn(fragile, survivors["Agreement", "Denial"])
        self.assertEqual(local_failures, {
            ("Accommodation", "Denial"): {ONE}, ("Accommodation", "Sharing"): set(),
        })
        guide = GUIDE.read_text(encoding="utf-8")
        self.assertIn("\n".join(table), guide)
        matrix = ["| 362 / Tert25 | " + " | ".join(LATIN) + " |", "| --- |" + " ---: |" * 5]
        for a in ALEXANDRIA:
            matrix.append(f"| {a} | " + " | ".join(str(len(survivors[a, t])) for t in LATIN) + " |")
        self.assertIn("\n".join(matrix), guide)

    def test_denial_alone(self):
        section = GUIDE.read_text(encoding="utf-8").partition("### Can one comparison survive alone?")[2]
        blocks = re.findall(r"```dialogue\n(.*?)\n```", section, re.S)
        self.assertEqual(len(blocks), 2)
        full, reduced = [block.splitlines() for block in blocks]
        self.assertEqual(reduced, full[:2] + full[4:7])
        one = [(E, "open"), (D[1:], "open")]
        three = [("count(essences,three)", "open"), (H, "open")]
        for moves, extra in ((full, three), (reduced, [])):
            session = dialogue.run(moves, quiet=True)
            expected = one + extra + [(D, "open"), (E, "open"), (D[1:], "opposed")] + extra
            self.assertEqual([s[2:4] for s in session.samples], expected)
            self.assertEqual(session.context(("B",))[0], ())
            self.assertEqual(tuple(session.voices["B"].claims), (D,))
            self.assertFalse(session.voices["B"].lexicon)
