"""Recover a reading when the copy does not identify its editorial mapping."""

from itertools import combinations, product
import unittest

from casaubon.dialogue import PHRASES
from casaubon.language import parse_phrase
from casaubon.registry import DOCS, ROOT
from tests.test_observations import derive


def distance(left, right):
    return sum(x != y for x, y in zip(left, right, strict=True))


class SeparationTests(unittest.TestCase):
    def test_unreported_withdrawal(self):
        # Synchronous signed closure. Only the affected document needs recomputing.
        base = {key: derive(doc.claims) for key, doc in DOCS.items()}
        tables = {None: base}
        for key, doc in DOCS.items():
            for grant in doc.claims:
                tables[key, grant] = base | {key: derive(set(doc.claims) - {grant})}
        self.assertEqual((len(base), len(tables)), (22, 115))

        def records(query):
            return {choice: tuple((query in row, "!" + query in row)
                                  for row in table.values())
                    for choice, table in tables.items()}

        rows = []
        for phrase in PHRASES:
            readings = parse_phrase(phrase).readings
            for a, b in combinations(readings, 2):
                left, right = (records(str(readings[label])) for label in (a, b))
                original = distance(left[None], right[None])
                shared = min(distance(left[k], right[k]) for k in tables)
                hidden = min(distance(x, y) for x, y in
                             product(set(left.values()), set(right.values())))
                rows.append(f"| {phrase} | {a} / {b} | {original} | {shared} | {hidden} |")
        self.assertEqual((len(PHRASES), len(rows)), (7, 11))

        # Erase Cairo directly, without using the distance criterion.
        fusion = records("fusion")
        number = records("count(natures,one)")
        i = tuple(base).index("2014")

        def erase(record):
            return record[:i] + record[i + 1:]

        # Negative control including baseline and every common withdrawal.
        for choice in tables:
            self.assertNotEqual(erase(fusion[choice]), erase(number[choice]), choice)
        x = fusion["Vincent14", "!fusion"]
        y = number["681", "count(natures,two)"]
        self.assertEqual((x[i], y[i]), ((False, True), (False, False)))
        self.assertEqual(erase(x), erase(y))
        for key, answer in zip(base, y, strict=True):
            self.assertEqual(answer, (False, key in {"451", "553"}), key)

        guide = ROOT / "docs/research/README.md"
        self.assertTrue(guide.is_file())
        article = guide.read_text(encoding="utf-8")
        self.assertIn("\n".join(rows), article)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_synthesis", article)
