"""Which Alexandrian conclusions can a registered phrase ask about?"""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class AlexandriaCoverageTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        parameters = inspect.signature(coverage.compare_closures).parameters
        self.assertIn("include_readings", parameters)
        self.docs = {key: registry.DOCS[key] for key in ("362", "Tert25")}
        self.passages = catalog.load()

    def test_no_alexandrian_excerpt(self):
        self.assertFalse(any(p.document == "362" for p in self.passages))
        row = coverage.compare_closures(self.docs, self.passages, include_readings=True)["362"]
        self.assertEqual(row["linked_grants"], [])
        self.assertEqual(row["linked"], [])
        relation = "sameessence(word,father)"
        self.assertEqual(row["lost"], [
            "!count(essences,three)", "!count(essences,two)",
            "!count(hypostases,one)", "!count(hypostases,two)",
            "count(essences,one)", "count(hypostases,three)", relation,
        ])
        self.assertEqual(row["full"], row["lost"])
        self.assertEqual(row["changed"][relation], dict(full="supported", linked="open"))
        cells = row["readings"]
        self.assertEqual(len(cells), 32)
        self.assertTrue(all(c["linked"] == "open" for c in cells))
        self.assertEqual(sum(c["full"] == "open" for c in cells), 24)
        changed = [c for c in cells if c["full"] != c["linked"]]
        self.assertFalse(any(c["claim"] in (relation, "!" + relation) for c in changed))
        self.assertEqual([(c["phrase"], c["sense"], c["full"]) for c in changed], [
            ("one hypostasis", "essence", "supported"),
            ("one hypostasis", "person", "opposed"),
            ("!one hypostasis", "essence", "opposed"),
            ("!one hypostasis", "person", "supported"),
            ("three hypostases", "essence", "opposed"),
            ("three hypostases", "person", "supported"),
            ("!three hypostases", "essence", "supported"),
            ("!three hypostases", "person", "opposed"),
        ])

    def test_tertullian_link_is_local_to_its_document(self):
        links = [p for p in self.passages if p.document == "Tert25"]
        self.assertEqual([p.id for p in links], ["tertullian-unity"])
        rows = coverage.compare_closures(self.docs, links, include_readings=True)
        grant = "count(essences,one)"
        self.assertIn(grant, rows["362"]["uncovered"])
        self.assertEqual(rows["362"]["linked_grants"], [])
        row = rows["Tert25"]
        self.assertEqual(row["linked_grants"], [grant])
        self.assertEqual(row["full"], ["!count(essences,three)", "!count(essences,two)", grant])
        self.assertEqual(row["linked"], row["full"])
        self.assertEqual(row["lost"], [])
        self.assertEqual(len(row["readings"]), 32)
        self.assertTrue(all(c["full"] == c["linked"] for c in row["readings"]))
        duplicate = replace(links[0], id="trial-second-link")
        self.assertEqual(coverage.compare_closures(
            self.docs, links + [duplicate], include_readings=True), rows)

    def test_reading_gaps_separate_unphrased_losses(self):
        self.assertIn("include_reading_gaps", inspect.signature(coverage.compare_closures).parameters)
        baseline = coverage.compare_closures(self.docs, self.passages)
        rows = coverage.compare_closures(self.docs, self.passages, include_reading_gaps=True)
        cells = coverage.compare_closures(self.docs, self.passages, include_readings=True)
        for key, row in rows.items():
            expected = [c for c in cells[key]["readings"] if c["full"] != c["linked"]]
            self.assertEqual(row.pop("changed_readings"), expected)
            self.assertEqual(row.pop("unphrased_lost"), [] if key == "Tert25" else [
                "!count(essences,two)", "!count(hypostases,two)", "sameessence(word,father)",
            ])
        self.assertEqual(rows, baseline)
