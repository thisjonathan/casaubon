"""Source URLs must be printable before they reach the Markdown index."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from casaubon import registry


class RegistryURLTests(unittest.TestCase):
    def test_discover_requires_printable_source_urls(self):
        self.assertTrue(callable(getattr(registry, "discover", None)))
        with TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "07-wills"
            folder.mkdir()
            (folder / "dialogue.txt").touch()
            path = folder / "case.json"
            record = {"title": "Trial", "passages": {"§8": ["union"]}}
            data = {"question": "Trial?", "documents": {"681": record}}

            def discover(url):
                record["url"] = url
                path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
                return registry.discover(root)

            for char in ("\u200b", "\u202e", "\ufeff"):
                for prefix in ("https://a/", "https://a/?q=", "https://a/#"):
                    with self.subTest(url=prefix + char):
                        with self.assertRaisesRegex(ValueError, r"case\.json.*681.*url"):
                            discover(prefix + char)

            for url in ("https://a/", "https://a/%E2%80%8B",
                        "HTTPS://ExAmPle.org:00443/θε\u0301λημα?q=λόγος#§8",
                        "https://xn--bcher-kva.example/書", "https://192.0.2.1:65535/",
                        "https://[2001:db8::1]:1/"):
                with self.subTest(url=url):
                    _, books = discover(url)
                    self.assertEqual(books["681"].url, url)
                    self.assertEqual(books["681"].claims, {"union": "§8"})
