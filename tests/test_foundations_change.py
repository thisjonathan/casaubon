"""Can the case 05 verdict recover which question received a denial?"""
import unittest

from casaubon import catalog, dialogue
from casaubon.corpus import PREDS, RULES
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


class ChangeTests(unittest.TestCase):
    def test_scope_of_change(self):
        guide = ROOT / "docs/studies/05-chalcedon.md"
        self.assertTrue(guide.is_file())
        study = guide.read_text(encoding="utf-8")
        records = {p.id: p for p in catalog.load()}
        for key, doc, phrase in (
            ("vincent-union", "Vincent14", "absque ulla sui conversione"),
            ("chalcedon-natures", "451", "ἀτρέπτως"),
        ):
            record = records[key]
            self.assertEqual(record.document, doc)
            self.assertIn(phrase, record.excerpt)
            self.assertIn("!changed", record.grants)
            self.assertIn("!changed", DOCS[doc].claims)

        self.assertEqual(PREDS["changed"], ())
        used = {p for r in RULES.values() for p in (*r.premises, r.conclusion)}
        self.assertTrue(used.isdisjoint({"changed", "!changed", "separated", "!separated"}))
        self.assertIn("!divided", used)
        signs = {"changed", "!changed"}
        originals = {}
        for doc in ("Vincent14", "451"):
            original = set(DOCS[doc].claims)
            self.assertEqual(original & signs, {"!changed"})
            background = original - signs
            full = set(dialogue.close((doc,)))
            self.assertEqual(set(dialogue.close(local=dict.fromkeys(background, doc))),
                             full - {"!changed"})
            originals[doc] = original

        # The common-bearer rival retains both denials for W.
        self.assertEqual(dict(assess("changed", originals).verdicts),
                         {"Vincent14": "opposed", "451": "opposed"})

        # Each column asks one fixed question across both passages.
        # W and N are editorial indices, never additional predicates.
        denial = {"!changed"}
        affirmation = {"changed"}
        vincent = originals["Vincent14"] - denial
        council = originals["451"]
        rows = {
            "Vincent14": (vincent, denial, set()),
            "451": (council - denial, set(), denial),
            "Across scopes": (vincent, denial, affirmation),
            "Within W": (vincent, signs, set()),
        }
        columns = {}
        for label, (base, word, nature) in rows.items():
            columns[label] = (base | word, base | nature, base | word | nature)
        for doc, grants in originals.items():
            self.assertEqual(columns[doc][2], grants)
        self.assertEqual(columns["Across scopes"][2], columns["Within W"][2])

        expected = {
            "Vincent14": ("opposed", "open", "opposed"),
            "451": ("open", "opposed", "opposed"),
            "Across scopes": ("opposed", "supported", "both"),
            "Within W": ("both", "open", "both"),
        }
        actual = {name: [] for name in rows}
        for index in range(3):
            trials = {name: grants[index] for name, grants in columns.items()}
            for name, verdict in assess("changed", trials).verdicts.items():
                actual[name].append(verdict)
        self.assertEqual({k: tuple(v) for k, v in actual.items()}, expected)

        # A consumed qualification breaks invariance even without asking about it.
        self.assertEqual(dict(assess("united", {
            "full": council, "without change": council - denial,
            "without division": council - {"!divided"},
        }).verdicts), {"full": "supported", "without change": "supported",
                       "without division": "open"})
        source = ROOT / "sources/05-chalcedon/dialogue.txt"
        moves = source.read_text(encoding="utf-8").splitlines()
        reduced = [moves[1], moves[5]]
        self.assertEqual(reduced, ["use 451", "A ? changed"])
        for lines in (moves, reduced):
            samples = dialogue.run(lines, quiet=True).samples
            self.assertEqual([s[:4] for s in samples if s[2] == "changed"],
                             [(("451",), (), "changed", "opposed")])

        table = ["| Assignment | W | N | Merged |", "| --- | --- | --- | --- |"]
        for name, values in expected.items():
            table.append("| " + " | ".join((name, *map(str.upper, values))) + " |")
        self.assertIn("\n".join(table), study)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_change", study)
