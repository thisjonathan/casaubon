"""Check the missing-file feedback in the generated reading desk."""
import unittest
from pathlib import Path


class ReaderImportTests(unittest.TestCase):
    def test_missing_file_describes_focused_picker(self):
        self.assertTrue((Path(__file__).resolve().parents[1] / "casaubon/reader.py").is_file())
        from casaubon import reader

        self.assertTrue(callable(getattr(reader, "render", None)))
        page = reader.render()
        controls = page.partition('<fieldset id="listActions">')[2].partition("</fieldset>")[0]
        self.assertRegex(
            controls,
            r'<input type="file" id="listFile"[^>]*aria-describedby="listFileError"[^>]*>\s*'
            r'<div id="listFileError"></div>',
        )
        script = page.partition("<script>")[2]
        handler = script.partition('byId("importList").onclick')[2].partition("\n};")[0]
        missing = handler.partition("if (!file) {")[2].partition("return;")[0]
        message = "Choose a reading list file first."
        self.assertIn(f'byId("listFileError").textContent = "{message}";', missing)
        self.assertIn('byId("listFile").focus();', missing)
        self.assertNotIn("statusLine", missing)
        self.assertEqual(script.count(message), 1)
