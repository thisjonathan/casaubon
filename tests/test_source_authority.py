"""Exercise the registry through the catalog's JSON boundary."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from casaubon import registry


class SourceAuthorityTests(unittest.TestCase):
    def setUp(self):
        tree = TemporaryDirectory()
        self.addCleanup(tree.cleanup)
        self.root = Path(tree.name)
        folder = self.root / "07-wills"
        folder.mkdir()
        (folder / "dialogue.txt").touch()
        self.path = folder / "case.json"
        source = registry.SOURCES / folder.name / "case.json"
        self.data = json.loads(source.read_text(encoding="utf-8"))

    def discover_url(self, url, title="θε\u0301λημα"):
        record = self.data["documents"]["681"]
        record.update(title=title, url=url)
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        return registry.discover(self.root)[1]["681"]

    def test_preserves_source_spelling_and_grants(self):
        for url in (registry.DOCS["681"].url, "HTTPS://ExAmPle.org:443/θε\u0301λημα?q=@#§8",
                    "https://xn--bcher-kva.example/", "https://192.0.2.1:65535/",
                    "https://[2001:db8::1]:1/", "https://123.example/"):
            with self.subTest(url=url):
                book = self.discover_url(url)
                self.assertEqual((book.title, book.url), ("θε\u0301λημα", url))
                self.assertEqual(book.claims, registry.DOCS["681"].claims)

    def test_ipv6_source_spelling_and_documented_edition_links(self):
        from casaubon import catalog

        rows = json.loads((registry.SOURCES / "catalog.json").read_text(encoding="utf-8"))
        passage = next(row for row in rows if row["id"] == "leo-cross")
        path = self.root / "catalog.json"
        guide = (registry.ROOT / "docs/registry/README.md").read_text(encoding="utf-8")
        for host in ("[::]", "[2001:db8::1]"):
            for port in ("", ":1", ":443"):
                for suffix in ("", "/[x]"):
                    url = f"https://{host}{port}{suffix}"
                    with self.subTest(url=url):
                        book = self.discover_url(url)
                        path.write_text(json.dumps([{**passage, "url": url}]), encoding="utf-8")
                        entry, = catalog.load(path)
                        self.assertEqual((book.url, entry.url), (url, url))
                        self.assertEqual(book.claims, registry.DOCS["681"].claims)
                        self.assertEqual(entry.grants, tuple(passage["grants"]))
        self.assertIn("`[Edition](https://[::])`", guide)
        self.assertIn("`[Edition](https://[2001:db8::1]:1/%5Bx%5D)`", guide)

    def test_documented_whole_url_printability(self):
        title = "A\u200bB"
        for url in ("https://a/\u200b", "https://a/?q=\u200b", "https://a/#\u200b"):
            with self.subTest(url=url):
                with self.assertRaisesRegex(ValueError, r"case\.json.*681.*url.*must be printable"):
                    self.discover_url(url, title)
        for url in ("https://a/%E2%80%8B", "https://a/θε\u0301λημα"):
            with self.subTest(url=url):
                book = self.discover_url(url, title)
                self.assertEqual((book.url, book.title), (url, title))

        page = registry.ROOT / "docs/registry/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        links = guide.partition("### Check a source link")[2].partition("\n### ")[0]
        for example in ("str.isprintable()", "U+200B", r"https://a/\u200b",
                        "https://a/%E2%80%8B", r"https://a/θε\u0301λημα", r"A\u200bB"):
            self.assertIn(example, links)

    def test_rejects_ambiguous_or_invalid_authorities(self):
        for authority in (
            "user:pass@example.org", "@example.org", "good.example\\@other.example",
            "example.org:", "example.org:0", "example.org:65536", "example.org:+1",
            "example.org:４", "[::1]junk", "[fe80::1%25zone]", "a..org", ".org", "org.",
            "-a.org", "a-.org", "bad_name.org", "a" * 64 + ".org", ".".join(["a" * 63] * 4),
            "127.1", "2130706433", "0177.0.0.1", "256.0.0.1", "0x7f000001", "a.0x", "a.123",
            "%65xample.org", "xn--bß.example", "\u115f.example", "a\u115fb.example",
            "K.example", "xn--a.example", "a\u200bb.example", "xn--osd.example",
            "xn----bga.example", "xn----9fa.example", "example.org:000001",
        ):
            with self.subTest(authority=authority):
                with self.assertRaisesRegex(ValueError, "case.json.*681.*url"):
                    self.discover_url(f"https://{authority}/")

    def test_rejects_controls_before_parsing_and_in_path(self):
        for char in ("\x00", "\t", "\n", "\r", " ", "\x7f", "\x80", "\x9f", "\\"):
            for url in (char + "https://example.org/", "https://example.org/a" + char + "b"):
                with self.subTest(url=url):
                    with self.assertRaisesRegex(ValueError, "681.*url"):
                        self.discover_url(url)
