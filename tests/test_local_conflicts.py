"""Whole-document repairs, checked against independently rebuilt survivor graphs."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
import json
import unittest
from unittest.mock import patch

from casaubon import conflicts
from casaubon.dialogue import clashes, close
from casaubon.provenance import build_graph
from casaubon.registry import DOCS


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(conflicts, "repairs"))

    def test_protection_and_cutoff(self):
        docs = ["Arius", "381", "325", "325"]
        def run(limit, protected=()):
            return conflicts.repairs(docs=docs, protected=protected, max_checks=limit)

        first = run(1, ["325"])
        self.assertTrue(first["truncated"])
        self.assertEqual(first["repairs"], [])
        self.assertEqual(first["unavoidable"], [])
        partial = run(2, ["325"])
        self.assertTrue(partial["truncated"])
        self.assertEqual(partial["repairs"], [
            {"drop": ["Arius"], "keep": ["325", "381"]}])
        complete = run(3, ["325"])
        self.assertFalse(complete["truncated"])
        self.assertEqual(complete["checked"], 3)
        self.assertEqual(complete["repairs"], partial["repairs"])
        fixed = run(1, ["Arius", "325"])
        self.assertEqual(fixed["unavoidable"], ["priorabsence(word)"])
        self.assertFalse(fixed["truncated"])
        self.assertEqual(fixed["repairs"], [])
        clean = conflicts.repairs(docs=["325", "381"], max_checks=1)
        self.assertEqual(clean["baseline"], [])
        self.assertEqual(clean["repairs"], [{"drop": [], "keep": ["325", "381"]}])
        self.assertFalse(clean["truncated"])

    def test_all_clashes_and_different_sizes(self):
        # Synthetic duplicate attribution, only for this test.
        with patch.dict(DOCS, {"Copy": DOCS["Arius"]}):
            docs = ["Arius", "Copy", "325", "681", "2014"]
            trial = "count(naturalwills,one)"
            result = conflicts.repairs(docs=docs, assumptions=[("One", trial)], max_checks=31)
            self.assertEqual(result["baseline"], [
                trial, "count(naturalwills,two)", "priorabsence(word)"])
            self.assertEqual([r["drop"] for r in result["repairs"]],
                             [["2014", "325", "681"], ["2014", "681", "Arius", "Copy"]])
            for row in result["repairs"]:
                self.assertEqual(row["keep"], sorted(set(docs) - set(row["drop"])))
                self.assertFalse(clashes(build_graph(row["keep"], {trial: "One"})))
                for size in range(len(row["drop"])):
                    for smaller in combinations(row["drop"], size):
                        self.assertTrue(clashes(close(set(docs) - set(smaller), {trial: "One"})))

    def test_cli_and_validation(self):
        args = ["--repairs", "--doc", "325", "--doc", "Arius", "--protect", "325",
                "--max-checks", "1"]
        output = StringIO()
        with redirect_stdout(output):
            conflicts.main(args + ["--json"])
        self.assertEqual(json.loads(output.getvalue())["repairs"],
                         [{"drop": ["Arius"], "keep": ["325"]}])
        for options in (dict(protected=["381"]), dict(max_checks=True),
                        dict(assumptions=[("Bad", "mind(icon)")])):
            with self.assertRaises(ValueError):
                conflicts.repairs(**(dict(docs=["325"], max_checks=1) | options))
