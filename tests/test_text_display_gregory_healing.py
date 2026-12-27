"""Keyboard navigation between the two Gregory previews on the reading desk."""

import unittest

from casaubon import catalog, reader


class GregorySelectionTests(unittest.TestCase):
    def test_home_and_end_preview_filtered_results_without_opening(self):
        hits = list(catalog.search(catalog.load(), "gregory"))
        self.assertEqual([(p.id, p.locator) for p in hits], [
            ("gregory-passion", "Contrast of flesh and divinity"),
            ("gregory-healing", "Maxim following the objection about a mindless human"),
        ])
        script = reader.render().partition("<script>")[2]
        handler = script.partition('matches.addEventListener("keydown", event => {')[2].partition("\n});")[0]
        guards = handler.partition("event.preventDefault()")[0]
        self.assertIn('if (event.key !== "Home" && event.key !== "End") return;', guards)
        self.assertIn("if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;", guards)
        self.assertIn("if (matches.disabled || event.isComposing) return;", guards)
        self.assertRegex(handler, (
            r'event\.preventDefault\(\);\s*'
            r'matches\.selectedIndex = event\.key === "Home" \? 0 : matches\.length - 1;\s*'
            r'matches\.dispatchEvent\(new Event\("input"\)\);'
        ))
        on_input = script.partition('matches.addEventListener("input", () => {')[2].partition("\n});")[0]
        self.assertIn("preview();", on_input)
        self.assertIn("matches.scrollIntoView", on_input)
        self.assertNotRegex(handler + on_input, r"openPassage\(|navigate\(|show\(")
