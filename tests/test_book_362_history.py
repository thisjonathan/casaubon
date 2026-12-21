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
        self.assertEqual(len(row["changed"]), 14)
        for sign in row["lost"]:
            opposite = sign[1:] if sign.startswith("!") else "!" + sign
            self.assertEqual(row["changed"][sign], dict(full="supported", linked="open"))
            self.assertEqual(row["changed"][opposite], dict(full="opposed", linked="open"))
        self.assertEqual(row["changed"][relation], dict(full="supported", linked="open"))
        cells = row["readings"]
        self.assertEqual(len(cells), 32)
        self.assertTrue(all(c["linked"] == "open" for c in cells))
        self.assertEqual(sum(c["full"] == "open" for c in cells), 24)
        changed = [c for c in cells if c["full"] != c["linked"]]
        self.assertEqual(len(changed), 8)
        personal = next(c for c in cells
                        if c["phrase"] == "one hypostasis" and c["sense"] == "person")
        self.assertEqual((personal["full"], personal["linked"]), ("opposed", "open"))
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

    def test_no_link_differs_from_an_excerpt_without_grants(self):
        self.assertIn("include_excerpts", inspect.signature(coverage.compare_closures).parameters)
        baseline = coverage.compare_closures(self.docs, self.passages, include_readings=True)
        rows = coverage.compare_closures(self.docs, self.passages, include_readings=True,
                                         include_excerpts=True)
        self.assertEqual(rows["362"].pop("linked_excerpts"), [])
        self.assertEqual(rows["Tert25"].pop("linked_excerpts"), ["tertullian-unity"])
        self.assertEqual(rows, baseline)

        empty = replace(self.passages[0], id="trial-no-grants", document="362", grants=())
        trial = coverage.compare_closures(self.docs, [empty, *self.passages],
                                          include_readings=True, include_excerpts=True)
        self.assertEqual(trial["362"].pop("linked_excerpts"), ["trial-no-grants"])
        self.assertEqual(trial["362"], baseline["362"])

    def test_synthetic_counts_preserve_readings_but_lose_shared_essence(self):
        self.assertIn("include_excerpts", inspect.signature(coverage.compare_closures).parameters)
        counts = ("count(essences,one)", "count(hypostases,three)")
        trial = replace(self.passages[0], id="trial-362-counts", document="362", grants=counts)
        row = coverage.compare_closures(self.docs, [*self.passages, trial],
                                        include_excerpts=True, include_readings=True)["362"]
        self.assertEqual(row["linked_excerpts"], ["trial-362-counts"])
        self.assertEqual(row["linked_grants"], list(counts))
        relation = "sameessence(word,father)"
        self.assertEqual(row["lost"], [relation])
        self.assertEqual(row["changed"], {
            relation: dict(full="supported", linked="open"),
            "!" + relation: dict(full="opposed", linked="open"),
        })
        self.assertEqual(len(row["readings"]), 32)
        self.assertTrue(all(c["full"] == c["linked"] for c in row["readings"]))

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
