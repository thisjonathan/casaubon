"""Check the rendered keyboard handler for a selection during PageDown."""

import importlib.util
import unittest


class PatternAtlasKeyboardTests(unittest.TestCase):
    def test_selection_rechecks_visibility_after_page_scroll(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.pattern_atlas"))
        from casaubon import pattern_atlas

        self.assertTrue(callable(getattr(pattern_atlas, "render", None)))
        page = pattern_atlas.render()
        _, marker, tail = page.partition("control.onkeydown =")
        self.assertTrue(marker)
        handler = tail.partition("\n  };")[0]
        self.assertNotIn("PageDown", handler)
        # PageDown can still be animating while the control measures in view.
        self.assertRegex(handler, r'if \(control\.selectedIndex !== i\) change\(\);'
                         r'\s*keepVisible\(\);\s*if \(control\.selectedIndex !== i\) '
                         r'document\.addEventListener\("scrollend",keepVisible,\{once:true\}\)')
        # A later deliberate scroll must not pull the reader back.
        self.assertIn('document.removeEventListener("scrollend",keepVisible)', page)
        self.assertIn('control.addEventListener("keydown",cancelReveal)', page)
