"""Which part of the argument assigns essential activity to the flesh?"""
from itertools import product
import unittest

from casaubon import reception as r


class FleshAttributionTests(unittest.TestCase):
    def setUp(self):
        self.compare = getattr(r, "flesh_attribution", None)
        self.assertTrue(callable(self.compare), "missing flesh_attribution")

    def test_three_warrants(self):
        for personal, proper, division in product((False, True), repeat=3):
            omit = {"union", "restriction"}
            if not personal:
                omit.add("possessive")
            if not proper:
                omit.add("proper-acts")
            if not division:
                omit.add("division")
            with self.subTest(omit=omit):
                self.assertEqual(self.compare("op7", omit=omit), {
                    "direct": "open",
                    "permissive": "supported" if personal else "open",
                    "relative": "supported" if personal and proper else "open",
                    "contextual": "supported" if personal and proper and division else "open",
                })

    def test_evidence_stays_local(self):
        keys = ("direct", "permissive", "relative", "contextual")
        silent = dict.fromkeys(keys, "open")
        self.assertEqual(self.compare("op7", omit={"coworker"}), silent)
        self.assertEqual(self.compare("op8"), dict.fromkeys(keys, "supported"))
        self.assertEqual(self.compare("op8", omit={"human"}), silent)
        for work in ("pyrrhus", "op9"):
            self.assertEqual(self.compare(work), silent)
        for work in ("op8", "pyrrhus", "op9"):
            for key in ("possessive", "proper-acts", "division", "coworker"):
                with self.assertRaises(ValueError):
                    self.compare(work, omit={key})
            self.assertEqual(r.read(work, trial=True, bridges={"essential-is-human"})
                             ["flesh-essential"], "open")

    def test_whole_clause_survives(self):
        self.compare("op7", omit={"possessive", "proper-acts"})
        alone = {"division", "union", "restriction"}
        self.assertEqual(r.read("op7", omit=alone)["life-by-touch"], "supported")
        self.assertEqual(r.grounds("op7", "life-by-touch"),
                         {r.Grounds(frozenset({"coworker"}), frozenset())})
        self.assertEqual(r.read("op7", trial=True, bridges={"essential-is-human"})
                         ["flesh-essential"], "supported")
        with self.assertRaises(ValueError):
            r.read("op7", omit={"proper-acts"})
