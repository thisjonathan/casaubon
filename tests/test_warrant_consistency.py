"""Hold the reading fixed while interchanging the two early Opuscula."""
from itertools import product
import unittest

from casaubon import reception as r


DOSSIER = ("op8", "op7", "pyrrhus", "op9")
REVERSED = ("op7", "op8", "pyrrhus", "op9")
YES, OPEN = "supported", "open"


class EarlyOrderTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(r, "early_orders", None)))

    def test_article_and_all_ordinary_permissions(self):
        # Direct reading of the six rows, independent of read and the rule engine.
        self.assertEqual(tuple(r.acts()), DOSSIER)
        names = ("essential-is-divine", "lesson-as-referent",
                 "power-as-referent", "broad-exclusion")
        self.assertEqual(set(names), set(r.BRIDGES))
        for flags in product((False, True), repeat=4):
            divine, lesson, power, broad = flags
            permissions = [name for name, on in zip(names, flags) if on]

            def reference(efficacy):
                if power and efficacy:
                    return "both" if broad else YES
                return "opposed" if broad else OPEN

            expected = {
                "life-by-touch": (YES,) * 4,
                "divine-both": (YES, YES if divine else OPEN, YES, YES),
                "human-activity": (YES,) * 4,
                "shows-union": (YES, YES, OPEN, OPEN),
                "union-referent": (YES if lesson else OPEN,) * 2 + (OPEN, OPEN),
                "divine-referent": (reference(True), reference(divine), YES, YES),
            }
            with self.subTest(permissions=permissions):
                rows = r.early_orders(bridges=iter(permissions))
                self.assertEqual(set(rows), {DOSSIER, REVERSED})
                self.assertEqual(rows[DOSSIER], expected)
                self.assertEqual(rows[REVERSED], {
                    q: (b, a, c, d) for q, (a, b, c, d) in expected.items()
                })
                varying = {q for q in expected if rows[DOSSIER][q] != rows[REVERSED][q]}
                predicted = set()
                if not divine:
                    predicted.add("divine-both")
                    if power:
                        predicted.add("divine-referent")
                self.assertEqual(varying, predicted)

    def test_suspending_the_iron_removes_the_apparent_recovery(self):
        for row in r.early_orders(trial=True).values():
            self.assertEqual(row["divine-both"], (OPEN, OPEN, YES, YES))
            self.assertEqual(row["union-referent"], (OPEN,) * 4)
        with self.assertRaises(ValueError):
            r.early_orders(trial=True, bridges={"essential-is-human", "essential-is-divine"})
