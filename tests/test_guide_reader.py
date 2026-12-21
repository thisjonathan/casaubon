"""Follow the reading desk's Greek example to its two signed premises."""
import argparse
import json
import re
import shlex
import unittest
from contextlib import redirect_stdout
from io import StringIO

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


class ReaderGuideTests(unittest.TestCase):
    def assert_case_citation(self, guide, document, grant):
        book = DOCS[document]
        locator = book.claims[grant]
        path = ROOT / "sources" / book.case / "case.json"
        target = re.escape("../../" + path.relative_to(ROOT).as_posix())
        # Arius's locator follows the link. The council's is in the link label.
        marker = f"`{document}`,"
        citation = f"{marker} {locator}"
        prose_citation = re.compile(re.escape(citation) + r"\.(?: |$)")
        pattern = re.compile(r"\[([^\]]+)\]\(" + target + r"#L(\d+)-L(\d+)\)")
        links = []
        for paragraph in guide.split("\n\n"):
            paragraph = " ".join(paragraph.split())
            for match in pattern.finditer(paragraph):
                label, start, end = match.groups()
                # A later comparison cannot repair the first citation after the link.
                first = paragraph.find(marker, match.end())
                if label == citation or (
                    document == "Arius" and first != -1 and prose_citation.match(paragraph, first)
                ):
                    links.append((int(start), int(end)))
        self.assertEqual(len(links), 1, f"Expected one case link for {citation}")
        start, end = links[0]
        lines = path.read_text(encoding="utf-8").splitlines()
        self.assertTrue(1 <= start <= end <= len(lines), (start, end))
        cited = [line.strip().removesuffix(",") for line in lines[start - 1:end]]
        self.assertIn(f'{json.dumps(locator, ensure_ascii=False)}: [', cited, citation)
        self.assertIn(json.dumps(grant), cited, citation)

    def test_rejects_unsupported_section_in_arius_locator(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        extended = guide.replace("close of letter.", "close of letter §99.", 1)
        self.assertNotEqual(extended, guide)
        with self.assertRaisesRegex(AssertionError, "close of letter"):
            self.assert_case_citation(extended, "Arius", "priorabsence(word)")

    def test_later_arius_citation_cannot_mask_unsupported_section(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        masked = guide.replace(
            "close of letter.",
            "close of letter §99. Compare `Arius`, Church History I.4, close of letter.",
            1,
        )
        self.assertNotEqual(masked, guide)
        with self.assertRaisesRegex(AssertionError, "close of letter"):
            self.assert_case_citation(masked, "Arius", "priorabsence(word)")

    def test_rejects_nicene_denial_redirected_to_profession(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        for original, replacement in (
            ("[`325`, Closing anathemas §2]", "[`325`, Profession §1]"),
            ("case.json#L14-L16", "case.json#L8-L13"),
        ):
            with self.subTest(redirect=replacement):
                redirected = guide.replace(original, replacement, 1)
                self.assertNotEqual(redirected, guide)
                with self.assertRaisesRegex(AssertionError, "Closing anathemas §2"):
                    self.assert_case_citation(redirected, "325", "!priorabsence(word)")

    def test_later_nicene_citation_cannot_mask_profession_label(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        self.assert_case_citation(guide, "325", "!priorabsence(word)")
        redirected = guide.replace("[`325`, Closing anathemas §2]", "[`325`, Profession §1]", 1)
        self.assertIn("[`325`, Profession §1](../../sources/01-nicaea/case.json#L14-L16)", redirected)
        masked = redirected.replace(
            "supplies the denial directly.",
            "supplies the denial directly. Compare `325`, Closing anathemas §2.",
            1,
        )
        self.assertNotEqual(masked, redirected)
        with self.assertRaisesRegex(AssertionError, "Closing anathemas §2"):
            self.assert_case_citation(masked, "325", "!priorabsence(word)")

    def test_prior_absence_from_phrase_to_judgments(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        # Parse the documented arguments as data, without executing shell text.
        example = re.search(r"^python[\d.]+ -B -m casaubon catalog (.*--phrase .*)$",
                            guide, re.MULTILINE)
        self.assertIsNotNone(example, "missing catalog phrase check")
        parser = argparse.ArgumentParser()
        catalog.configure(parser)
        args = parser.parse_args([*shlex.split(example[1]), "--json"])
        self.assertEqual((args.phrase, args.question), ("οὐκ ἦν", "priorabsence(word)"))
        output = StringIO()
        with redirect_stdout(output):
            catalog.show(args)
        result = json.loads(output.getvalue())
        self.assertFalse(result["truncated"])
        self.assertEqual([h["id"] for h in result["hits"]], ["arius-before", "nicaea-before"])

        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        for hit in result["hits"]:
            with self.subTest(passage=hit["id"]):
                target = re.escape(f"[{hit['id']}](../../sources/catalog.json#L")
                link = re.search(target + r"(\d+)\)(.*)", guide)
                self.assertIsNotNone(link)
                line = int(link[1])
                self.assertTrue(1 <= line <= len(lines))
                self.assertEqual(lines[line - 1].strip(), f'"id": "{hit["id"]}",')
                self.assertIn("mapping", hit)
                mapping = hit["mapping"]
                grant, = mapping["grants"]
                known = dialogue.close([mapping["document"]])
                verdict = dialogue.status(known, args.question).upper()
                self.assertEqual(hit["question"]["document"], verdict)
                self.assertEqual(hit["question"]["direct"], verdict)
                for value in (mapping["locator"], f"`{grant}`", f"`{verdict}`"):
                    self.assertIn(value, link[2])
                self.assert_case_citation(guide, mapping["document"], grant)
