"""Can the excerpts for Nicaea II establish where honour goes?"""
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, dialogue, registry


REPRESENTATION = "represents(icon,word)"
VENERATION = "permitted(veneration,icon)"
LATRIA = "permitted(latria,icon)"
HONOUR = "honourreaches(icon,word)"


class ImageCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        self.docs = {"787": registry.DOCS["787"]}
        self.passages = catalog.load()

    def test_no_excerpts_cost_four_grants_and_one_inference(self):
        baseline = coverage.audit(self.docs, self.passages)
        self.assertEqual(baseline["documents"][0]["totals"],
                         dict(grants=4, covered=0, zero=4, one=0, multiple=0))
        self.assertNotIn("changed", baseline["documents"][0])
        row = coverage.compare_closures(self.docs, self.passages, include_excerpts=True,
                                        include_inferences=True)["787"]
        self.assertEqual(row["linked_excerpts"], [])
        self.assertEqual(row["linked_grants"], [])
        self.assertEqual(row["linked"], [])
        direct = [REPRESENTATION, VENERATION, "!" + LATRIA, "depictable(word,human)"]
        self.assertEqual(row["uncovered"], sorted(direct))
        self.assertEqual(row["lost"], sorted(direct + [HONOUR]))
        self.assertEqual(row["inferences"], {
            "full": {HONOUR: dict(rule="honour", premises=[REPRESENTATION, VENERATION])},
            "linked": {},
        })
        self.assertEqual(len(row["changed"]), 10)
        self.assertEqual(row["changed"][LATRIA], dict(full="opposed", linked="open"))
        self.assertEqual(row["changed"][HONOUR], dict(full="supported", linked="open"))
        self.assertEqual(coverage.audit(self.docs, self.passages), baseline)

    def test_synthetic_excerpts_must_supply_both_premises_under_one_key(self):
        # Synthetic links only. No catalog transcription is evidence for 787.
        image = replace(self.passages[0], id="synthetic-image", document="787",
                        grants=(REPRESENTATION,))
        permission = replace(image, id="synthetic-permission", grants=(VENERATION,))
        for single in (image, permission):
            with self.subTest(excerpt=single.id):
                row = coverage.compare_closures(self.docs, [single])["787"]
                self.assertEqual(row["linked"], list(single.grants))
                self.assertEqual(row["changed"][HONOUR], dict(full="supported", linked="open"))

        pair = [image, permission]
        row = coverage.compare_closures(self.docs, pair)["787"]
        self.assertEqual(row["linked_grants"], sorted([REPRESENTATION, VENERATION]))
        self.assertEqual(row["linked"], sorted([REPRESENTATION, VENERATION, HONOUR]))
        self.assertEqual(dialogue.status(row["linked"], HONOUR), "supported")
        self.assertNotIn(HONOUR, row["changed"])
        self.assertEqual(row["lost"], sorted(["!" + LATRIA, "depictable(word,human)"]))

        duplicate = replace(image, id="synthetic-second-image")
        self.assertEqual(coverage.compare_closures(self.docs, [*pair, duplicate])["787"], row)
        docs = {**self.docs, "787-copy": self.docs["787"]}
        split = coverage.compare_closures(docs, [image, replace(permission, document="787-copy")])
        self.assertEqual(split["787"]["linked"], [REPRESENTATION])
        self.assertEqual(split["787-copy"]["linked"], [VENERATION])
