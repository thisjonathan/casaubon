"""What can a reader recover from the two excerpts of Letter 101?"""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class GregoryCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        parameters = inspect.signature(coverage.compare_closures).parameters
        self.assertIn("include_readings", parameters)
        self.assertIn("include_reading_gaps", parameters)
        self.docs = {"Gregory101": registry.DOCS["Gregory101"]}
        self.passages = catalog.load()

    def compare(self, passages):
        rows = coverage.compare_closures(self.docs, passages, include_readings=True,
                                         include_reading_gaps=True)
        for row in rows.values():
            self.assertEqual(len(row["readings"]), 32)
            self.assertEqual(row["changed_readings"], [
                r for r in row["readings"] if r["full"] != r["linked"]
            ])
        return rows

    def test_mind_and_title_change_only_explicit_questions(self):
        baseline = coverage.audit(self.docs, self.passages)
        doc, = baseline["documents"]
        self.assertNotIn("lost", doc)
        self.assertEqual(doc["totals"], dict(grants=5, covered=3, zero=2, one=3, multiple=0))
        row = self.compare(self.passages)["Gregory101"]
        linked = ["!suffered(word,divine)", "requires(intellect)", "suffered(word,human)"]
        lost = ["mind(word)", "theotokos(mary)"]
        self.assertEqual(row["linked_grants"], linked)
        self.assertEqual(row["linked"], linked)
        self.assertEqual(row["full"], sorted(linked + lost))
        self.assertEqual(row["lost"], lost)
        self.assertEqual(row["unphrased_lost"], lost)
        self.assertEqual(row["changed"], {
            "mind(word)": dict(full="supported", linked="open"),
            "!mind(word)": dict(full="opposed", linked="open"),
            "theotokos(mary)": dict(full="supported", linked="open"),
            "!theotokos(mary)": dict(full="opposed", linked="open"),
        })
        self.assertEqual(row["changed_readings"], [])
        self.assertEqual(coverage.audit(self.docs, self.passages), baseline)

    def test_without_passion_only_the_trial_recovers_human_suffering(self):
        passion, = [p for p in self.passages if p.id == "gregory-passion"]
        passages = [p for p in self.passages if p.id != passion.id]
        # Two separate links license the passion rule within Trial alone.
        identity, child = "sameperson(child,word)", "suffered(child,human)"
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        self.docs["Trial"] = registry.Document(
            "Trial", "", {identity: "§1", child: "§2", human: "§3"}, "trial")
        passages.extend(replace(passion, id=key, document="Trial", grants=(grant,))
                        for key, grant in (("trial-identity", identity), ("trial-child", child)))
        rows = self.compare(passages)
        trial = rows["Trial"]
        self.assertEqual(trial["linked_grants"], [identity, child])
        self.assertEqual(trial["uncovered"], [human])
        self.assertEqual(trial["linked"], sorted([identity, child, human]))
        self.assertEqual(trial["lost"], [])
        self.assertEqual(trial["changed_readings"], [])

        row = rows["Gregory101"]
        self.assertEqual(row["linked"], ["requires(intellect)"])
        self.assertEqual(row["changed_readings"], [
            dict(phrase="god suffered", sense="flesh", claim=human,
                 full="supported", linked="open"),
            dict(phrase="god suffered", sense="divinity", claim=divine,
                 full="opposed", linked="open"),
            dict(phrase="!god suffered", sense="flesh", claim="!" + human,
                 full="opposed", linked="open"),
            dict(phrase="!god suffered", sense="divinity", claim="!" + divine,
                 full="supported", linked="open"),
        ])
