"""Which Marian titles survive a missing direct link in the 1994 mapping?"""
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, dialogue, registry
from casaubon.language import parse_phrase


class DeclarationCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        self.docs = {"1994": registry.DOCS["1994"]}
        self.passages = catalog.load()

    def test_no_excerpts_loses_eight_signs_but_changes_no_phrase_reading(self):
        audit = coverage.audit(self.docs, self.passages)
        self.assertEqual(audit["documents"][0]["totals"],
                         dict(grants=6, covered=0, zero=6, one=0, multiple=0))
        rows = coverage.compare_closures(
            self.docs, self.passages, include_excerpts=True,
            include_readings=True, include_reading_gaps=True)
        self.assertEqual(list(rows), ["1994"])
        row = rows["1994"]
        self.assertEqual(row["linked_excerpts"], [])
        self.assertEqual(row["linked_grants"], [])
        self.assertEqual(row["linked"], [])
        direct = sorted(self.docs["1994"].claims)
        self.assertEqual(row["uncovered"], direct)
        signs = ["!count(subjects,three)", "!count(subjects,two)", *direct]
        self.assertEqual(row["full"], signs)
        self.assertEqual(row["lost"], signs)
        expected = {p: dict(full="supported", linked="open") for p in signs}
        expected.update({dialogue.flip(p): dict(full="opposed", linked="open") for p in signs})
        self.assertEqual(row["changed"], expected)
        self.assertEqual(list(row["changed"]), sorted(expected))

        readings = [
            dict(phrase=text, sense=sense, claim=str(claim), full="open", linked="open")
            for phrase in dialogue.PHRASES
            for text in (phrase, "!" + phrase)
            for sense, claim in parse_phrase(text).readings.items()
        ]
        self.assertEqual(len(readings), 32)
        self.assertEqual(row["readings"], readings)
        self.assertEqual(row["changed_readings"], [])
        self.assertEqual(coverage.audit(self.docs, self.passages), audit)

    def test_only_theotokos_can_be_recovered_from_the_other_five_grants(self):
        title, other = "theotokos(mary)", "christotokos(mary)"
        for omitted in (title, other):
            with self.subTest(omitted=omitted):
                grants = sorted(self.docs["1994"].claims.keys() - {omitted})
                links = [replace(self.passages[0], id=f"trial-{i}", document="1994",
                                 grants=(grant,)) for i, grant in enumerate(grants)]
                audit = coverage.audit(self.docs, links)["documents"][0]
                self.assertEqual([g["grant"] for g in audit["grants"] if not g["count"]],
                                 [omitted])
                row = coverage.compare_closures(self.docs, links, include_inferences=True)["1994"]
                self.assertEqual(row["linked_grants"], grants)
                self.assertEqual(row["uncovered"], [omitted])
                if omitted == title:
                    self.assertEqual(row["linked"], row["full"])
                    self.assertEqual(row["lost"], [])
                    self.assertEqual(row["inferences"]["linked"][title], dict(
                        rule="title", premises=["born(word,mary,human)", "god(word)"]))
                else:
                    self.assertEqual(row["lost"], [other])
                    self.assertEqual(row["changed"], {
                        other: dict(full="supported", linked="open"),
                        "!" + other: dict(full="opposed", linked="open"),
                    })

    def test_union_link_belongs_only_to_the_named_document(self):
        docs = {**self.docs, "451": registry.DOCS["451"]}
        trial = replace(self.passages[0], id="trial-union", document="451", grants=("union",))
        passages = [*self.passages, trial]
        rows = coverage.compare_closures(docs, passages)
        self.assertEqual(list(rows), ["1994", "451"])
        self.assertEqual(rows, coverage.compare_closures(docs, passages[::-1]))
        self.assertIn("union", rows["451"]["linked_grants"])
        self.assertIn("union", rows["1994"]["lost"])
        self.assertEqual(rows["1994"], coverage.compare_closures(self.docs, self.passages)["1994"])
