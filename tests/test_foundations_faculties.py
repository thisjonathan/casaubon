"""Check the case 07 comparison against separate signed closures."""
from itertools import product
import unittest

from casaubon import dialogue
from casaubon.corpus import RULES
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


def closure(grants):
    known = set(grants)
    while True:
        heads = {r.conclusion for r in RULES.values() if known.issuperset(r.premises)}
        if heads <= known:
            return known
        known.update(heads)


class FacultyReadings(unittest.TestCase):
    def test_linked_and_independent(self):
        docs = ("681", "2014")
        senses = ("natural", "personal")
        family = {d: set(DOCS[d].claims) for d in docs}
        known = {d: closure(g) for d, g in family.items()}
        signs = {(False, False): "OPEN", (False, True): "OPPOSED",
                 (True, False): "SUPPORTED", (True, True): "BOTH"}
        cells = {}
        for sense in senses:
            for phrase, number in (("one will", "one"), ("two wills", "two")):
                q = dialogue.elaborate(phrase, {"will": sense})
                self.assertEqual(q, f"count({sense}wills,{number})")
                result = assess(q, family)
                for d in docs:
                    expected = signs[q in known[d], "!" + q in known[d]]
                    self.assertEqual(result.verdicts[d].upper(), expected)
                    cells[d, sense, number] = expected

        rows, linked, independent = [], set(), set()
        for a, b in product(senses, repeat=2):
            vector = tuple(cells[d, s, n] for n in ("one", "two")
                           for d, s in zip(docs, (a, b)))
            independent.add(vector)
            if a == b:
                linked.add(vector)
            policy = "Both" if a == b else "Independent only"
            rows.append("| " + " | ".join((a, b, policy, *vector)) + " |")
        self.assertEqual(linked, {("OPPOSED", "OPPOSED", "SUPPORTED", "SUPPORTED"),
                                  ("OPEN", "SUPPORTED", "OPEN", "OPPOSED")})
        self.assertEqual(independent - linked, {
            ("OPPOSED", "SUPPORTED", "SUPPORTED", "OPPOSED"),
            ("OPEN", "OPPOSED", "OPEN", "SUPPORTED"),
        })
        # Losing the sign of opposition hides the crossing for "one will".
        def positive(vectors, width):
            return {tuple(v in ("SUPPORTED", "BOTH") for v in row[:width])
                    for row in vectors}

        for vectors in (linked, independent):
            self.assertEqual(positive(vectors, 2), {(False, False), (False, True)})
        self.assertEqual((len(positive(linked, 4)), len(positive(independent, 4))), (2, 4))
        guide = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(guide.is_file())
        header = ("| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo "
                  "| Two in 681 | Two in Cairo |")
        table = guide.read_text(encoding="utf-8").partition(header)[2].split("\n\n", 1)[0]
        self.assertEqual(table.strip().splitlines()[1:], rows)

    def test_one_subject_control(self):
        personal = "count(personalwills,one)"
        council = set(DOCS["681"].claims)
        cairo = set(DOCS["2014"].claims)
        self.assertNotIn(personal, council)
        self.assertIn(personal, cairo)
        family = {"Council": council, "Unity": council | {personal},
                  "Cairo": cairo, "Withheld": cairo - {personal}}
        for grants in family.values():
            self.assertTrue({"count(subjects,one)", "count(naturalwills,two)"} <= grants)
        self.assertEqual(dict(assess(personal, family).verdicts),
                         dict(Council="open", Unity="supported",
                              Cairo="supported", Withheld="open"))
        self.assertEqual(assess("count(naturalwills,one)", family).attainable, {"opposed"})
