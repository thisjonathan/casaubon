"""Keyboard selection in the reading desk's two-result Nicaea search."""

import unittest

from casaubon import reader
from tests.test_reader import snapshot


class AriusSelectionTests(unittest.TestCase):
    def test_tab_after_pagedown_rechecks_the_open_button_without_activation(self):
        script = reader.render().partition("<script>")[2]
        buttons = script.partition('for (const button of [byId("openA"), byId("openB")]) {')[2].partition("\n}")[0]
        self.assertIn('button.addEventListener("focus",', buttons)
        self.assertIn('button.addEventListener("blur", cancelReveal)', buttons)
        self.assertIn('button.addEventListener("keydown", cancelReveal)', buttons)
        self.assertIn('pendingReveal = reveal;', buttons)
        self.assertIn('document.addEventListener("scrollend", reveal)', buttons)
        self.assertRegex(buttons, (
            r'function reveal\(\) \{\s*if \(document.activeElement !== button\) return;\s*'
            r'const \{top, bottom\} = button\.getBoundingClientRect\(\);\s*'
            r'if \(top < 0 \|\| bottom > window.innerHeight\) button\.scrollIntoView'
        ))
        self.assertNotRegex(buttons, r"openPassage\(|\.click\(|\.focus\(|matches\.value")

    def test_rapid_selection_rechecks_focus_when_page_scroll_ends(self):
        # Plain End is handled locally. Native page scrolling (e.g. PageDown)
        # can still finish after type-ahead has updated the Nicene preview.
        script = reader.render().partition("<script>")[2]
        selection = script.partition("function preview()")[2].partition("function search()")[0]
        handler = selection.partition('matches.addEventListener("input", () => {')[2].partition("\n});")[0]
        reveal = handler.partition("function reveal() {")[2].partition("\n  }")[0]
        self.assertTrue(reveal.strip().startswith("if (document.activeElement !== matches) return;"))
        self.assertIn("matches.scrollIntoView", reveal)
        self.assertIn("cancelReveal();", handler)
        self.assertIn('reveal();', handler)
        self.assertIn('document.addEventListener("scrollend", reveal)', handler)
        self.assertIn('pendingReveal = reveal;', handler)
        self.assertIn('document.removeEventListener("scrollend", pendingReveal)', selection)
        self.assertIn('matches.addEventListener("blur", cancelReveal)', selection)
        self.assertIn('matches.addEventListener("keydown", cancelReveal)', selection)

    def test_end_then_n_reveals_focused_result_without_opening_it(self):
        page = reader.render()
        fields = ("id", "work", "edition", "locator", "excerpt", "gloss", "reading")
        passages = [row["passage"] for row in snapshot(page)]
        hits = [p for p in passages if any("nicaea-before" in p[f] for f in fields)]
        self.assertEqual([p["id"] for p in hits], ["arius-before", "nicaea-before"])

        # End and native type-ahead share the selection handler. Filtering
        # also calls preview() and must leave the searcher's viewport alone.
        script = page.partition("<script>")[2]
        selection = script.partition("function preview()")[2].partition("function search()")[0]
        handler = selection.partition('matches.addEventListener("input", () => {')[2].partition("\n});")[0]
        self.assertIn("preview();", handler)
        guard = handler.partition("if (document.activeElement !== matches) return;")
        self.assertNotIn("scrollIntoView", guard[0])
        self.assertIn("const {top} = matches.getBoundingClientRect();", guard[2])
        self.assertIn('const {bottom} = byId("preview").getBoundingClientRect();', guard[2])
        self.assertLess(handler.index("preview();"), handler.index("const {bottom}"))
        self.assertNotRegex(handler, r"openPassage\(|\.click\(|\.focus\(")
        self.assertIn(
            'if (top < 0 || bottom > window.innerHeight) matches.scrollIntoView({block:"center"});',
            guard[2],
        )
        search = script.partition("function search()")[2].partition("\n}")[0]
        self.assertIn("preview();", search)
        self.assertNotIn("scrollIntoView", search)
        self.assertNotIn("scrollIntoView", selection.partition("matches.addEventListener")[0])
