"""Ordered source projections over heterogeneous and empty products."""

import unittest
from itertools import product
from pathlib import Path


def sources(people):
    for arity in (1, 2):
        yield from product(people, repeat=arity)


def fibres(domains):
    image = {}
    for term in sources(tuple(product(*domains))):
        reports = tuple(zip(*term, strict=True))
        image.setdefault(reports, set()).add(term)
    return image


class UniformManyTests(unittest.TestCase):
    def test_indexed_image(self):
        domains = ("ab", "x", "123", "uv")
        image = fibres(domains)
        families = set(product(*(sources(d) for d in domains)))
        self.assertEqual(len(families), 864)
        self.assertLessEqual(image.keys(), families)
        for reports in families:
            uniform = all(len(r) == len(reports[0]) for r in reports)
            expected = {tuple(zip(*reports, strict=True))} if uniform else set()
            self.assertEqual(image.get(reports, set()), expected, reports)
        self.assertEqual(len(image), 12 + 144)
        ordered = (("b", "a"), ("x", "x"), ("1", "3"), ("u", "v"))
        self.assertEqual(image[ordered], {(("b", "x", "1", "u"), ("a", "x", "3", "v"))})
        self.assertNotIn((*ordered[:-1], ("u",)), image)

    def test_empty_index_and_empty_factor(self):
        self.assertEqual(fibres(()), {(): {((),), ((), ())}})
        self.assertEqual(fibres(("ab", "")), {})

    def test_article_tracks_indexed_result(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Origins.agda"
        guide = root / "docs/laws/Origins.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        source = module.read_text(encoding="utf-8")
        _, marker, body = source.partition("\nmodule IndexedSources where")
        self.assertTrue(marker, "Missing IndexedSources theorem")
        body = body.split("\nmodule ", 1)[0]
        article = guide.read_text(encoding="utf-8")
        for name in ("necessary", "reconstruct", "pairwise", "fromIndex", "emptyChoices",
                     "fromWeakEM", "toWeakEM"):
            self.assertRegex(body, rf"(?m)^ +{name} :")
            self.assertIn(f"`IndexedSources.{name}`", article)
