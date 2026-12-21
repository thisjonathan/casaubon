"""Test both tables on a fixed set of three distinct persons."""

import unittest
from itertools import combinations
from pathlib import Path


class ProfileConflictTests(unittest.TestCase):
    def test_one_closed_table_suffices(self):
        generation = ("generation", ("Father",), "Son")
        single = ("procession", ("Father",), "Spirit")
        joint = ("procession", ("Father", "Son"), "Spirit")
        sole = {generation, single}
        together = {generation, joint}
        # Vary only the three listed facts. Closure forbids extra rows.
        rows = (generation, single, joint)
        models = [set(part) for size in range(4) for part in combinations(rows, size)]
        for left, right in ((sole, together), (together, sole)):
            self.assertEqual([m for m in models if left <= m <= left], [left])
            self.assertEqual([m for m in models if left <= m <= right], [])
        self.assertEqual([m for m in models if sole <= m and together <= m],
                         [{generation, single, joint}])

    def test_guide_names_the_checked_boundary(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Trinity.agda", "README.md", "All.agda"):
            self.assertTrue((agda / name).is_file(), name)
        self.assertIn("import Trinity", (agda / "All.agda").read_text().splitlines())
        source = (agda / "Trinity.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        _, header, body = source.partition("module ProfileConflict where")
        self.assertTrue(header, "Missing ProfileConflict namespace")
        section = guide.partition("[Trinity.ProfileConflict](Trinity.agda)")[2].partition("\n## ")[0]
        for name in ("determines", "incompatible", "admitsBoth"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`{name}`", section)
