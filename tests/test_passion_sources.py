"""Keep the two excerpt readings separate from the original letters."""
import unittest

from casaubon.certify import sessions
from casaubon.dialogue import close, documents, run, status
from casaubon.registry import CASES, DOCS, ROOT
from tests.test_sources import invoke


class PassionSources(unittest.TestCase):
    def test_excerpt_provenance(self):
        human = "suffered(word,human)"
        cross = "crucified(word,human)"
        for key, url, locator, grants in (
            ("Cyril12", "https://www.papalencyclicals.net/councils/ecum03.htm",
             "Twelve Anathemas, 12", {human, cross}),
            ("Leo28", "https://www.newadvent.org/fathers/3604028.htm",
             "Letter 28 to Flavian, V, opening paragraph", {cross}),
        ):
            with self.subTest(key=key):
                self.assertIn(key, CASES["04"].books)
                doc = DOCS[key]
                self.assertEqual(doc.url, url)
                self.assertEqual(set(doc.claims), grants)
                self.assertIn(locator, doc.claims[cross])
                trace = invoke("-m", "casaubon", "source", key, human)
                for part in (url, "sources/04-ephesus/case.json", locator,
                             "SUPPORTED  " + human):
                    self.assertIn(part, trace)
                if key == "Cyril12":
                    self.assertIn(human + "  ←  Cyril12", trace)
                    self.assertNotIn("←  cross", trace)
                else:
                    self.assertIn(human + "  ←  cross", trace)
                    self.assertIn(cross + "  ←  Leo28", trace)

    def test_compare_separate_closures(self):
        queries = ("suffered(word,human)", "crucified(word,human)",
                   "suffered(word,divine)", "suffered(child,human)")
        for key, expected in (
            ("431", ("supported", "open", "opposed", "supported")),
            ("Nestorius", ("open", "open", "opposed", "open")),
            ("Cyril12", ("supported", "supported", "open", "open")),
            ("Leo28", ("supported", "supported", "open", "open")),
        ):
            with self.subTest(key=key):
                known = close((key,))
                self.assertEqual(tuple(status(known, q) for q in queries), expected)
        self.assertEqual(documents("seven"), ("325", "381", "431", "451", "553", "681", "787"))

    def test_certificates_use_the_selected_excerpt(self):
        for key in ("Cyril12", "Leo28"):
            with self.subTest(key=key):
                trial = run([f"A uses {key}", "A read suffering flesh",
                             "A ? God suffered"], quiet=True)
                certificate = sessions(trial.samples, "Trial")
                self.assertIn(f"= from-{key}-1 read-{key}", certificate)
                self.assertEqual("= rule-cross " in certificate, key == "Leo28")
                self.assertIn("Status Grants (affirm (p-suffered t-word t-human)) supported",
                              certificate)

    def test_guide_inventory(self):
        index = (ROOT / "sources/README.md").read_text(encoding="utf-8")
        self.assertEqual((len(CASES), len(DOCS)), (13, 22))
        for case in CASES.values():
            entry, = [r for r in index.splitlines()
                      if r.startswith("| [") and f"({case.name}/README.md)" in r.split("|")[1]]
            for key in case.books:
                self.assertIn(f"`{key}`", entry)
        row = next(line for line in index.splitlines() if "(04-ephesus/README.md)" in line)
        case = (CASES["04"].folder / "README.md").read_text(encoding="utf-8")
        for key in CASES["04"].books:
            self.assertIn(f"`{key}`", row)
            self.assertIn(f"({DOCS[key].url})", case)
