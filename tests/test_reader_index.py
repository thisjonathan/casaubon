"""Check the signed claim entries against the local mappings and rules."""
from dataclasses import replace
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import catalog, dialogue, index
from casaubon.registry import CASES, DOCS, ROOT
from tests.test_source_index import sections


class ReaderIndexTests(unittest.TestCase):
    def test_transcript_decode_error_identifies_case(self):
        with TemporaryDirectory() as folder:
            case = replace(CASES["07"], folder=Path(folder) / "07-wills")
            case.folder.mkdir()
            case.path.write_bytes(b"\x96")
            with patch.dict(CASES, {"07": case}), self.assertRaises(ValueError) as caught:
                index.render()
        message = str(caught.exception)
        self.assertIn("sources/07-wills/dialogue.txt", message)
        self.assertIn("utf-8", message.lower())
        self.assertIn("byte 0x96 in position 0", message)

    def test_cli_reports_first_bad_transcript_then_recovers(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(ROOT / "casaubon", root / "casaubon")
            sources = root / "sources"
            sources.mkdir()
            shutil.copyfile(ROOT / "sources/catalog.json", sources / "catalog.json")
            for case in CASES.values():
                target = sources / case.name
                target.mkdir()
                for name in ("case.json", "dialogue.txt"):
                    shutil.copyfile(case.folder / name, target / name)

            def export():
                return subprocess.run([sys.executable, "-B", "-m", "casaubon.index"],
                                      cwd=root, capture_output=True)

            paths = [Path("sources/07-wills/dialogue.txt"), Path("sources/09-florence/dialogue.txt")]
            for path in paths:
                (root / path).write_bytes(b"\x96")
            for path in paths:
                with self.subTest(path=path):
                    result = export()
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b"")
                    self.assertNotIn(b"Traceback", result.stderr)
                    self.assertIn(path.as_posix().encode(), result.stderr)
                    self.assertEqual(result.stderr.count(b"dialogue.txt"), 1)
                shutil.copyfile(ROOT / path, root / path)
            result = export()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, b"")
            self.assertEqual(result.stdout, index.render().encode("utf-8"))

    def test_transcript_byte_offset_and_syntax_line(self):
        with TemporaryDirectory() as folder:
            case = replace(CASES["09"], folder=Path(folder) / "09-florence")
            case.folder.mkdir()
            prefix = "# α\r\n".encode("utf-8")
            with patch.dict(CASES, {"09": case}):
                case.path.write_bytes(prefix + b"\x96")
                with self.assertRaises(ValueError) as caught:
                    index.render()
                self.assertIn("sources/09-florence/dialogue.txt", str(caught.exception))
                self.assertIn(f"byte 0x96 in position {len(prefix)}: invalid start byte",
                              str(caught.exception))

                case.path.write_bytes(prefix + b"pop\r\n")
                with self.assertRaisesRegex(ValueError, r"^09-florence:2 No open supposition\.$"):
                    index.render()

    def test_excerpt_notes_and_direct_grants(self):
        blocks = sections(index.render())
        self.assertIn("Editorial reading · The mapping treats making as creation",
                      blocks["ref-excerpt-nicaea-son"])
        self.assertIn("It contributes no second vote or independent set of premises.",
                      blocks["ref-excerpt-nicaea-latin"])
        for p in catalog.load():
            with self.subTest(excerpt=p.id):
                body = blocks["ref-excerpt-" + p.id]
                self.assertIn(f"Transcription · {p.excerpt}\n\n"
                              f"Local gloss · {p.gloss}\n\n"
                              f"Editorial reading · {p.reading}\n\n", body)
                if p.document:
                    self.assertIn(f"Direct grants · [`{p.document}`](#ref-doc-{p.document})", body)

    def test_excerpt_notes_are_escaped_even_without_grants(self):
        attack = "[link](#fake) <b> `x` *word* & |"
        p = replace(catalog.load()[0], document=None, grants=(),
                    gloss="G " + attack, reading="R " + attack)
        with patch.object(catalog, "load", return_value=[p]):
            body = sections(index.render())["ref-excerpt-" + p.id]
        escaped = r"\[link\](\#fake) &lt;b&gt; \`x\` \*word\* &amp; \|"
        self.assertIn("Local gloss · G " + escaped, body)
        self.assertIn("Editorial reading · R " + escaped, body)
        self.assertNotIn(attack, body)
        self.assertNotIn("Direct grants", body)

    def test_all_claims_and_single_document_routes(self):
        blocks = sections(index.render())
        self.assertIn("ref-signed-claims", blocks.keys())
        entries = {body.splitlines()[0]: body for anchor, body in blocks.items()
                   if anchor.startswith("ref-claim-")}
        grants = {g for doc in DOCS.values() for g in doc.claims}
        rules = dialogue.RULES
        claims = grants | {rule.conclusion for rule in rules.values()}
        self.assertEqual(set(entries), {f"### `{g}`" for g in claims})
        excerpts = catalog.load()
        closures = {k: set(dialogue.close([k])) for k in DOCS}
        for claim in claims:
            direct, routes = entries[f"### `{claim}`"].split("**Possible rules**")
            expected = []
            for key, doc in DOCS.items():
                if claim in doc.claims:
                    locator = doc.claims[claim]
                    expected.append([index.passage_id(key, locator)] + sorted(
                        "ref-excerpt-" + p.id for p in excerpts
                        if p.document == key and claim in p.grants))
            rows = [re.findall(r"\]\(#([^)]+)\)", line)
                    for line in direct.splitlines() if line.startswith("- ")]
            self.assertCountEqual(rows, expected, claim)
            actual = {}
            for name, tail in re.findall(r"^- `(\w+)` (.*)$", routes, re.M):
                self.assertEqual(tail.partition(" · Editorial reason · ")[2],
                                 index._text(rules[name].reason), name)
                actual[name] = re.findall(r"#ref-doc-(\w+)", tail)
            self.assertEqual(actual, {
                name: sorted(k for k, known in closures.items() if known.issuperset(rule.premises))
                for name, rule in rules.items() if rule.conclusion == claim
            }, claim)

    def test_procession_reasons_belong_to_their_routes(self):
        block = sections(index.render())["ref-claim-affirm-proceeds-spirit-father"]
        direct, routes = block.split("**Possible rules**")
        self.assertNotIn("1439", direct)
        self.assertIn("Read 'from' inclusively for this comparison.", block)
        self.assertRegex(routes, r"(?m)^- `jointfather` requires .*\(#ref-doc-1439\).*"
                         r" · Editorial reason · Read 'from' inclusively for this comparison\.$")
        self.assertIn("- `solefather` requires `soleorigin(spirit,father)` · Applies in none"
                      " · Editorial reason · An exclusive source is also a source.\n", routes)

    def test_rule_reason_changes_only_escaped_prose(self):
        page = index.render()
        rule = dialogue.RULES["solefather"]
        attack = "[link](#fake) <b> `x` *word* & |\n- **Direct grants**"
        escaped = r"\[link\](\#fake) &lt;b&gt; \`x\` \*word\* &amp; \| - \*\*Direct grants\*\*"
        with patch.dict(dialogue.RULES, solefather=replace(rule, reason=attack)):
            changed = index.render()
        self.assertEqual(changed.count(escaped), 1)
        self.assertEqual(changed, page.replace(rule.reason, escaped, 1))

    def test_signed_axes_and_bilingual_links(self):
        blocks = sections(index.render())
        self.assertIn("ref-claim-deny-created-word", blocks.keys())
        denial = blocks["ref-claim-deny-created-word"]
        self.assertIn("Profession §1", denial)
        self.assertIn("Exposition of the 150, Son", denial)
        for pid, phrase in (("nicaea-son", "γεννηθέντα οὐ ποιηθέντα"),
                            ("nicaea-latin", "natum non factum")):
            self.assertIn(f"(#ref-excerpt-{pid})", denial)
            excerpt = blocks["ref-excerpt-" + pid]
            self.assertIn(phrase, excerpt)
            self.assertIn("(#ref-claim-deny-created-word)", excerpt)
        natural = blocks["ref-claim-deny-count-naturalwills-one"]
        self.assertIn("**Direct grants** · none", natural)
        self.assertIn("naturalwillsTwoExcludesOne", natural)
        self.assertNotIn("personalwills", natural)
        self.assertIn("#ref-passage-2014-", blocks["ref-claim-affirm-count-personalwills-one"])
        self.assertIn("`solefather`", blocks["ref-claim-affirm-proceeds-spirit-father"])
        self.assertNotIn("#ref-passage-1439-", blocks["ref-claim-affirm-proceeds-spirit-father"])

    def test_locator_and_transcription_are_data(self):
        attack = "α [link](#fake) <b> `x` *word* & |"
        doc = replace(DOCS["325"], claims={**DOCS["325"].claims, "!created(word)": attack})
        excerpt = replace(next(p for p in catalog.load() if p.id == "nicaea-son"),
                          excerpt=attack)
        with patch.dict(DOCS, {"325": doc}), patch.object(catalog, "load", return_value=[excerpt]):
            blocks = sections(index.render())
        self.assertIn("ref-claim-deny-created-word", blocks.keys())
        for anchor in ("ref-claim-deny-created-word", "ref-excerpt-nicaea-son"):
            self.assertIn(r"α \[link\](\#fake) &lt;b&gt; \`x\` \*word\* &amp; \|", blocks[anchor])
        self.assertIn(f"(#{index.passage_id('325', attack)})", blocks["ref-claim-deny-created-word"])
