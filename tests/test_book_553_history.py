"""Which readings of one nature survive restricting 553 to catalog links?"""

import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class ConstantinopleIIClosureTests(unittest.TestCase):
    def test_chalcedon_links_stay_with_451(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        rows = coverage.compare_closures(registry.DOCS, catalog.load(),
                                         include_excerpts=True, include_readings=True,
                                         include_inferences=True)
        self.assertEqual(rows["451"]["linked_excerpts"], ["chalcedon-natures"])
        self.assertCountEqual(rows["451"]["linked_grants"], [
            "count(natures,two)", "!fusion", "!changed", "!divided", "!separated",
        ])

        row = rows["553"]
        self.assertEqual(row["linked_excerpts"], [])
        self.assertEqual(row["linked_grants"], [])
        self.assertEqual(row["linked"], [])
        self.assertEqual(len(row["uncovered"]), 15)
        self.assertCountEqual(row["uncovered"], registry.DOCS["553"].claims.keys())
        self.assertEqual(len(row["full"]), 25)
        self.assertCountEqual(row["inferences"]["full"],
                              set(row["full"]) - set(row["uncovered"]))

        # The two formulations ask the same questions but count separately.
        readings = row["readings"]
        self.assertEqual(len(readings), 32)
        self.assertEqual(sum(r["linked"] != r["full"] for r in readings), 22)
        verdicts = {(r["phrase"], r["sense"]): (r["claim"], r["linked"], r["full"])
                    for r in readings}
        self.assertEqual(len(verdicts), 32)
        for phrase in ("one nature", "one incarnate nature"):
            self.assertEqual(verdicts[phrase, "fusion"], ("fusion", "open", "opposed"))
            self.assertEqual(verdicts["!" + phrase, "fusion"], ("!fusion", "open", "supported"))
        for sign in ("", "!"):
            self.assertEqual(verdicts[sign + "god suffered", "divinity"],
                             (sign + "suffered(word,divine)", "open", "open"))

    def test_weak_union_requires_closing_the_combined_excerpts(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        docs = {"553": registry.DOCS["553"]}
        # Synthetic links follow the split between Anathemas 4–5 and 7–8.
        template = catalog.load()[0]
        first = replace(template, document="553", id="trial-union", grants=("union", "!divided"))
        second = replace(template, document="553", id="trial-fusion", grants=("!fusion",))
        for excerpt in (first, second):
            with self.subTest(excerpt=excerpt.id):
                single = coverage.compare_closures(docs, [excerpt])["553"]
                self.assertNotIn("united", single["linked"])

        combined = coverage.compare_closures(docs, [first, second], include_inferences=True)["553"]
        self.assertCountEqual(combined["linked_grants"], ["union", "!divided", "!fusion"])
        self.assertIn("united", combined["linked"])
        self.assertEqual(combined["inferences"]["linked"]["united"], {
            "rule": "united", "premises": ["union", "!fusion", "!divided"],
        })
