"""Check the case 10 attribution trial against both routes to the title."""
import re
import unittest
from itertools import combinations

from casaubon import dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/10-premises.md"
CHILD = "born(child,mary,human)"
IDENTITY = "sameperson(child,word)"
GOD = "god(word)"
WORD = "born(word,mary,human)"
TITLE = "theotokos(mary)"


class CoalitionTests(unittest.TestCase):
    def coalition_trial(self):
        self.assertTrue(GUIDE.is_file())
        guide = GUIDE.read_text(encoding="utf-8")
        trial = re.search(r"^```dialogue\n(use none\nA uses none\n.*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(trial, "Missing case 10 coalition trial")
        return guide, trial[1].splitlines()

    def test_pool_order_selects_divinity_supplier(self):
        guide, lines = self.coalition_trial()
        session = dialogue.run(lines[:-1], quiet=True)
        for order, supplier in (("A&B&E", "B"), ("E&B&A", "E")):
            query = order + " ? " + TITLE
            self.assertIn(query, guide)
            report = session.turn(query)
            self.assertEqual(report[0], "SUPPORTED  " + TITLE)
            known = dialogue.close(*session.context(order.split("&")))
            self.assertEqual(known.keys(), {CHILD, IDENTITY, GOD, WORD, TITLE})
            origin = session.voices[supplier].claims[GOD]
            self.assertEqual(known[GOD].origin, origin)
            self.assertEqual([line.strip() for line in report if line.strip().startswith(GOD)],
                             [f"{GOD}  ←  {origin}"])

    def test_editor_and_witnesses(self):
        guide, lines = self.coalition_trial()
        setup, grants, query = lines[:4], lines[4:-1], lines[-1]
        self.assertEqual(setup, ["use none", "A uses none", "B uses none", "E uses none"])
        self.assertEqual(query, "A&B&E ? " + TITLE)
        original = (ROOT / "sources/10-premises/dialogue.txt").read_text(
            encoding="utf-8").splitlines()
        moves = [line.partition("#")[0].strip() for line in grants]
        self.assertEqual(moves, [original[i] for i in (2, 3, 7)] +
                         ["E + " + p for p in (IDENTITY, GOD, WORD)])
        labels = [line.partition("#")[2].strip() for line in grants]
        self.assertEqual(labels, list("ABBIDW"))

        closures = {}
        for units, expected, count in (("ABIDW", {"AB", "BW", "DW", "AID"}, 17),
                                       ("ABE", {"AB", "E"}, 5)):
            wins = set()
            for size in range(len(units) + 1):
                for subset in combinations(units, size):
                    key = "".join(subset)
                    active = key.replace("E", "IDW")
                    retained = [line for line, label in zip(grants, labels) if label in active]
                    session = dialogue.run([*setup, *retained, query], quiet=True)
                    docs, local, claim, verdict, _ = session.samples[-1]
                    self.assertEqual((docs, claim), ((), TITLE))
                    # Predict complete closure without calling the rule engine.
                    direct = set()
                    if "A" in active:
                        direct.add(CHILD)
                    if "B" in active or "I" in active:
                        direct.add(IDENTITY)
                    if "B" in active or "D" in active:
                        direct.add(GOD)
                    if "W" in active:
                        direct.add(WORD)
                    predicted = direct.copy()
                    if {CHILD, IDENTITY} <= direct:
                        predicted.add(WORD)
                    if {WORD, GOD} <= predicted:
                        predicted.add(TITLE)
                    self.assertEqual(set(local), direct, key)
                    actual = set(dialogue.close(*session.context(("A", "B", "E"))))
                    self.assertEqual(actual, predicted, key)
                    self.assertEqual(verdict, "supported" if TITLE in predicted else "open", key)
                    if verdict == "supported":
                        wins.add(key)
                    closures[key] = actual
            minima = {s for s in wins if not any(set(t) < set(s) for t in wins)}
            self.assertEqual((minima, len(wins)), (expected, count))
            row = ", ".join(sorted(minima, key=lambda s: (len(s), s)))
            self.assertIn(f"| {units} | {2 ** len(units)} | {count} | {row} |", guide)

        # Removing W breaks the editor's proof but leaves the witnesses' proof intact.
        self.assertNotIn(TITLE, closures["ID"])
        self.assertIn(TITLE, closures["ABID"])
        full = dialogue.run(lines, quiet=True)
        symbols = {CHILD: "C", IDENTITY: "I", GOD: "D", WORD: "W", TITLE: "T"}

        def cell(signs):
            return ", ".join(symbol for sign, symbol in symbols.items() if sign in signs) or "∅"

        for left, right in (("A", "B"), ("AB", "E")):
            a, b = closures[left], closures[right]
            grants_a, grants_b = (full.context(tuple(group))[1] for group in (left, right))
            shared = grants_a.keys() & grants_b.keys()
            joint = closures[left + right] - (a | b)
            cells = [cell(signs) for signs in (shared, a & b, a - b, b - a, joint)]
            self.assertIn(f"| {left} and {right} | " + " | ".join(cells) + " |", guide)
