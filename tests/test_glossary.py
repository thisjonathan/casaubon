"""Check the offline reference against the live language and document closures."""
from html import unescape
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from casaubon import catalog, dialogue
from casaubon.corpus import DOCS, PREDS, RULES, SORTS
from casaubon.registry import ROOT
from casaubon.terms import parse_claim


class GlossaryTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon/glossary.py").is_file(), "missing glossary")
        from casaubon import glossary
        self.assertTrue(hasattr(glossary, "render"))
        self.render = glossary.render

    def test_cli_reports_first_input_error_without_traceback(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / "casaubon", root / "casaubon",
                            ignore=shutil.ignore_patterns("__pycache__"))
            for case in dialogue.CASES.values():
                folder = root / "sources" / case.name
                folder.mkdir(parents=True)
                for name in ("case.json", "dialogue.txt"):
                    shutil.copyfile(case.folder / name, folder / name)

            def run(*args):
                return subprocess.run([sys.executable, "-B", "-m", "casaubon.glossary", *args],
                                      cwd=root, capture_output=True)

            def check_error(*details):
                result = run()
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")
                message = result.stderr.decode("utf-8")
                for detail in details:
                    self.assertIn(detail, message)
                self.assertNotIn("Traceback", message)
                self.assertEqual(result.returncode, 1)
                self.assertNotIn("usage:", message)
                return message

            case_path = root / "sources/07-wills/case.json"
            case_bytes = case_path.read_bytes()
            case_path.write_bytes(b"{}")
            with self.subTest("registry discovery"):
                check_error("07-wills/case.json", "exactly question and documents")
            with self.subTest("help before discovery"):
                help_result = run("--help")
                self.assertEqual(help_result.returncode, 0, help_result.stderr)
                self.assertIn(b"usage:", help_result.stdout)
                self.assertEqual(help_result.stderr, b"")
            with self.subTest("argument error before discovery"):
                invalid = run("--predicate", "count")
                self.assertEqual(invalid.returncode, 2, invalid.stderr)
                self.assertEqual(invalid.stdout, b"")
                self.assertIn(b"unrecognized arguments", invalid.stderr)
                self.assertNotIn(b"Traceback", invalid.stderr)
            case_path.write_bytes(case_bytes)

            path = root / "sources/catalog.json"
            with self.subTest("missing catalog"):
                check_error("catalog.json")
            path.write_text("[]", encoding="utf-8")
            with self.subTest("empty catalog"):
                check_error("catalog.json", "nonempty passage list")

            original = (ROOT / "sources/catalog.json").read_bytes()
            rows = json.loads(original)
            index = next(i for i, row in enumerate(rows) if row["id"] == "leo-cross")
            rows[index]["grants"] = ["suffered(word,human)"]
            path.write_text(json.dumps(rows), encoding="utf-8")
            transcript = root / "sources/07-wills/dialogue.txt"
            lines = transcript.read_bytes()
            transcript.write_bytes(b"B read will persnal\n")
            with self.subTest("catalog precedes transcript"):
                message = check_error("catalog.json", f"entry {index + 1}",
                                      "suffered(word,human) is not a direct grant of Leo28")
                self.assertNotIn("Unknown reading", message)
            path.write_bytes(original)
            with self.subTest("transcript"):
                check_error("07-wills/dialogue.txt:1", "Unknown reading")
            transcript.write_bytes(b"\xff")
            with self.subTest("invalid UTF-8 in transcript"):
                message = check_error("07-wills/dialogue.txt", "utf-8", "decode", "0xff")
                self.assertEqual(len(message.splitlines()), 1)
            transcript.write_bytes(lines)
            result = run()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, b"")
            self.assertEqual(result.stdout, self.render().encode("utf-8"))

            transcript.unlink()
            with self.subTest("missing registered transcript"):
                check_error("case registry", "07-wills", "missing dialogue.txt")
            with self.subTest("Python caller sees the registry exception"):
                caller = subprocess.run(
                    [sys.executable, "-B", "-c",
                     "from casaubon.glossary import render; print('imported'); render()"],
                    cwd=root, capture_output=True)
                self.assertNotEqual(caller.returncode, 0)
                self.assertEqual(caller.stdout, b"imported\n")
                self.assertIn(b"Traceback", caller.stderr)
                self.assertRegex(caller.stderr, rb"ValueError: .*07-wills.*missing dialogue\.txt")
            transcript.write_bytes(lines)
            restored = run()
            self.assertEqual(restored.returncode, 0, restored.stderr)
            self.assertEqual(restored.stderr, b"")
            self.assertEqual(restored.stdout, result.stdout)

    def test_render_propagates_dialogue_decode_error(self):
        error = UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")
        case = Mock()
        case.name = "07-wills"
        case.path.read_text.side_effect = error
        with patch.object(dialogue, "CASES", {"07": case}):
            with self.assertRaises(UnicodeDecodeError) as caught:
                self.render()
        self.assertIs(caught.exception, error)

    def test_render_propagates_catalog_exception(self):
        error = ValueError("invalid catalog entry")
        with patch.object(catalog, "load", side_effect=error):
            with self.assertRaises(ValueError) as caught:
                self.render()
        self.assertIs(caught.exception, error)

    def trial_rows(self):
        rows = re.findall(r"<li>(.*?)</li>", self.render())
        return [unescape(re.sub(r"<[^>]+>", "", row.replace("<br>", "\n")))
                for row in rows]

    def test_will_reading_across_documents(self):
        rows = self.trial_rows()
        for line, verdict, books in [(11, "OPEN", "681"), (14, "SUPPORTED", "681, 2014")]:
            with self.subTest(line=line):
                locator = f"07-wills/dialogue.txt line {line}, B"
                row, = [r for r in rows if locator in r]
                self.assertIn("B ? one will · Reading · will=personal", row)
                self.assertIn(f"count(personalwills,one) · {verdict} · {locator}", row)
                self.assertIn(f"Documents · {books}", row.splitlines())

    def fixture_rows(self, *lines):
        case = Mock()
        case.name = case.path.parent.name = "07-wills"
        case.path.name = "dialogue.txt"
        case.path.read_text.return_value = "\n".join(lines)
        with patch.object(dialogue, "CASES", {"07": case}):
            return dialogue.examples(), self.trial_rows()

    def test_phrase_and_explicit_question_share_only_the_judgment(self):
        start = ("use 681", "B read will personal")
        phrase, (first,) = self.fixture_rows(*start, "B ? one will")
        explicit, (second,) = self.fixture_rows(*start, "B ? count(personalwills,one)")
        self.assertEqual(phrase, explicit)
        self.assertEqual(phrase, [(("681",), (), "count(personalwills,one)", "open",
                                   "07-wills/dialogue.txt line 3, B")])
        self.assertNotEqual(first, second)
        self.assertIn("B ? one will · Reading · will=personal", first)
        self.assertNotIn("Reading", second)
        self.assertNotIn("one will", second)
        self.assertEqual(first.splitlines()[:-1], second.splitlines())

    def test_scoped_readings_and_original_trial_contexts(self):
        rows = self.trial_rows()
        samples = dialogue.examples()
        self.assertEqual(len(samples), 150)
        self.assertCountEqual(["\n".join(row.splitlines()[:3]) for row in rows], [
            f"{claim} · {verdict.upper()} · {locator}\nDocuments · {', '.join(books) or 'none'}"
            f"\nHypothetical commitments · {', '.join(local) or 'none'}"
            for books, local, claim, verdict, locator in samples])
        for line, op, sense in [(5, "+", "essence"), (13, "?", "person"), (15, "?", "essence")]:
            with self.subTest(line=line):
                row, = [r for r in rows if f"02-hypostasis/dialogue.txt line {line}, Lucian" in r]
                self.assertIn(f"Lucian {op} one hypostasis · Reading · hypostasis={sense}", row)
                prior = "none" if line == 5 else "count(essences,one)"
                self.assertIn(f"Hypothetical commitments · {prior}", row.splitlines())

    def test_phrase_denial_and_resulting_clash(self):
        _, (before, clash) = self.fixture_rows(
            "use 681", "A read will natural", "A - Two Wills # temporary")
        self.assertIn("A - Two Wills · Reading · will=natural", before)
        self.assertIn("!count(naturalwills,two) · OPPOSED", before)
        self.assertIn("Hypothetical commitments · none", before)
        self.assertIn("count(naturalwills,two) · BOTH", clash)
        self.assertIn("Hypothetical commitments · !count(naturalwills,two)", clash)
        self.assertNotIn("Reading", clash)

    def test_signature_links_and_examples(self):
        page = self.render()
        self.assertEqual(page, self.render())
        ids = re.findall(r' id="([^"]+)"', page)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(set(re.findall(r'href="#([^"]+)"', page)) - set(ids))
        for sort, terms in SORTS.items():
            block = page.split(f'id="sort-{sort}"')[1].split("</section>")[0]
            for term in terms:
                self.assertIn(f"<code>{term}</code>", block)
        for head, domain in PREDS.items():
            block = page.split(f'id="pred-{head}"')[1].split("</article>")[0]
            self.assertIn(f"Arity {len(domain)}", block)
            self.assertEqual(re.findall(r'href="#sort-(\w+)">(\d+) ·', block),
                             [(s, str(i)) for i, s in enumerate(domain, 1)])
            for name, rule in RULES.items():
                relevant = any(parse_claim(p).atom.head == head
                               for p in (*rule.premises, rule.conclusion))
                self.assertEqual(f'href="#rule-{name}"' in block, relevant)
        for name in RULES:
            self.assertIn("rule-" + name, ids)
        literals = re.findall(r'<code class="claim">([^<]+)</code>', page)
        self.assertTrue(literals)
        for literal in literals:
            self.assertEqual(str(parse_claim(literal)), literal)
        self.assertIn("12-gregory/dialogue.txt line 17", page)
        self.assertIn("!fusion", literals)

    def test_leo_grant_to_predicate_and_rule(self):
        page = self.render()
        grant = '<strong>Direct</strong> · Leo28 · <code class="claim">crucified(word,human)</code>'
        self.assertIn(grant, page)
        links = re.findall(r'<a href="#([^"]+)"', page.split(grant)[1].split("</li>")[0])
        self.assertEqual(links, ["pred-crucified", "text-leo-cross"])
        predicate = page.split('id="pred-crucified"')[1].split("<ul>")[0]
        self.assertIn('<a href="#rule-cross">cross</a>', predicate)

    def test_direct_and_derived_by_document(self):
        page = self.render()
        rows = re.findall(r'<li id="(fact-\d+)" tabindex="-1"><strong>(\w+)</strong> · (\w+) · '
                          r'<code class="claim">([^<]+)</code>(.*?)</li>', page)
        anchors = {(key, p): anchor for anchor, _, key, p, _ in rows}
        self.assertCountEqual([(key, p) for _, _, key, p, _ in rows],
                              [(key, p) for key in DOCS for p in dialogue.close([key])])
        passages = catalog.load()
        for anchor, kind, key, p, body in rows:
            doc = DOCS[key]
            self.assertEqual(re.findall(r'<a href="#pred-([^"]+)"', body),
                             [parse_claim(p).atom.head], (key, p))
            self.assertIn(doc.case, body)
            self.assertCountEqual(re.findall(r'href="#text-([^"]+)"', body),
                                  [x.id for x in passages if x.document == key and p in x.grants])
            if p in doc.claims:
                self.assertEqual(kind, "Direct")
                self.assertIn(doc.claims[p], unescape(body))
            else:
                self.assertEqual(kind, "Derived")
                proof = dialogue.close([key])[p]
                self.assertIn('href="#rule-' + proof.origin.split()[0] + '"', body)
                for premise in proof.premises:
                    target = anchors[key, premise.claim]
                    self.assertIn(f'href="#{target}"><code class="claim">{premise.claim}</code>', body)
        for x in passages:
            if x.grants:
                block = page.split(f'id="text-{x.id}"')[1].split("</section>")[0]
                self.assertIn(x.excerpt, unescape(block))
                self.assertCountEqual(re.findall(r'href="#(fact-\d+)"', block),
                                      [anchors[x.document, p] for p in x.grants])

    def test_unused_and_invalid_entries(self):
        with (patch.dict(PREDS, {"idle": ()}), patch.dict(SORTS, {"Spare": ("unused",)}),
              patch.object(dialogue, "TERM_SORT", dict(dialogue.TERM_SORT, unused="Spare"))):
            page = self.render()
            block = page.split('id="pred-idle"')[1].split("</article>")[0]
            self.assertIn("Arity 0", block)
            self.assertIn("Unused", block)
            self.assertIn("<code>idle</code>", block)
            self.assertIn("<code>unused</code> · unused", page)
        with patch.dict(DOCS["681"].claims, {"mind(icon)": "draft"}):
            with self.assertRaisesRegex(ValueError, "needs Person"):
                self.render()

    def test_documented_claims(self):
        guide = ROOT / "docs/glossary/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        literals = re.findall(r"[`'](!?[a-z]+\([a-z,]+\)|!?fusion)[`']", text)
        self.assertIn("suffered(word,human)", literals)
        for p in literals:
            self.assertEqual(str(parse_claim(p)), p)
