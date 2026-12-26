"""Independent truth conditions for the command-and-touch experiment."""
from itertools import combinations
import json
from tempfile import TemporaryDirectory
from pathlib import Path
from zipfile import ZipFile
import unittest

from casaubon import reception as r
from casaubon.corpus import DOCS
from scripts import package


def subsets(items):
    return (frozenset(xs) for size in range(len(items) + 1) for xs in combinations(items, size))


def expected(keys, choices):
    # Evaluate the proposed readings directly, without a rule engine.
    identity = {"iron", "same"} <= keys
    possessive = {"coworker", "division"} <= keys and "essential-is-divine" in choices
    divine = "divine" in keys or identity or possessive
    yes = {
        "life-by-touch": divine or bool(keys & {"coworker", "iron", "flesh"}),
        "divine-both": divine,
        "human-activity": bool(keys & {"division", "human"}),
        "shows-union": "union" in keys,
        "union-referent": "union" in keys and "lesson-as-referent" in choices,
        "divine-referent": "divine" in keys or (divine and "power-as-referent" in choices),
    }
    result = {q: "supported" if holds else "open" for q, holds in yes.items()}
    if "restriction" in keys and "broad-exclusion" in choices:
        result["divine-referent"] = "both" if yes["divine-referent"] else "opposed"
    return result


class ReceptionTests(unittest.TestCase):
    def test_acts_and_sources(self):
        data = json.loads(r.DOSSIER.read_text(encoding="utf-8"))
        self.assertIn("John 6:53", data["source"]["work"])
        self.assertEqual(data["dispute"]["author"], "Hans van Loon")
        acts = r.acts()
        self.assertEqual(list(acts), ["op8", "op7", "pyrrhus", "op9"])
        self.assertTrue(DOCS.keys().isdisjoint(acts))
        for act in acts.values():
            for field in ("reader", "work", "date", "locator", "url", "context",
                          "advanced", "excluded", "inference"):
                self.assertTrue(act[field].strip())
            for clause in act["clauses"]:
                self.assertTrue(clause["location"] and clause["reading"])
                self.assertRegex(clause["greek"], "[α-ω]")
        self.assertEqual(acts["op8"]["clauses"][0]["greek"], "δηλοῦσα τὴν ἕνωσιν")

    def test_every_boundary_and_permission_choice(self):
        for act, row in r.acts().items():
            keys = {c["key"] for c in row["clauses"]}
            for keep in subsets(keys):
                for choices in subsets(r.BRIDGES):
                    self.assertEqual(r.read(act, bridges=choices, omit=keys - keep),
                                     expected(keep, choices), (act, keep, choices))

    def test_common_permissions_without_borrowing_evidence(self):
        # Read all four texts separately under the same editorial conventions.
        for q in r.QUESTIONS:
            working = []
            for choices in subsets(r.BRIDGES):
                if all(expected({c["key"] for c in row["clauses"]}, choices)[q]
                       in ("both", "supported") for row in r.acts().values()):
                    working.append(choices)
            minima = {xs for xs in working if not any(ys < xs for ys in working)}
            self.assertEqual(r.common_bridges(q), minima, q)
        self.assertEqual(r.common_bridges("life-by-touch"), {frozenset()})
        self.assertEqual(r.common_bridges("divine-both"), {frozenset({"essential-is-divine"})})
        self.assertEqual(r.common_bridges("divine-referent"),
                         {frozenset({"essential-is-divine", "power-as-referent"})})
        self.assertFalse(r.common_bridges("shows-union"))

    def test_the_two_objections_are_independent(self):
        bridges = {"broad-exclusion", "power-as-referent"}
        self.assertEqual(r.read("op8", bridges=bridges)["divine-referent"], "both")
        self.assertEqual(r.read("op8", bridges=bridges, omit={"restriction"})["divine-referent"],
                         "supported")
        self.assertEqual(r.read("op8", bridges=bridges, omit={"same"})["divine-referent"],
                         "opposed")
        self.assertEqual(r.read("op8", bridges=bridges)["union-referent"], "open")
        self.assertEqual(r.read("op7", bridges=bridges)["divine-both"], "open")
        self.assertEqual(r.grounds("op8", "!divine-referent"),
                         {r.Grounds(frozenset({"restriction"}), frozenset({"broad-exclusion"}))})
        self.assertEqual(r.grounds("op8", "divine-both"),
                         {r.Grounds(frozenset({"same", "iron"}), frozenset())})

    def test_foreign_clause_and_unrecognized_choices(self):
        with self.assertRaises(ValueError):
            r.read("op7", omit={"iron"})
        with self.assertRaises(ValueError):
            r.read("op9", bridges={"union"})
        with self.assertRaises(ValueError):
            r.common_bridges("divine")

    def test_offline_dossier(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "casaubon.zip"
            package.build(path)
            with ZipFile(path) as archive:
                self.assertEqual(archive.read("Casaubon/sources/_reception/command-and-touch.json"),
                                 r.DOSSIER.read_bytes())
                for name in ("reception", "command-and-touch"):
                    self.assertIn(f"Casaubon/docs/history/{name}.md", archive.namelist())
