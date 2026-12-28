"""Check the emitted keyboard navigation contract for the first catalog result."""

import unittest

from casaubon import reader
from tests.test_reader import snapshot


class AriusNavigationTests(unittest.TestCase):
    def test_open_focuses_card_before_tab_can_reach_open_b(self):
        page = reader.render()
        self.assertEqual(snapshot(page)[0]["passage"]["id"], "arius-ages")
        script = page.partition("<script>")[2]
        self.assertIn('navigate(pair.filter(Boolean).join(","), side);', script)
        # Enter on Open A, then Tab and Enter, must follow the card's ID link.
        # A queued hashchange would leave Open B next in the tab order.
        navigate = script.partition("function navigate(fragment, target) {")[2].partition("\n}")[0]
        self.assertRegex(
            navigate,
            r'if \(location\.hash\.slice\(1\) !== fragment\) \{\s*'
            r'history\.pushState\(null, "", "#" \+ fragment\);\s*\}\s*'
            r'focusAfterChange = target;\s*readAddress\(\);\s*$',
        )
