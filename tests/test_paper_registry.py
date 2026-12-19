"""Replay the registry guide's distinction between definition and selection."""
import re
import unittest

from casaubon import catalog, dialogue, registry


class RegistryGuideTests(unittest.TestCase):
    def test_cairo_changes_the_answer_without_a_catalog_excerpt(self):
        page = registry.ROOT / "docs/registry/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        trial = re.search(r"^```plaintext\n(.*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(trial, "Missing case 07 replay")
        case = registry.get_case("07")
        self.assertEqual(case.books, ("681", "2014"))
        self.assertFalse(any(p.document in case.books for p in catalog.load()))

        moves = list(dialogue.iter_history(trial.group(1).splitlines()))
        questions = [m for m in moves if m.op == "?"]
        self.assertEqual([m.actors for m in questions], [("A",), ("A",), ("B",), ("B",)])
        self.assertEqual(questions[0].reply[0].split()[0], "AMBIGUOUS")
        self.assertEqual(questions[0].samples, ())
        personal = "count(personalwills,one)"
        self.assertEqual([s[:4] for m in questions for s in m.samples], [
            (("681",), (), "count(naturalwills,one)", "opposed"),
            (("681",), (), personal, "open"),
            (("681", "2014"), (), personal, "supported"),
        ])
        self.assertEqual(registry.DOCS["2014"].claims[personal],
                         "§8, natural faculties and personal will")

        final = moves[-1]
        self.assertEqual(final.after.books, ("681",))
        self.assertEqual(final.after.voices["B"].books, ("2014",))
        self.assertEqual(final.post_status(personal, ("A",)), "open")
