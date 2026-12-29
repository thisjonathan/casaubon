"""Does receiving life require the same grounds as explaining it?"""
from itertools import product
import unittest

from casaubon import reception as r


MIRACLES = {"girl", "nain"}
COMPARISON = {"rank-contact", "transfer-life"}
DIRECT = {"apply-property"}


class CyrilSourceTests(unittest.TestCase):
    def setUp(self):
        for name in ("read_cyril", "cyril_grounds"):
            self.assertTrue(callable(getattr(r, name, None)), name)

    def test_promise_and_explanation(self):
        baseline = {"life-by-touch": "supported", "life-through-flesh": "open",
                    "receives-life": "supported"}
        for choice in (set(), {"rank-contact"}, {"transfer-life"}):
            self.assertEqual(r.read_cyril(bridges=choice), baseline)
        self.assertEqual(r.read_cyril(omit={"promise"})["receives-life"], "open")
        for choice in (COMPARISON, DIRECT):
            self.assertEqual(r.read_cyril(bridges=choice, omit={"promise"}),
                             dict.fromkeys(baseline, "supported"))
            without = r.read_cyril(bridges=choice, omit=MIRACLES)
            self.assertEqual(without["life-by-touch"], "open")
            self.assertEqual(without["receives-life"], "supported")
            self.assertEqual(without["life-through-flesh"],
                             "supported" if choice == DIRECT else "open")

    def test_minimal_grounds(self):
        direct = r.Grounds(frozenset({"union"}), frozenset(DIRECT))
        routes = {r.Grounds(frozenset({story, "union"}), frozenset(COMPARISON))
                  for story in MIRACLES} | {direct}
        self.assertEqual(r.cyril_grounds("life-through-flesh"), routes)
        self.assertEqual(r.cyril_grounds("life-through-flesh", omit=MIRACLES), {direct})
        promise = r.Grounds(frozenset({"promise"}), frozenset())
        self.assertEqual(r.cyril_grounds("receives-life"), routes | {promise})

    def test_all_source_selections(self):
        clauses = MIRACLES | {"union", "promise"}
        inputs = sorted(clauses | COMPARISON | DIRECT)
        for mask in product((False, True), repeat=len(inputs)):
            selected = {key for key, keep in zip(inputs, mask) if keep}
            touch = "union" in selected and bool(selected & MIRACLES)
            explained = (touch and COMPARISON <= selected) or (
                "union" in selected and DIRECT <= selected)
            received = explained or "promise" in selected
            answers = r.read_cyril(bridges=selected - clauses, omit=clauses - selected)
            expected = {"life-by-touch": touch, "life-through-flesh": explained,
                        "receives-life": received}
            self.assertEqual(answers, {q: "supported" if yes else "open"
                                       for q, yes in expected.items()}, selected)

    def test_source_is_separate(self):
        self.assertEqual(tuple(r.acts()), ("op8", "op7", "pyrrhus", "op9"))
        self.assertEqual(r.QUESTIONS, ("life-by-touch", "divine-both", "human-activity",
                                       "shows-union", "union-referent", "divine-referent"))
        with self.assertRaises(ValueError):
            r.read("op8", bridges=DIRECT)
        with self.assertRaises(ValueError):
            r.read_cyril(bridges={"power-as-referent"})
        with self.assertRaises(ValueError):
            r.read_cyril(omit={"iron"})
        with self.assertRaises(ValueError):
            r.cyril_grounds("divine-both")
