"""Check focus routing in the offline reader's emitted script."""

import unittest

from casaubon import reader


class ReaderHistoryTests(unittest.TestCase):
    def test_valid_fragment_reveals_already_focused_article(self):
        self.assertTrue(callable(getattr(reader, "render", None)))
        script = reader.render().split("<script>")[-1].split("</script>")[0]
        handler = script.partition("function readAddress(")[2].partition("\n}")[0]
        # History can restore the search scroll position while A still has focus.
        self.assertIn(
            'if (location.hash && valid) document.activeElement.scrollIntoView();',
            handler.partition(".focus();")[2],
        )

    def test_empty_fragment_history_returns_to_search(self):
        self.assertTrue(callable(getattr(reader, "render", None)))
        script = reader.render().split("<script>")[-1].split("</script>")[0]
        self.assertIn('window.addEventListener("hashchange", readAddress);', script)
        self.assertTrue(script.rstrip().endswith("readAddress();"))
        handler = script.partition("function readAddress(")[2].partition("\n}")[0]
        self.assertTrue(handler.startswith("hashChange)"), "missing hashchange event")
        self.assertIn("if (hashChange || focusAfterChange || location.hash)", handler)
        self.assertIn(
            'byId(focusAfterChange || (location.hash && valid ? "A" : "query")).focus();',
            handler,
        )
