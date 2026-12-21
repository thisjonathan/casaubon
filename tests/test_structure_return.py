"""Study 14. Compare independent choices of time with one shared time."""

import re
import unittest

from casaubon.registry import ROOT
from casaubon.theory import compatible


def common_times(rows):
    choices = compatible([{"time": t} for t in row] for row in rows)
    return {dict(choice)["time"] for choice in choices}


class RestorationTimes(unittest.TestCase):
    def test_persistence_and_relapse(self):
        # The same first recoveries can have disjoint or overlapping futures.
        temporary = ({0}, {1})
        self.assertTrue(all(temporary))
        self.assertEqual(common_times(temporary), set())
        self.assertEqual(common_times(({0, 1}, {1})), {1})
        # A common instant need not be a permanent recovery.
        self.assertEqual(common_times(({0, 1}, {1, 2})), {1})
        self.assertFalse(all(2 in row for row in ({0, 1}, {1, 2})))

    def test_study_bound_and_countermodel(self):
        study = ROOT / "docs/studies/14-restoration.md"
        self.assertTrue(study.is_file())
        prose = " ".join(study.read_text(encoding="utf-8").split())
        self.assertIn(r"U \iff \exists B\in\mathbb N\;\forall x\in X,\ h(x)\le B", prose)
        # Read the two proposed schedules as data. Compare the first common
        # time computed by joining rows with the bound on individual times.
        self.assertIn(r"$h(n)=n$", prose)
        caps = re.findall(r"\$h\(n\)=\\min\(n,(\d+)\)\$", prose)
        self.assertEqual(caps, ["2"])
        growing = range(6)
        bounded = tuple(min(n, int(caps[0])) for n in growing)
        for schedule in (growing, bounded):
            for size in range(1, 7):
                starts = schedule[:size]
                rows = [set(range(t, 6)) for t in starts]
                self.assertTrue(all(rows))
                self.assertEqual(common_times(rows), set(range(max(starts), 6)))
        # For each proposed deadline, adding the next person defeats it
        # in the first schedule. In the second, deadlines from 2 survive.
        offsets = re.findall(r"\$n=B\+(\d+)\$", prose)
        self.assertEqual(offsets, ["1"])
        for deadline in range(5):
            people = range(deadline + 2)
            late = deadline + int(offsets[0])
            self.assertEqual([x for x in people if growing[x] > deadline], [late])
            self.assertEqual(all(bounded[x] <= deadline for x in people), deadline >= 2)
