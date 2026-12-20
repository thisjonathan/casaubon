"""Check focus routing in the offline reader's emitted script."""

import unittest

from casaubon import reader


class ReaderHistoryTests(unittest.TestCase):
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
