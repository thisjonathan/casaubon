"""Check the boundaries of the two Latin excerpts in isolation."""
import unittest

from casaubon import catalog
from casaubon.certify import sessions
from casaubon.dialogue import close, documents, run, status
from casaubon.registry import CASES, DOCS


class LatinComparisons(unittest.TestCase):
    def test_direct_grants_and_catalog(self):
        passages = {p.id: p for p in catalog.load()}
        for case, key, entry, grants in (
            ("02", "Tert25", "tertullian-unity", {"count(essences,one)"}),
            ("05", "Vincent14", "vincent-union", {"union", "!changed", "!fusion"}),
        ):
            with self.subTest(key=key):
                p = passages[entry]
                self.assertEqual(p.document, key)
                self.assertIn(key, CASES[case].books)
                self.assertEqual(p.case, CASES[case].name)
                self.assertEqual(p.url, DOCS[key].url)
                self.assertEqual(p.edition, "The Latin Library")
                self.assertEqual(set(p.grants), grants)
                self.assertEqual(DOCS[key].claims, dict.fromkeys(grants, p.locator))
                known = close((key,))
                for grant in grants:
                    self.assertFalse(known[grant].premises)
                    self.assertEqual(status(known, grant), "supported")

    def test_separate_closures(self):
        self.assertEqual(documents("seven"), ("325", "381", "431", "451", "553", "681", "787"))
        for key, other, expected in (
            ("Tert25", "362", {"count(hypostases,three)": "supported",
                               "count(hypostases,one)": "opposed",
                               "count(hypostases,two)": "opposed"}),
            ("Vincent14", "451", {"count(natures,two)": "supported",
                                  "!divided": "supported", "united": "supported"}),
        ):
            with self.subTest(key=key):
                self.assertIn(key, DOCS)
                known = close((key,))
                baseline = close((other,))
                for query, verdict in expected.items():
                    self.assertEqual(status(known, query), "open", query)
                    self.assertEqual(status(baseline, query), verdict, query)
                for grant in DOCS[key].claims:
                    self.assertEqual(status(baseline, grant), "supported", grant)

    def test_excerpt_certificates(self):
        for key, questions in (
            ("Tert25", ("count(hypostases,three)",)),
            ("Vincent14", ("count(natures,two)", "!divided", "united")),
        ):
            with self.subTest(key=key):
                self.assertIn(key, DOCS)
                grants = tuple(DOCS[key].claims)
                lines = [f"A uses {key}"] + [f"A ? {q}" for q in grants + questions]
                trial = run(lines, quiet=True)
                proof = sessions(trial.samples, "Trial")
                for n in range(1, len(grants) + 1):
                    self.assertIn(f"= from-{key}-{n} read-{key}", proof)
                self.assertEqual(proof.count(" unsettled\n"), len(questions))
