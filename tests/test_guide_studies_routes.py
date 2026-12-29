"""Check the paths offered before the numbered inventory."""
import re
import unittest

from casaubon import dialogue
from casaubon.registry import ROOT, get_case


def sections(text):
    # GitHub drops punctuation here but keeps spaces on both sides of ·.
    return {
        re.sub(r"[^\w -]", "", match[1].strip().lower()).replace(" ", "-"): match.start()
        for match in re.finditer(r"^#+[ \t]+(.+)$", text, re.M)
    }


class StudiesRoutesTests(unittest.TestCase):
    def test_from_genesis_to_first_cases_and_worked_proof(self):
        guide = ROOT / "docs/studies/README.md"
        text = guide.read_text(encoding="utf-8")
        headings = sections(text)
        self.assertIn("studies-by-question", headings)
        opening = text[:headings["studies-by-question"]]
        links = set(re.findall(r"\]\(([^)]+)\)", opening))
        for target in (
            "../history/README.md#why-would-one-maker-say-let-us",
            "../history/babel.md#which-verb-does-the-reader-choose",
            "01-nicaea.md#the-voice-in-the-anathema",
            "02-hypostasis.md#362--athanasius-and-the-alexandrian-synod",
            "#route-1-from-greek-to-a-certificate",
            "../history/divine-plurals.md#what-did-the-visitors-hear",
            "10-premises.md#where-the-speakers-need-each-other",
        ):
            with self.subTest(target=target):
                self.assertIn(target, links)
                relative, anchor = target.split("#")
                page = guide.parent / relative if relative else guide
                self.assertTrue(page.is_file(), page)
                self.assertIn(anchor, sections(page.read_text(encoding="utf-8")), page)

    def test_who_can_prove_the_title(self):
        path = get_case("10").path
        self.assertTrue(path.is_file(), path)
        lines = path.read_text(encoding="utf-8").splitlines()
        pool = ("A", "B")

        def title_queries(transcript):
            return [move for move in dialogue.iter_history(transcript)
                    if move.op == "?" and move.samples[0][2] == "theotokos(mary)"]

        queries = title_queries(lines)
        self.assertEqual([(m.actors, m.after.depth, m.samples[0][3]) for m in queries], [
            (("B",), 0, "open"), (pool, 0, "open"),
            (("B",), 1, "open"), (("A",), 1, "open"), (pool, 1, "supported"),
            (pool, 1, "both"), (pool, 0, "open"),
        ])

        # As in the Samlai control, copy the missing evidence to one party.
        # Insert it just before B's question inside the supposition.
        index = queries[2].line - 1
        trial = title_queries(lines[:index] + ["B + born(child,mary,human)"] + lines[index:])
        self.assertEqual(trial[2].actors, ("B",))
        self.assertEqual(trial[2].samples[0][3], "supported")
        self.assertEqual(trial[3].samples[0][3], "open")
        self.assertEqual(trial[4].samples[0][3], "supported")
        self.assertEqual(set(dialogue.close(*trial[4].post_context())),
                         set(dialogue.close(*queries[4].post_context())))
        self.assertEqual(trial[-1].post_context(), queries[-1].post_context())
