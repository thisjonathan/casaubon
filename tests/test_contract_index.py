"""Protect saved passage links independently of the index's internal links."""

from hashlib import sha256
import unittest

from casaubon import index


class IndexContractTests(unittest.TestCase):
    def test_passage_digest_uses_exact_utf8_locator(self):
        # Only the readable slug may discard case (docs/index/README.md).
        locator = "Profession §1"
        expected = sha256(locator.encode("utf-8")).hexdigest()[:12]
        fragment = index.passage_id("325", locator)
        self.assertEqual(fragment.rsplit("-", 1)[-1], expected)
