"""Bounded ground questions over the dialogue signature."""
from itertools import product
import unittest
from unittest.mock import patch

from casaubon import terms
from casaubon.corpus import PREDS, SORTS


class GroundingTests(unittest.TestCase):
    def test_signature_in_declaration_order(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        for head, domain in PREDS.items():
            with self.subTest(head=head):
                expected = [head + ("(" + ",".join(args) + ")" if args else "")
                            for args in product(*(SORTS[s] for s in domain))]
                page = terms.GroundAtoms(head, bindings={}, limit=len(expected))
                self.assertEqual((page.total, page.truncated), (len(expected), False))
                self.assertEqual(list(map(str, page)), expected)
                self.assertEqual(list(page), [terms.parse_claim(s).atom for s in expected])
                signed = terms.GroundAtoms(head, signs=(True, False, True),
                                           limit=2 * len(expected))
                self.assertEqual(list(signed), [terms.parse_claim(prefix + s)
                                                for s in expected for prefix in ("", "!")])

    def test_partial_bindings_and_limits(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        page = terms.GroundAtoms("count", bindings={1: "naturalwills"},
                                 signs=(False, True), limit=3)
        self.assertEqual((page.total, page.truncated), (6, True))
        self.assertEqual(list(map(str, page)), [
            "count(naturalwills,one)", "!count(naturalwills,one)", "count(naturalwills,two)"])
        axes = terms.GroundAtoms("count", bindings={2: "one"}, limit=100)
        self.assertEqual(list(map(str, axes)), [f"count({a},one)" for a in SORTS["Axis"]])
        fixed = terms.GroundAtoms("born", bindings={3: "human", 2: "mary", 1: "child"},
                                  signs=(True,), limit=2)
        self.assertEqual(list(map(str, fixed)), ["!born(child,mary,human)"])
        for signs, limit, total, truncated in [((), 1, 0, False), (None, 0, 1, True)]:
            empty = terms.GroundAtoms("fusion", signs=signs, limit=limit)
            self.assertEqual((list(empty), empty.total, empty.truncated), ([], total, truncated))

    def test_live_domains(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        with patch.dict(SORTS, Number=("three", "one")):
            page = terms.GroundAtoms("count", bindings={1: "personalwills"}, limit=2)
            self.assertEqual(list(map(str, page)),
                             ["count(personalwills,three)", "count(personalwills,one)"])
        with patch.dict(SORTS, Number=()):
            for bindings in ({}, {2: "one"}):
                page = terms.GroundAtoms("count", bindings=bindings, limit=1)
                self.assertEqual((list(page), page.total, page.truncated), ([], 0, False))

    def test_one_shot_domain_rejected_without_consumption(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        for options in ({"limit": 1}, {"limit": 0},
                        {"limit": 1, "bindings": {1: "one"}, "signs": (0,)}):
            selection = iter(("word",))
            with self.subTest(options=options), patch.dict(SORTS, Person=selection):
                with patch.object(terms, "Atom") as atom:
                    with self.assertRaisesRegex(ValueError, "Person.*reusable"):
                        terms.GroundAtoms("proceeds", **options)
                    atom.assert_not_called()
                self.assertEqual(next(selection, None), "word")

        with patch.dict(SORTS, Person=("word",)):
            page = terms.GroundAtoms("proceeds", limit=1)
            self.assertEqual((page.total, page.truncated, list(map(str, page))),
                             (1, False, ["proceeds(word,word)"]))
        with patch.dict(SORTS, Person=()):
            page = terms.GroundAtoms("proceeds", limit=1)
            self.assertEqual((page.total, page.truncated, list(page)), (0, False, []))

    def test_wrapped_iterator_must_be_fresh_for_each_traversal(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))

        class SharedIterator:
            def __init__(self):
                self.stored = iter(("word",))

            def __iter__(self):
                return self.stored

        class FreshIterator:
            def __iter__(self):
                return iter(("word",))

        for limit in (1, 0):
            selection = SharedIterator()
            with self.subTest(limit=limit), patch.dict(SORTS, Person=selection):
                with self.assertRaisesRegex(ValueError, "Person.*reusable"):
                    terms.GroundAtoms("proceeds", limit=limit)
                self.assertEqual(next(selection.stored, None), "word")

        with patch.dict(SORTS, Person=FreshIterator()):
            page = terms.GroundAtoms("proceeds", limit=1)
            self.assertEqual((page.total, page.truncated, list(map(str, page))),
                             (1, False, ["proceeds(word,word)"]))

    def test_iterator_error_explains_how_to_reuse_the_selection(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        for head, options, expected in (
            ("proceeds", {}, "proceeds(word,word)"),
            ("god", {"bindings": {1: "one"}, "signs": (0,)}, "god(word)"),
        ):
            selection = iter(("word",))
            with self.subTest(head=head), patch.dict(SORTS, Person=selection):
                with self.assertRaisesRegex(ValueError, r"Person.*reusable.*tuple\(selection\)"):
                    terms.GroundAtoms(head, limit=1, **options)
                SORTS["Person"] = tuple(selection)
                self.assertEqual(SORTS["Person"], ("word",))
                page = terms.GroundAtoms(head, limit=1)
                self.assertEqual((page.total, page.truncated, list(map(str, page))),
                                 (1, False, [expected]))

    def test_repeated_domain_names_count_once(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        with patch.dict(SORTS, Faculty=("intellect", "intellect")):
            for options in ({}, {"bindings": {1: "intellect"}}):
                with self.subTest(options=options):
                    page = terms.GroundAtoms("healed", limit=1, **options)
                    self.assertEqual((page.total, page.truncated, list(map(str, page))),
                                     (1, False, ["healed(intellect)"]))

        with patch.dict(SORTS, Number=("three", "three", "one")):
            expected = ["count(naturalwills,three)", "!count(naturalwills,three)",
                        "count(naturalwills,one)", "!count(naturalwills,one)"]
            for limit in (3, 4):
                with self.subTest(limit=limit):
                    page = terms.GroundAtoms("count", bindings={1: "naturalwills"},
                                             signs=(True, False), limit=limit)
                    self.assertEqual((page.total, page.truncated), (4, limit < 4))
                    self.assertEqual(list(map(str, page)), expected[:limit])

    def test_invalid_live_domain_rejected_before_iteration(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        self.assertNotIn("four", terms.TERM_SORT)
        for name, code, actual in (("four", "unknown_term", None),
                                   ("naturalwills", "wrong_sort", "Axis")):
            with self.subTest(name=name), patch.dict(SORTS, Number=SORTS["Number"] + (name,)):
                with self.assertRaises(terms.SortError) as caught:
                    terms.GroundAtoms("count", bindings={1: "naturalwills"}, limit=4)
                error = caught.exception
                self.assertEqual((error.code, error.head, error.position, error.expected,
                                  error.actual, error.value),
                                 (code, "count", 2, "Number", actual, name))
                self.assertIn(f"count argument 2 needs Number, got {name}", str(error))

    def test_invalid_filters_even_at_zero(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        for head, bindings, code in [
            ("missing", {}, "unknown_predicate"), ("fusion", {1: "word"}, "position"),
            ("born", {0: "word"}, "position"), ("born", {True: "word"}, "position"),
            ("count", {3: "two"}, "position"), ("count", {1: "one"}, "wrong_sort"),
            ("count", {2: "personalwills"}, "wrong_sort"), ("god", {1: "zzz"}, "unknown_term"),
            ("god", {1: []}, "unknown_term"),
        ]:
            with self.subTest(head=head, bindings=bindings), self.assertRaises(terms.SortError) as cm:
                terms.GroundAtoms(head, bindings=bindings, signs=(), limit=0)
            self.assertEqual((cm.exception.code, cm.exception.head, cm.exception.position),
                             (code, head, next(iter(bindings), None)))
        for limit in (-1, True, 1.5, None):
            self.assertRaises(ValueError, terms.GroundAtoms, "fusion", limit=limit)
        for signs in ((0,), (None,), "!"):
            self.assertRaises(ValueError, terms.GroundAtoms, "fusion", signs=signs, limit=1)

    def test_large_product_constructs_only_requested_atoms(self):
        self.assertTrue(hasattr(terms, "GroundAtoms"))
        checked = terms.Atom.__post_init__
        seen = []

        def track(atom):
            seen.append(atom)
            self.assertLessEqual(len(seen), 2)
            checked(atom)

        with patch.dict(PREDS, wide=("Person",) * 32), patch.object(terms.Atom, "__post_init__", track):
            page = terms.GroundAtoms("wide", signs=(True, False), limit=3)
            self.assertEqual(page.total, 2 * len(SORTS["Person"]) ** 32)
            rows = iter(page)
            self.assertEqual(seen, [])
            first = next(rows)
            self.assertEqual(seen, [first.atom])
            second, third = rows
            self.assertEqual(seen, [first.atom, third.atom])
            self.assertEqual(second.atom, first.atom)
            self.assertEqual(third.atom.args[-1].name, SORTS["Person"][1])
