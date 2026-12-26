"""Check transcription and substring lookup in the generated reading desk."""
import json
import unittest
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from casaubon import catalog, reader
from tests.test_reader import snapshot


class ReaderTranscriptionTests(unittest.TestCase):
    def test_iota_expansion_is_optional_and_resettable(self):
        self.assertTrue(callable(getattr(reader, "render", None)))
        page = reader.render()
        self.assertIn('<label><input id="expandIota" type="checkbox" aria-describedby="iotaHelp">'
                      ' Expand Greek iota subscripts</label>', page)
        self.assertIn('<small id="iotaHelp">For lookup only', page)
        self.assertIn('<span lang="grc">ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ</span>', page)
        script = page.partition("<script>")[2]
        self.assertIn('const expandIota = byId("expandIota");', script)
        self.assertIn('[query, language, doc, grant, expandIota]) '
                      'input.addEventListener("input", search)', script)
        reset = script.partition('byId("reset").onclick')[2].partition("search();")[0]
        self.assertIn("expandIota.checked = false;", reset)

    def test_independent_iota_substrings_in_both_directions(self):
        self.assertTrue(callable(getattr(reader, "render", None)))
        page = reader.render()
        script = page.partition("<script>")[2]
        self.assertIn(r'const subscript = "\u0345";', script)
        self.assertIn('if (!expandIota.checked) return fold(text);', script)
        self.assertIn('text.normalize("NFD").split(subscript).map(fold).join(subscript)', script)
        self.assertIn('const needle = searchKey(query.value.trim());', script)
        self.assertIn('.some(field => contains(searchKey(field), needle))', script)
        self.assertIn('char === subscript && previous[j]', script)
        self.assertIn('q === subscript && row[j - 1]', script)
        self.assertIn('previous[j - 1] && letter(char) === letter(q)', script)
        self.assertIn('return char === subscript ? "ι" : char;', script)
        self.assertIn('add(card, "blockquote", p.excerpt)', script)

        passages = catalog.load()
        embedded = snapshot(page)
        self.assertEqual([row["passage"]["excerpt"] for row in embedded],
                         [p.excerpt for p in passages])
        for query, default, expanded in (
            ("ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ", [], ["nicaea-son"]),
            ("γεννηθη ἤτοι ΚΤΙΣΘΗΙ", [], ["arius-before"]),
            ("γεννηθηι ἤτοι κτισθη ἢ", [], ["arius-before"]),
            # A query subscript matches the written iota in καὶ.
            ("κᾳ πρὶν γεννηθηι", [], ["arius-before"]),
            ("γεννηθη ἤτοι κτισθη", ["arius-before"], ["arius-before"]),
            ("γεννηθη  ἤτοι κτισθηι", [], []),
            ("ὁμοούσιον τῷ πατρὶι", [], []),
            ("ὁμοούσιον, τῷ", [], []),
        ):
            with self.subTest(query=query):
                self.assertEqual([p.id for p in catalog.search(passages, query)], default)
                self.assertEqual([p.id for p in catalog.search(passages, query, caseless=True)],
                                 expanded)

    def test_transcription_preserves_consecutive_spaces_and_wraps(self):
        self.assertTrue(callable(getattr(reader, "render", None)))
        passage = next(p for p in catalog.load() if p.id == "nicaea-son")
        with TemporaryDirectory() as folder:
            path = Path(folder) / "catalog.json"
            path.write_text(json.dumps([{**asdict(passage), "excerpt": "x  y"}]), encoding="utf-8")
            with patch.object(catalog, "load", return_value=catalog.load(path)):
                page = reader.render()

        row, = snapshot(page)
        self.assertEqual(row["passage"]["excerpt"], "x  y")
        self.assertIn('add(card, "blockquote", p.excerpt)', page)
        style = page.partition("<style>")[2].partition("</style>")[0]
        self.assertRegex(style, r"(?m)^blockquote\s*\{[^}]*\bwhite-space:\s*pre-wrap\s*[;}]")
