"""Read-only catalog accession previews."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata
import unittest

from casaubon import catalog
from casaubon.registry import ROOT, SOURCES


class StagingTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon/staging.py").is_file(), "missing accession checker")
        from casaubon import staging
        self.assertTrue(hasattr(staging, "preview"))
        self.preview = staging.preview
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "draft.json"
        self.source = SOURCES / "catalog.json"
        self.original = self.source.read_bytes()
        self.rows = {row["id"]: row for row in json.loads(self.original)}
        self.leo = dict(self.rows["leo-cross"], id="trial-leo")

    def run_cli(self, data, status):
        self.path.write_bytes(data)
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.staging", str(self.path)],
            cwd=ROOT, capture_output=True)
        self.assertEqual((result.returncode, result.stderr), (status, b""))
        self.assertEqual(self.path.read_bytes(), data)
        self.assertEqual(self.source.read_bytes(), self.original)
        return json.loads(result.stdout)

    def test_unlinked_and_direct(self):
        rows = [dict(self.leo, id="trial-text", document=None, grants=[]), self.leo,
                dict(self.rows["nicaea-son"], id="trial-greek")]
        report = self.run_cli(json.dumps(rows).encode(), 0)
        self.assertEqual(report, self.preview(self.path))
        self.assertEqual(report["additions"], [row["id"] for row in rows])
        self.assertEqual(report["current"], len(self.rows))
        self.assertEqual(report["projected"], len(self.rows) + 3)
        self.assertEqual(len(catalog.load(self.path)), 3)
        self.assertTrue(all(not r["errors"] for r in report["records"]))

    def test_edition_hosts(self):
        bad = [dict(self.leo, id=f"bad-{i}", url=f"https://{char}")
               for i, char in enumerate("<>^|")]
        editions = [dict(row, id=f"edition-{i}") for i, row in enumerate(self.rows.values())]
        sources = {p: p.read_bytes() for p in SOURCES.rglob("*.json")}
        for rows, additions, projected, status in (
            ([dict(self.leo, id="trial-link", url="https://a_b"), self.leo],
             ["trial-leo"], 25, 1),
            (editions, [row["id"] for row in editions], 48, 0),
            ([bad[-1]], [], 24, 1),
            (bad + [self.leo], ["trial-leo"], 25, 1),
            ([self.leo, dict(self.leo, id="short", url="https://a")],
             ["trial-leo", "short"], 26, 0),
        ):
            with self.subTest(urls=[row["url"] for row in rows]):
                data = json.dumps(rows).encode()
                report = self.run_cli(data, status)
                self.assertEqual(report, self.preview(self.path))
                self.assertEqual(report["additions"], additions)
                self.assertEqual(report["projected"], projected)
                self.assertEqual([r["id"] for r in report["records"]],
                                 [row["id"] for row in rows])
                for record in report["records"]:
                    self.assertEqual([e["field"] for e in record["errors"]],
                                     [] if record["id"] in additions else ["url"])
                self.assertEqual(self.path.read_bytes(), data)
        self.assertEqual({p: p.read_bytes() for p in SOURCES.rglob("*.json")}, sources)

    def test_hostname_and_port_diagnostics(self):
        def source_contents():
            return {p: p.read_bytes() for p in SOURCES.rglob("*") if p.is_file()}

        host = dict(field="url", message="edition host contains forbidden character '_'")
        address = dict(field="url", message="'::gg' does not appear to be an IPv4 or IPv6 address")
        port = dict(field="url", message="port must be positive")
        spelling = dict(field="url", message="port must contain 1 to 5 ASCII digits")
        companion = dict(self.leo, id="trial-text", document=None, grants=[])
        sources = source_contents()
        for url, errors in (
            ("https://a_b:", [host, spelling]),
            ("https://a_b:000001", [host, spelling]),
            ("https://a:", [spelling]),
            ("https://a:000001", [spelling]),
            ("https://a:123456", [spelling]),
            ("https://a:00001", []),
            ("https://a:1", []),
            ("https://[::gg]:", [address, spelling]),
            ("https://[::gg]:000001", [address, spelling]),
            ("https://[::gg]", [address]),
            ("https://[::gg]:443", [address]),
            ("https://[::gg]:/edition", [address, spelling]),
            ("https://[::gg]/edition?ref=[::1]:", [address]),
            ("https://[::1]", []),
            ("https://[::1]:443", []),
            ("https://[::1]:", [spelling]),
            ("https://user:pass@[::1]", [dict(field="url", message="remove user information")]),
            ("https://a_b:0", [host, port]),
            ("https://a_b", [host]),
            ("https://a:0", [port]),
            ("https://a", []),
            ("https://a/a_b", []),
            ("https://a:0/a_b", [port]),
        ):
            with self.subTest(url=url):
                data = json.dumps([dict(self.leo, url=url), companion]).encode()
                report = self.run_cli(data, 1 if errors else 0)
                self.assertEqual(source_contents(), sources)
                self.assertEqual(report, self.preview(self.path))
                self.assertEqual(self.path.read_bytes(), data)
                self.assertEqual(source_contents(), sources)
                self.assertEqual(report["current"], 24)
                self.assertEqual(report["projected"], 25 if errors else 26)
                self.assertEqual(report["additions"], ["trial-text"] if errors else
                                 ["trial-leo", "trial-text"])
                self.assertEqual(report["records"], [
                    dict(record=1, id="trial-leo", errors=errors),
                    dict(record=2, id="trial-text", errors=[])])
                if errors:
                    with self.assertRaisesRegex(ValueError, "entry 1 .*HTTPS edition URL"):
                        catalog.load(self.path)
                else:
                    self.assertEqual([p.id for p in catalog.load(self.path)], report["additions"])

    def test_authority_keeps_independent_diagnostics(self):
        rows = [dict(self.leo, url="https://a_b", locator=" ", grants=["suffered(word,human)"]),
                dict(self.leo, id="trial-port", url="http://user@host:0")]
        report = self.run_cli(json.dumps(rows).encode(), 1)
        self.assertEqual(report, self.preview(self.path))
        first, second = report["records"]
        self.assertCountEqual([e["field"] for e in first["errors"]],
                              ["url", "locator", "grants[0]"])
        self.assertEqual([e["message"] for e in second["errors"]],
                         ["expected an HTTPS edition URL with a host",
                          "remove user information", "port must be positive"])

    def test_numeric_locator_keeps_later_records(self):
        rows = [dict(self.leo, locator="TOKEN"),
                dict(self.leo, id="trial-text", document=None, grants=[])]
        template = json.dumps(rows).encode()
        sources = {p: p.read_bytes() for p in SOURCES.rglob("*.json")}
        for digits in (4300, 4301):
            with self.subTest(digits=digits):
                data = template.replace(b'"TOKEN"', b"9" * digits)
                report = self.run_cli(data, 1)
                self.assertEqual(report, self.preview(self.path))
                self.assertEqual(report["records"], [
                    dict(record=1, id="trial-leo",
                         errors=[dict(field="locator", message="invalid locator")]),
                    dict(record=2, id="trial-text", errors=[])])
                self.assertEqual(report["additions"], ["trial-text"])
                self.assertEqual(report["projected"], len(self.rows) + 1)
                self.assertEqual(self.path.read_bytes(), data)
        self.assertEqual({p: p.read_bytes() for p in SOURCES.rglob("*.json")}, sources)

    def test_independent_excerpt_errors(self):
        greek = self.rows["nicaea-son"]
        original = greek["excerpt"]
        decomposed = unicodedata.normalize("NFD", original)
        variants = [decomposed + "\n", decomposed, original + "\n", original]
        rows = [dict(greek, id=f"trial-{i}", excerpt=s) for i, s in enumerate(variants)]
        report = self.run_cli(json.dumps(rows, ensure_ascii=False).encode(), 1)
        invalid = dict(field="excerpt", message="invalid excerpt")
        nfc = dict(field="excerpt", message="expected NFC excerpt")
        self.assertEqual([r["errors"] for r in report["records"]],
                         [[invalid, nfc], [nfc], [invalid], []])
        self.assertEqual(report["additions"], ["trial-3"])
        self.assertEqual(report["projected"], len(self.rows) + 1)

    def test_mixed_batch(self):
        greek = self.rows["nicaea-son"]
        bad = dict(greek, extra=True, excerpt=unicodedata.normalize("NFD", greek["excerpt"]),
                   url="https://host:99999", language=[], gloss=" ", grants=[
                       "created(word)", "mind(icon)", "!Created(word)", {}, "created(word)"])
        del bad["locator"]
        rows = [self.leo, bad, dict(self.leo, id="shared"),
                dict(self.leo, id="shared", document=None, locator=" "),
                dict(self.leo, id="inferred", grants=["suffered(word,human)"]),
                None, dict(self.leo, id="wrong", document=[], grants=["mind(icon)"]),
                dict(self.leo, id="last", document=None, grants=[])]
        report = self.run_cli(json.dumps(rows).encode(), 1)
        self.assertEqual(report["additions"], ["trial-leo", "last"])
        self.assertEqual(report["projected"], len(self.rows) + 2)
        self.assertEqual([r["record"] for r in report["records"]], list(range(1, 9)))
        errors = [r["errors"] for r in report["records"]]
        self.assertEqual([{e["field"] for e in group} for group in errors], [
            set(), {"id", "extra", "excerpt", "url", "language", "gloss", "locator",
                    "grants[0]", "grants[1]", "grants[2]", "grants[3]", "grants[4]"},
            {"id"}, {"id", "grants", "locator"}, {"grants[0]"}, {"$"},
            {"document", "grants[0]"}, set()])
        for message in ("NFC", "Noncanonical", "repeated grant", "catalog", "missing"):
            self.assertIn(message, str(errors[1]))
        self.assertIn("not a direct grant of Leo28", str(errors[4]))

    def test_spelling_does_not_hide_link_errors(self):
        row = dict(self.leo, grants=["crucified(word,human)", "Crucified(word,human)",
                                     "Suffered(word,human)"])
        errors = self.run_cli(json.dumps([row]).encode(), 1)["records"][0]["errors"]
        self.assertEqual([e["field"] for e in errors], ["grants[1]"] * 2 + ["grants[2]"] * 2)
        self.assertIn("repeated grant", errors[1]["message"])
        self.assertIn("not a direct grant of Leo28", errors[3]["message"])

    def test_catalog_field_agreement(self):
        for change in ({"id": "bad id"}, {"language": "en"}, {"edition": ""},
                       {"work": None}, {"locator": "\t"}, {"reading": []},
                       {"url": "http://user@host:99999"}, {"url": "https://bad host"},
                       {"document": "unknown"}, {"grants": {}}, {"excerpt": 1},
                       {"gloss": " "}, {"document": None, "grants": []}, {"grants": []}):
            with self.subTest(change=change):
                self.path.write_text(json.dumps([{**self.leo, **change}]), encoding="utf-8")
                try:
                    catalog.load(self.path)
                except ValueError:
                    accepted = False
                else:
                    accepted = True
                self.assertEqual(bool(self.preview(self.path)["additions"]), accepted)

    def test_duplicate_keys_survive_decoding(self):
        data = ('[{"id":"leo-cross","locator":" ","extra":{"x":1,"x":2},'
                + json.dumps(self.leo)[1:] + ',' + json.dumps(dict(self.leo, id="next")) + ']')
        report = self.run_cli(data.encode(), 1)
        self.assertEqual(report["additions"], ["next"])
        self.assertIsNone(report["records"][0]["id"])
        errors = report["records"][0]["errors"]
        self.assertEqual([e["field"] for e in errors if "duplicate JSON key" in e["message"]],
                         ["extra.x", "id", "locator"])
        self.assertIn("catalog", str(errors))
        self.assertIn("invalid locator", str(errors))

    def test_existing_catalog_is_all_conflicts(self):
        report = self.preview(self.source)
        self.assertEqual(report["additions"], [])
        self.assertEqual([r["id"] for r in report["records"]], list(self.rows))
        for record in report["records"]:
            self.assertEqual([e["field"] for e in record["errors"]], ["id"])
        self.assertEqual(self.source.read_bytes(), self.original)

    def test_bad_file(self):
        for data in (b"[]", b"{}", b"[", b"\xff", b"[NaN]", b"[Infinity]", b"[-Infinity]"):
            with self.subTest(data=data):
                self.assertTrue(self.run_cli(data, 2)["error"])
