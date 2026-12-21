"""Which judgments survive when the letter of 382 has no catalog excerpt?"""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class SynodalLetterCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        parameters = inspect.signature(coverage.compare_closures).parameters
        self.assertIn("include_readings", parameters)
        self.assertIn("include_reading_gaps", parameters)
        self.docs = {key: registry.DOCS[key] for key in ("382", "Quicumque")}
        self.passages = catalog.load()

    def compare(self, *extra):
        return coverage.compare_closures(
            self.docs, [*self.passages, *extra],
            include_readings=True, include_reading_gaps=True,
        )

    def test_denial_belongs_to_its_witness(self):
        baseline = coverage.audit(self.docs, self.passages)
        self.assertEqual(baseline["documents"][0]["totals"],
                         dict(grants=6, covered=0, zero=6, one=0, multiple=0))
        self.assertFalse(any(p.document == "382" for p in self.passages))
        denial = "!created(spirit)"
        self.assertEqual([(p.document, p.id) for p in self.passages if denial in p.grants],
                         [("Quicumque", "quicumque-spirit")])
        rows = self.compare()
        self.assertIn(denial, rows["Quicumque"]["linked_grants"])
        row = rows["382"]
        self.assertEqual(row["linked_grants"], [])
        self.assertEqual(row["uncovered"], sorted(self.docs["382"].claims))
        self.assertEqual(len(row["full"]), 10)
        self.assertEqual(row["linked"], [])
        self.assertEqual(row["lost"], row["full"])
        self.assertEqual(len(row["lost"]), 10)
        self.assertEqual(len(row["changed"]), 20)
        self.assertEqual(row["changed"]["created(spirit)"], dict(full="opposed", linked="open"))
        self.assertEqual(row["changed"][denial], dict(full="supported", linked="open"))
        self.assertIn(denial, row["unphrased_lost"])
        self.assertEqual(len(row["readings"]), 32)
        self.assertTrue(all(r["linked"] == "open" for r in row["readings"]))
        self.assertEqual(len(row["changed_readings"]), 8)
        self.assertEqual(row["changed_readings"],
                         [r for r in row["readings"] if r["full"] != r["linked"]])
        self.assertEqual(coverage.audit(self.docs, self.passages), baseline)

    def test_signed_ground_transitions_include_unchanged_questions(self):
        self.assertIn("include_ground_counts", inspect.signature(coverage.compare_closures).parameters)
        baseline = coverage.compare_closures(self.docs, self.passages)
        rows = coverage.compare_closures(self.docs, self.passages, include_ground_counts=True)
        self.assertEqual(rows["382"]["ground_counts"], [
            dict(linked="open", full="open", count=852),
            dict(linked="open", full="opposed", count=10),
            dict(linked="open", full="supported", count=10),
        ])
        for row in rows.values():
            self.assertEqual(sum(cell["count"] for cell in row.pop("ground_counts")), 872)
        self.assertEqual(rows, baseline)

        # The hypothetical affirmation clashes only with the full letter.
        trial = coverage.compare_closures(
            self.docs, self.passages, hypothetical=("created(spirit)",), include_ground_counts=True,
        )["382"]
        self.assertEqual([cell for cell in trial["ground_counts"] if cell["full"] == "both"], [
            dict(linked="opposed", full="both", count=1),
            dict(linked="supported", full="both", count=1),
        ])

    def test_synthetic_essence_link_leaves_personal_count_open(self):
        grant = "count(essences,one)"
        trial = replace(self.passages[0], id="synthetic-382-essence",
                        document="382", grants=(grant,))
        before = self.compare()["382"]
        after = self.compare(trial)["382"]
        self.assertIn(dict(phrase="three hypostases", sense="essence",
                           claim="count(essences,three)", linked="open", full="opposed"),
                      before["changed_readings"])
        self.assertEqual(after["linked_grants"], [grant])
        self.assertEqual(after["linked"], [
            "!count(essences,three)", "!count(essences,two)", grant,
        ])
        self.assertEqual(after["full"], before["full"])
        self.assertEqual(after["changed"], {
            claim: verdict for claim, verdict in before["changed"].items()
            if not claim.lstrip("!").startswith("count(essences,")
        })
        expected = {
            "one hypostasis": "supported", "!one hypostasis": "opposed",
            "three hypostases": "opposed", "!three hypostases": "supported",
        }
        self.assertEqual(after["readings"], [
            dict(r, linked=expected[r["phrase"]]) if r["sense"] == "essence" else r
            for r in before["readings"]
        ])
        self.assertEqual(after["changed_readings"],
                         [r for r in before["changed_readings"] if r["sense"] == "person"])
        self.assertEqual(len(after["changed_readings"]), 4)
