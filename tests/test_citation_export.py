"""One document, both signs, and only the excerpts used by the selected proof."""
from dataclasses import replace
from hashlib import sha256
from html import escape, unescape
from importlib.util import find_spec
import re
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import catalog, dialogue
from casaubon.commands import command_inventory
from casaubon.registry import ROOT
from casaubon.terms import SortError


class CitationExportTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.citation_export"))
        from casaubon import citation_export
        self.assertTrue(callable(getattr(citation_export, "render", None)))
        self.render = citation_export.render
        self.export = citation_export

    def paired_renderer(self):
        self.assertTrue(callable(getattr(self.export, "render_pair", None)),
                        "citation_export.render_pair must be callable")
        return self.export.render_pair

    def visible_pair(self, document, claim):
        text, page = self.paired_renderer()(document, claim)
        self.assertEqual(text, self.render(document, claim))
        self.assertEqual(page, self.render(document, claim, html=True))
        self.assertIn("@media print", page)
        self.assertNotRegex(page.lower(), r"<(?:details|script|summary)\b")
        visible = unescape(re.sub(r"<[^>]+>", "", page.split("<main>", 1)[1]))
        lines = [line for line in visible.splitlines() if line]
        self.assertEqual(lines, [line for line in text.splitlines() if line])
        return text, "\n".join(lines)

    def test_pair_selects_once_and_escapes_only_html(self):
        render_pair = self.paired_renderer()
        passage = next(p for p in catalog.load() if p.id == "leo-cross")
        data = '</span><img src="x">&'
        with patch.object(catalog, "load", return_value=[replace(passage, excerpt=data)]) as load, \
                patch.object(dialogue, "close", wraps=dialogue.close) as close:
            text, page = render_pair("Leo28", "suffered(word,human)")
        close.assert_called_once_with(("Leo28",))
        load.assert_called_once_with()
        self.assertIn(data, text)
        self.assertIn(escape(data), page)
        self.assertNotIn("<img", page)
        guide = ROOT / "docs/citation-export/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn('render_pair("Leo28", "suffered(word,human)")', guide.read_text("utf-8"))

    def test_pair_leo_registry_and_edition(self):
        p = next(p for p in catalog.load() if p.id == "leo-cross")
        for output in self.visible_pair("Leo28", "crucified(word,human)"):
            for line in (
                "Step 1 · Direct grant · crucified(word,human)",
                "Grant locator · Letter 28 to Flavian, V, opening paragraph",
                "Document URL · https://www.newadvent.org/fathers/3604028.htm",
                "Catalog · leo-cross",
                "Transcription · Et rursum Filius Dei crucifixus dicitur ac sepultus",
                "Excerpt locator · V, opening paragraph",
                "Edition URL · https://la.wikisource.org/wiki/Epistola_ad_Flavianum",
                f"Edition · {p.edition}", f"Gloss · {p.gloss}", f"Editorial reading · {p.reading}",
            ):
                self.assertIn(line, output.splitlines())

    def test_pair_suffering_depends_on_witness(self):
        for code in ("Leo28", "553"):
            for output in self.visible_pair(code, "suffered(word,human)"):
                self.assertIn("Step 2 · Inference · suffered(word,human)", output)
                self.assertIn("Rule · cross ·", output)
                self.assertIn("Premises · Step 1 · crucified(word,human)", output)
                if code == "553":
                    self.assertIn("Grant locator · Anathema 10", output)
                    self.assertIn("UNCOVERED · No linked excerpt", output)
                    self.assertNotIn("leo-cross", output)
                    self.assertNotIn("Transcription ·", output)
                else:
                    self.assertIn("Catalog · leo-cross", output)
        for output in self.visible_pair("Cyril12", "suffered(word,human)"):
            self.assertIn("Step 1 · Direct grant · suffered(word,human)", output)
            self.assertIn("Catalog · cyril-cross", output)
            self.assertNotIn("Inference ·", output)
            self.assertNotIn("crucified(word,human)", output)

    def test_pair_silence_and_denial(self):
        for output in self.visible_pair("Nestorius", "theotokos(mary)"):
            self.assertIn("OPEN · theotokos(mary)", output)
            self.assertEqual(output.count("absent in this fragment"), 2)
            self.assertNotIn("UNCOVERED", output)
            self.assertIn("No Agda certificate is issued", output)
        for output in self.visible_pair("325", "!created(word)"):
            self.assertIn("SUPPORTED · !created(word)", output)
            self.assertIn("Step 1 · Direct grant · !created(word)", output)
            self.assertIn("! marks signed denial", output)
            self.assertLess(output.index("\nnicaea-son\n"), output.index("\nnicaea-latin\n"))

    def test_reviewed_cli_bytes_and_guide(self):
        name = "casaubon.citation_export"
        rows = {r["name"]: r for r in command_inventory()}
        self.assertIn(name, rows)
        self.assertEqual(rows[name]["formats"], ("text", "html"))
        path = ROOT / rows[name]["guide"]
        self.assertTrue(path.is_file())
        guide = path.read_text("utf-8")
        self.assertIn("citation-export/README.md", (ROOT / "docs/README.md").read_text("utf-8"))
        output = subprocess.check_output(
            [sys.executable, "-B", "-m", name, "325", "created(word)", "--html"], cwd=ROOT)
        digest = "268400e82b60e2c9afdf3e27858bd33c368c8a515117ea0b6f77df61a3011eee"
        self.assertEqual(sha256(output).hexdigest(), digest)
        self.assertIn(digest, guide)
        self.assertIn("159.0.8154.108", guide)
        self.assertIn("325 'created(word)' --html", guide)

    def test_cli_claim_diagnostics_and_recovery(self):
        cases = (
            ("Leo28", "suffered(,human)", "suffered argument 1 needs Person, got  "
             "(unknown term). [empty argument: '']"),
            ("Leo28", "suffered(wo\u200brd,human)",
             r"suffered argument 1 needs Person, got wo\u200brd (unknown term)."),
            ("Leo28", "suffered(wo\nrd,human)",
             r"suffered argument 1 needs Person, got wo\nrd (unknown term)."),
            ("Leo28", r"suffered(wo\u200brd,human)",
             r"suffered argument 1 needs Person, got wo\\u200brd (unknown term)."),
            ("Leo28", r"suffered(wo\nrd,human)",
             r"suffered argument 1 needs Person, got wo\\nrd (unknown term)."),
            ("Leo82", "suffered(human,word)",
             "Unknown document 'Leo82'. Run python3 -m casaubon list."),
            ("Leo28", "suffered(human,word)",
             "suffered argument 1 needs Person, got human (Nature)."),
        )
        command = [sys.executable, "-B", "-m", "casaubon.citation_export"]
        for flags, digest in (
            ([], "cc7a2e91a7ac3e355300fe10ff829a3fcb8930c6327527cc67e50d73cd243f45"),
            (["--html"], "79c90af3bd185c5eea463254b906a42e7116f8d1733a2ecbb847bb60c9297804"),
        ):
            for document, claim, message in cases:
                with self.subTest(flags=flags, document=document, claim=claim):
                    result = subprocess.run([*command, document, claim, *flags],
                                            cwd=ROOT, capture_output=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b"")
                    self.assertEqual(result.stderr.partition(b": error: ")[2],
                                     (message + "\n").encode("utf-8"))
                    if document == "Leo28":
                        with self.assertRaises(SortError) as error:
                            self.render(document, claim, html=bool(flags))
                        payload = result.stderr.partition(b": error: ")[2].decode("utf-8")
                        self.assertEqual(payload.splitlines(), [error.exception.diagnostic()])
            with self.subTest(flags=flags, recovery=True):
                result = subprocess.run([*command, "Leo28", "suffered(word,human)", *flags],
                                        cwd=ROOT, capture_output=True)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stderr, b"")
                self.assertEqual(sha256(result.stdout).hexdigest(), digest)

    def test_renderers_preserve_claim_exceptions(self):
        def render_html(document, claim):
            return self.render(document, claim, html=True)

        for render in (self.render, self.paired_renderer(), render_html):
            with self.assertRaises(SortError) as error:
                render("Leo28", "suffered(wo\nrd,human)")
            self.assertEqual(error.exception.value, "wo\nrd")
            self.assertIn("wo\nrd", str(error.exception))
            for value in ("", "wo\u200brd"):
                with self.subTest(renderer=render.__name__, value=value):
                    with self.assertRaises(SortError) as error:
                        render("Leo28", f"suffered({value},human)")
                    self.assertEqual(error.exception.value, value)
                    self.assertEqual(error.exception.position, 1)
                    self.assertEqual(str(error.exception),
                                     f"suffered argument 1 needs Person, got {value} (unknown term).")
            with self.assertRaisesRegex(ValueError, "Unknown document 'Leo82'"):
                render("Leo82", "suffered(human,word)")

    def test_two_editions_one_signed_step(self):
        text = self.render("325", "!created(word)")
        self.assertIn("SUPPORTED · !created(word)", text)
        self.assertIn("Catalog · nicaea-son, nicaea-latin", text)
        self.assertEqual(text.count("Direct grant · Step 1 · !created(word)"), 2)
        self.assertNotIn("Step 2", text)
        self.assertNotIn("nicaea-before", text)
        for p in catalog.load():
            if p.id in ("nicaea-son", "nicaea-latin"):
                for value in (p.language, p.work, p.locator, p.excerpt, p.gloss,
                              p.reading, p.edition, p.url):
                    self.assertIn(value, text)

    def test_inference_and_uncovered_leaves(self):
        text = self.render("Leo28", "suffered(word,human)")
        self.assertIn("Step 2 · Inference · suffered(word,human)", text)
        self.assertIn("Rule · cross ·", text)
        self.assertIn("Premises · Step 1 · crucified(word,human)", text)
        self.assertIn("leo-cross", text)
        self.assertNotIn("cyril-cross", text)
        text = self.render("431", "theotokos(mary)")
        self.assertIn("Question · theotokos(mary) — Step 5", text)
        self.assertIn("Premises · Step 3 · born(word,mary,human), Step 4 · god(word)", text)
        self.assertEqual(text.count("UNCOVERED"), 3)
        self.assertNotIn("cyril-birth", text)

    def test_open_and_invalid_inputs(self):
        for html in (False, True):
            result = self.render("Nestorius", "theotokos(mary)", html=html)
            self.assertIn("OPEN · theotokos(mary)", result)
            self.assertEqual(result.count("absent in this fragment"), 2)
            for token in ("UNCOVERED", "Step 1", "<article>"):
                self.assertNotIn(token, result)
        with self.assertRaises(ValueError):
            self.render("325 Arius", "created(word)")
        with self.assertRaises(ValueError):
            self.render("325", "created(human)")

    def test_html_treats_metadata_as_text(self):
        p = next(p for p in catalog.load() if p.id == "leo-cross")
        data = '</span><img src="x">&'
        with patch.object(catalog, "load", return_value=[replace(
                p, language=data, excerpt=data, edition=data, reading=data)]):
            page = self.render("Leo28", "suffered(word,human)", html=True)
            self.assertIn(f'<span lang="{escape(data)}">{escape(data)}</span>', page)
            self.assertNotIn("<img", page)
            self.assertNotIn("<script", page)
            self.assertIn("break-before: page", page)
            self.assertIn(data, self.render("Leo28", "suffered(word,human)"))
