"""Discovery checks the source format before the corpus is available."""
import inspect
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import registry


class RegistryStructureTests(unittest.TestCase):
    def setUp(self):
        tree = TemporaryDirectory()
        self.addCleanup(tree.cleanup)
        self.root = Path(tree.name)

    def write_case(self, name, data, *, ensure_ascii=False):
        folder = self.root / name
        folder.mkdir(exist_ok=True)
        (folder / "dialogue.txt").touch()
        path = folder / "case.json"
        path.write_text(json.dumps(data, ensure_ascii=ensure_ascii), encoding="utf-8")
        return path

    def trial(self, **fields):
        record = {"title": "Δοκιμή", "url": registry.DOCS["681"].url,
                  "passages": {"§8 · θέλημα": ["union", "!fusion"]}}
        record.update(fields)
        return self.write_case("01-trial", {"question": "Τί;", "documents": {"Trial": record}})

    def rejected(self, path, *details):
        with self.assertRaises(ValueError) as error:
            registry.discover(self.root)
        for detail in (str(path), *details):
            self.assertIn(detail, str(error.exception))

    def test_literal_shape_and_passage_context(self):
        for value in ("", " ", "!", "!!fusion", " union", "union\n", "God(word)",
                      "god()", "god(word", "god((word))", "god(,word)", "god(word,)",
                      "p(a,,b)", "p(a, b)", "p(!a)", "one will", None, 1, [], {}):
            with self.subTest(value=value):
                path = self.trial(passages={"§8 · θέλημα": ["union", value]})
                self.rejected(path, "Trial", "§8 · θέλημα", "literal")

    def test_invalid_literal_index_after_repair(self):
        def write(statements):
            record = {"title": "Trial", "url": "https://a", "passages": {"p": statements}}
            return self.write_case("01-trial", {"question": "?", "documents": {"X": record}})

        def diagnostic(statements):
            write(statements)
            with self.assertRaises(ValueError) as error:
                registry.discover(self.root)
            return str(error.exception)

        path = self.root / "01-trial" / "case.json"
        detail = f"{path} — X passage 'p' has invalid literal None"
        both = diagnostic([None, None])
        second = diagnostic(["union", None])
        first = diagnostic([None, "union"])
        self.assertEqual(both, f"{detail} at index 0")
        self.assertEqual(second, f"{detail} at index 1")
        self.assertEqual(first, both)
        self.assertNotEqual(first, second)

        write(["union", "!fusion"])
        _, books = registry.discover(self.root)
        self.assertEqual(list(books["X"].claims.items()), [("union", "p"), ("!fusion", "p")])

    def test_structure_preserves_unicode_order_and_defers_typing(self):
        self.write_case("02-empty", {"question": "Reuse?", "documents": {}})
        grants = ["!trial2(term3)", "mind(icon)", "union", "!union", "god(word,mary)"]
        self.trial(passages={"§8 · θέλημα": grants, "§1": ["concord"]})
        cases, books = registry.discover(self.root)
        self.assertEqual(list(cases), ["01", "02"])
        self.assertEqual(cases["01"].question, "Τί;")
        self.assertEqual(cases["02"].books, ())
        self.assertEqual(books["Trial"].title, "Δοκιμή")
        self.assertEqual(list(books["Trial"].claims.items()),
                         [(g, "§8 · θέλημα") for g in grants] + [("concord", "§1")])

    def test_metadata_after_json_unescaping(self):
        for bad in ("\ud800", "\udfff"):
            for field in ("passage", "question", "title", "url"):
                with self.subTest(field=field, bad=bad):
                    record = {"title": "Trial", "url": "https://example.invalid/",
                              "passages": {"§1": ["union"]}}
                    data = {"question": "Trial?", "documents": {"Trial": record}}
                    if field == "passage":
                        record["passages"] = {bad: ["union"]}
                        details = ("Trial", "passage", repr(bad))
                    elif field == "question":
                        data["question"] += bad
                        details = ("question",)
                    else:
                        record[field] += bad
                        details = ("Trial", field)
                    path = self.write_case("01-trial", data, ensure_ascii=True)
                    self.rejected(path, *details, "UTF-8")

        text = "θε\u0301λημα\U00010000"
        url = "https://example.invalid/" + text
        record = {"title": text, "url": url, "passages": {text: ["union"]}}
        for escaped in (True, False):
            with self.subTest(escaped=escaped):
                data = {"question": text, "documents": {"Trial": record}}
                self.write_case("01-trial", data, ensure_ascii=escaped)
                cases, books = registry.discover(self.root)
                self.assertEqual(cases["01"].question, text)
                self.assertEqual(books["Trial"].title, text)
                self.assertEqual(books["Trial"].url, url)
                self.assertEqual(books["Trial"].claims, {"union": text})

    def test_objects_and_metadata(self):
        for data, field in [
            (["question", "documents"], "object"),
            ({"question": None, "documents": {}}, "question"),
            ({"question": "  ", "documents": {}}, "question"),
            ({"question": "?", "documents": []}, "documents"),
            ({"question": "?", "documents": {"Trial": ["title", "url", "passages"]}}, "Trial"),
        ]:
            with self.subTest(data=data):
                self.rejected(self.write_case("01-trial", data), field)
        for field, values in [
            ("title", [False, " \t"]),
            ("url", [None, [], " ", "https://", "https://bad host", "https://host:bad"]),
            ("passages", [None, [], {}]),
        ]:
            for value in values:
                with self.subTest(field=field, value=value):
                    self.rejected(self.trial(**{field: value}), "Trial", field)

    def test_passage_lists_and_duplicate_keys(self):
        for passages in ({" ": ["union"]}, {"§8": []}, {"§8": "union"}, {"§8": {}},
                         {"§8": ["union", "union"]}):
            with self.subTest(passages=passages):
                self.rejected(self.trial(passages=passages), "Trial", "passage")
        path = self.trial()
        raw = path.read_text(encoding="utf-8")
        path.write_text(raw.replace('"§8 · θέλημα":', '"§8 · θέλημα": [], "§8 · θέλημα":'),
                        encoding="utf-8")
        self.rejected(path, "duplicate JSON key", "§8 · θέλημα")

    def test_two_locators_for_one_grant(self):
        self.trial(passages={"§1": ["union"], "§8": ["union"]})
        doc = registry.discover(self.root)[1]["Trial"]
        self.assertEqual(doc.claims, {"union": "§1"})
        self.assertEqual(list(doc.grant_locations()), [("union", "§1"), ("union", "§8")])

    def test_reserved_documents_and_case_selectors(self):
        for code in ("seven", "none"):
            data = json.loads(self.trial().read_text(encoding="utf-8"))
            data["documents"][code] = data["documents"].pop("Trial")
            self.rejected(self.write_case("01-trial", data), code)
        empty = {"question": "?", "documents": {}}
        self.write_case("01-trial", empty)
        for name in ("02-all", "02-trial", "02-01", "02-1", "02-01-trial", "01-other"):
            path = self.write_case(name, empty)
            with self.subTest(name=name):
                later = max(path, self.root / "01-trial/case.json")
                self.rejected(later, name)
            path.parent.rename(self.root / ("_" + name))

    def test_lookup_in_discovered_cases(self):
        parameters = inspect.signature(registry.get_case).parameters
        self.assertIn("cases", parameters)
        self.assertIs(parameters["cases"].kind, inspect.Parameter.KEYWORD_ONLY)

        empty = {"question": "?", "documents": {}}
        self.write_case("07-x", empty)
        draft, _ = registry.discover(self.root)
        for key in ("07", "7", "07-x", "x"):
            with self.subTest(key=key):
                self.assertIs(registry.get_case(key, cases=draft), draft["07"])
        self.assertIs(registry.get_case("07"), registry.CASES["07"])
        self.assertEqual(registry.get_case("07").name, "07-wills")
        with self.assertRaises(ValueError):
            registry.get_case("07", cases={})
        with self.assertRaises(ValueError):
            registry.get_case("wills", cases=draft)

        self.write_case("10-10", empty)
        cases, _ = registry.discover(self.root)
        self.assertIs(registry.get_case("10", cases=cases), cases["10"])
        other = registry.Case(self.root / "08-x", "?", ())
        combined = {**draft, "08": other}
        with self.assertRaises(ValueError):
            registry.get_case("x", cases=combined)
        self.assertIs(registry.get_case("08", cases=combined), other)

    def test_checked_in_selectors_and_document_order(self):
        cases, books = registry.discover()
        self.assertEqual(list(books), [key for case in cases.values() for key in case.books])
        self.assertEqual(cases["07"].books, ("681", "2014"))
        with patch.object(registry, "CASES", cases):
            for case in cases.values():
                for key in (case.number, str(int(case.number)), case.name, case.name[3:]):
                    self.assertIs(registry.get_case(key), case)

    def test_standalone_import(self):
        result = subprocess.run(
            [sys.executable, "-B", "-c",
             "import sys, casaubon.registry; print('casaubon.corpus' in sys.modules)"],
            cwd=registry.ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "False")
