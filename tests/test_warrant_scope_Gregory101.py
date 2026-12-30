"""Which Passion circuits can cite a single mapped unit of Letter 101?"""
import unittest


class GregoryScope(unittest.TestCase):
    def test_passion_circuits_and_reported_dimensions(self):
        try:
            from casaubon.agreement import betti1, map_rank, triangle_class
            from casaubon.registry import DOCS, ROOT
            from casaubon.theory import closure
            from tests.test_agreement_topology import GRANTS, skeleton
        except ImportError as exc:
            self.fail(str(exc))

        letter = "Gregory101"
        mind, title, event = "mind(word)", "theotokos(mary)", "suffered(word,human)"
        units = {}
        for claim, locator in DOCS[letter].claims.items():
            units.setdefault(locator, set()).add(claim)
        self.assertEqual(len(units), 2)
        first, second = (DOCS[letter].claims[q] for q in (mind, event))
        self.assertEqual(units[first], {mind, "requires(intellect)"})
        self.assertEqual(units[second], {event, "!suffered(word,divine)", title})
        self.assertEqual(closure(units[first] | units[second]), GRANTS[letter])
        for claim in (mind, title):
            self.assertEqual(DOCS["681"].claims[claim], "Exposition, following the five synods")

        partners = {k: v for k, v in GRANTS.items() if k != letter}
        merger = {k: k for k in partners}
        merger.update(dict.fromkeys(units, letter))
        rows = []
        for keep in (True, False):
            omitted = set() if keep else {event}
            split = {k: frozenset(v - omitted) for k, v in units.items()}
            before = skeleton(partners | split)
            after = skeleton(partners | {letter: GRANTS[letter] - omitted})
            for question, label in ((mind, "Human mind"), (title, "Marian title")):
                with self.subTest(event=keep, question=question):
                    source = before[event] | before[question]
                    target = after[event] | after[question]
                    survives = keep and question == title
                    for faces, witness, present in (
                        (source, first, False), (source, second, survives), (target, letter, keep)
                    ):
                        circuit = triangle_class(faces, (witness, "Cyril12", "553"))
                        self.assertEqual(circuit, "nonzero" if present else "absent")
                    dimensions = betti1(source), map_rank(source, target, merger), betti1(target)
                    expected = (1, 1, 1) if question == title else (0, 0, 1)
                    self.assertEqual(dimensions, expected if keep else (0, 0, 0))
                    reading = "Granted" if keep else "Withheld"
                    rows.append(f"| {reading} | {label} | " + " | ".join(map(str, dimensions)) + " |")

        study = ROOT / "docs/studies/12-gregory.md"
        self.assertTrue(study.is_file(), study)
        lines = study.read_text(encoding="utf-8").splitlines()
        self.assertEqual([line for line in lines if line.startswith(("| Granted |", "| Withheld |"))],
                         rows)
