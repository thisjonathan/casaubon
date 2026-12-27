"""Compare the offline snapshot with the checked-in sources."""

from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import call, patch

from casaubon import catalog, coverage
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT
from tests.test_sources import invoke


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon/catalog_sqlite.py").is_file())
        from casaubon import catalog_sqlite

        for name in ("export", "readonly", "BILINGUAL", "MISSING"):
            self.assertTrue(hasattr(catalog_sqlite, name), name)
        self.sql = catalog_sqlite
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "Greek #1 ?mode=rwc %.sqlite"

    def test_round_trip(self):
        self.sql.export(self.path)
        with self.sql.readonly(self.path) as db:
            self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(), ("ok",))
            links = {}
            for pid, key, literal in db.execute(
                "SELECT passage, document, literal FROM links ORDER BY passage, position"
            ):
                links.setdefault((pid, key), []).append(literal)
            rows = db.execute("""
                SELECT id, language, work, edition, url, locator, excerpt, gloss, reading, document
                FROM passages ORDER BY position
            """)
            restored = tuple(catalog.Passage(*row, tuple(links.pop((row[0], row[-1]), ())))
                             for row in rows)
            self.assertEqual(restored, catalog.load())
            self.assertEqual(links, {})
            self.assertEqual(db.execute("""
                SELECT document, title, url, case_folder FROM documents ORDER BY position
            """).fetchall(), [(k, d.title, d.url, d.case) for k, d in DOCS.items()])
            self.assertCountEqual(db.execute("SELECT document, locator FROM locators"),
                                  [(k, loc) for k, d in DOCS.items() for loc in set(d.claims.values())])
            self.assertEqual(db.execute("""
                SELECT document, literal, locator FROM grants ORDER BY position
            """).fetchall(), [(k, g, loc) for k, d in DOCS.items() for g, loc in d.claims.items()])
            self.assertEqual(db.execute("""
                SELECT rule, conclusion, reason FROM rules ORDER BY position
            """).fetchall(), [(k, r.conclusion, r.reason) for k, r in RULES.items()])
            self.assertEqual(db.execute("""
                SELECT rule, p.position, literal FROM premises p JOIN rules r USING (rule)
                ORDER BY r.position, p.position
            """).fetchall(), [(k, i, g) for k, r in RULES.items()
                              for i, g in enumerate(r.premises, 1)])

    def test_documented_queries(self):
        guide = ROOT / "docs/catalog-sqlite/README.md"
        self.assertTrue(guide.is_file())
        for example in ("BILINGUAL", "MISSING", "!created(word)", "crucified(word,human)"):
            self.assertIn(example, guide.read_text(encoding="utf-8"))
        invoke("-B", "-m", "casaubon.catalog_sqlite", str(self.path))
        audit = coverage.audit(DOCS, catalog.load())
        with self.sql.readonly(self.path) as db:
            pairs = db.execute(self.sql.BILINGUAL, ("325", "!created(word)")).fetchall()
            self.assertEqual(len(pairs), 1)
            greek, latin, locator = pairs[0]
            self.assertIn("οὐ ποιηθέντα", greek)
            self.assertIn("non factum", latin)
            self.assertEqual(locator, "Profession §1")
            for grant in ("created(word)", "' OR 1=1 --"):
                self.assertEqual(db.execute(self.sql.BILINGUAL, ("325", grant)).fetchall(), [])
            for doc in audit["documents"]:
                gaps = db.execute(self.sql.MISSING, (doc["key"],)).fetchall()
                self.assertEqual(gaps, [(g["grant"], g["locator"]) for g in doc["grants"]
                                        if not g["count"]])

    def test_phrase(self):
        self.assertTrue(hasattr(self.sql, "PHRASE"), "PHRASE")
        self.sql.export(self.path)
        with self.sql.readonly(self.path) as db:
            def matches(language, phrase):
                return [(row[0], row[6], row[7], row[9], row[10])
                        for row in db.execute(self.sql.PHRASE, (language, phrase))]

            self.assertEqual(matches("grc", "πρὶν γεννηθῆναι"), [
                ("nicaea-before", "325", "!priorabsence(word)", None, None),
            ])
            self.assertEqual(matches("grc", "παθόντα"), [
                ("cyril-cross", "Cyril12", "suffered(word,human)", None, None),
                ("cyril-cross", "Cyril12", "crucified(word,human)", "cross",
                 "suffered(word,human)"),
            ])
            self.assertEqual(matches("la", "Deus erat"), [
                ("john-word-la", None, None, None, None),
            ])
            self.assertEqual(matches("la", "CRUCIFIXUS"), [])
            self.assertEqual(matches("grc", "crucifixus"), [])
            self.assertEqual(matches("la", "%"), [])

            # An empty substring visits every excerpt in the selected language.
            for language in ("grc", "la"):
                expected = []
                for p in catalog.load():
                    if p.language != language:
                        continue
                    passage = (p.id, p.excerpt, p.gloss, p.reading, p.locator, p.url)
                    if not p.grants:
                        expected.append(passage + (None,) * 6)
                    for literal in p.grants:
                        grant = (p.document, literal, DOCS[p.document].claims[literal])
                        uses = [(name, r.conclusion, r.reason) for name, r in RULES.items()
                                if literal in r.premises]
                        for use in uses or [(None, None, None)]:
                            expected.append(passage + grant + use)
                self.assertEqual(list(db.execute(self.sql.PHRASE, (language, ""))), expected)

    def test_cross_document_and_inferred_links_fail(self):
        self.sql.export(self.path)
        with closing(sqlite3.connect(":memory:")) as db:
            with self.sql.readonly(self.path) as snapshot:
                snapshot.backup(db)
            db.execute("PRAGMA foreign_keys = ON")
            for key, literal in (("Cyril12", "suffered(word,human)"),
                                 ("Leo28", "suffered(word,human)")):
                with self.assertRaisesRegex(sqlite3.IntegrityError, "FOREIGN KEY"):
                    db.execute("INSERT INTO links(passage, document, literal, position) "
                               "VALUES ('leo-cross', ?, ?, 2)", (key, literal))
            with self.assertRaisesRegex(sqlite3.IntegrityError, "FOREIGN KEY"):
                db.execute("DELETE FROM literals WHERE literal = 'god(word)'")

    def test_readonly_uri_and_file_protection(self):
        self.sql.export(self.path)
        before = self.path.read_bytes()
        uri = self.path.absolute().as_uri() + "?mode=ro&immutable=1"
        with patch.object(sqlite3, "connect", wraps=sqlite3.connect) as connect:
            with self.sql.readonly(self.path) as db:
                self.assertEqual(connect.call_args_list[:1], [call(uri, uri=True)])
                self.assertEqual(db.execute("SELECT count(*) FROM documents").fetchone(),
                                 (len(DOCS),))
                filename = db.execute("PRAGMA database_list").fetchone()[2]
                if filename:
                    self.assertTrue(self.path.samefile(filename))
                    db.execute("PRAGMA query_only = OFF")
                    self.assertEqual(db.execute("PRAGMA query_only").fetchone(), (0,))
                    with self.assertRaisesRegex(sqlite3.OperationalError, "readonly"):
                        db.execute("DELETE FROM grants WHERE 0")
                else:
                    # The deserialized copy has no file-level write protection.
                    self.assertEqual(connect.call_args_list[1:], [call(":memory:")])
        self.assertEqual(self.path.read_bytes(), before)

    def test_cli_requires_filename_and_recovers(self):
        for suffix in ("/", "/."):
            with self.subTest(suffix=suffix), TemporaryDirectory() as folder:
                target = Path(folder) / "x"
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "casaubon.catalog_sqlite", str(target) + suffix],
                    cwd=ROOT, capture_output=True, text=True,
                )
                self.assertEqual(list(target.parent.iterdir()), [])
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("filename", result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                invoke("-B", "-m", "casaubon.catalog_sqlite", str(target))
                with self.sql.readonly(target) as db:
                    self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(), ("ok",))
                    self.assertEqual(
                        db.execute("SELECT document, literal, locator FROM grants "
                                   "ORDER BY position").fetchall(),
                        [(key, grant, loc) for key, doc in DOCS.items()
                         for grant, loc in doc.claims.items()],
                    )

    def test_cli_missing_parent_and_recovery(self):
        target = self.path.parent / "missing" / "x"
        for suffix in ("/", "/.", ""):
            with self.subTest(suffix=suffix):
                result = subprocess.run(
                    [sys.executable, "-B", "-m", "casaubon.catalog_sqlite", str(target) + suffix],
                    cwd=ROOT, capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("Traceback", result.stderr)
                self.assertIn("filename" if suffix else target.parent.name, result.stderr)
                self.assertEqual(list(self.path.parent.iterdir()), [])
        target.parent.mkdir()
        invoke("-B", "-m", "casaubon.catalog_sqlite", str(target))
        with self.sql.readonly(target) as db:
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(), ("ok",))

    def test_export_requires_filename(self):
        for suffix in ("/", "/."):
            with self.subTest(suffix=suffix), TemporaryDirectory() as folder:
                target = Path(folder) / self.path.name
                with self.assertRaisesRegex(ValueError, "filename"):
                    self.sql.export(str(target) + suffix)
                self.assertEqual(list(target.parent.iterdir()), [])
                self.sql.export(Path(str(target) + suffix))
                self.assertTrue(target.is_file())

    def test_readonly_requires_filename(self):
        self.sql.export(str(self.path))
        before = self.path.read_bytes()
        for suffix in ("/", "/."):
            with self.subTest(suffix=suffix):
                raw = str(self.path) + suffix
                with self.assertRaisesRegex(ValueError, "filename"):
                    with self.sql.readonly(raw):
                        self.fail("opened a directory spelling as a snapshot")
                self.assertEqual(self.path.read_bytes(), before)
                with self.sql.readonly(Path(raw)) as db:
                    self.assertEqual(db.execute("PRAGMA query_only").fetchone(), (1,))

    def test_exclusive_export_and_readonly(self):
        with self.assertRaises(sqlite3.OperationalError):
            with self.sql.readonly(self.path):
                self.fail("opened missing file")
        self.assertFalse(self.path.exists())
        self.path.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            self.sql.export(self.path)
        self.assertEqual(self.path.read_bytes(), b"keep")
        other = self.path.with_name("other")
        alias = self.path.with_name("dangling")
        alias.symlink_to(other)
        with self.assertRaises(FileExistsError):
            self.sql.export(alias)
        self.assertFalse(other.exists())
        self.sql.export(other)
        before = other.read_bytes()
        invoke("-B", "-m", "casaubon.catalog_sqlite", str(other), ok=False)
        with self.sql.readonly(other) as db:
            self.assertEqual(db.execute("PRAGMA foreign_keys").fetchone(), (1,))
            self.assertEqual(db.execute("PRAGMA query_only").fetchone(), (1,))
            with self.assertRaises(sqlite3.OperationalError):
                db.execute("DELETE FROM grants")
        self.assertEqual(other.read_bytes(), before)
