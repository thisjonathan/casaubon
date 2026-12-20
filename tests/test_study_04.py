"""Replay the Ephesus study and distinguish proofs with the same verdict."""
import json
import re
import unittest
from dataclasses import asdict

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/04-ephesus.md"


class EphesusStudyTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        self.guide = GUIDE.read_text(encoding="utf-8")
        self.passages = {p.id: p for p in catalog.load()}
        self.catalog_lines = (ROOT / "sources/catalog.json").read_text(
            encoding="utf-8").splitlines()

    def assert_local_evidence(self, guide):
        sections = re.split(r"^#{1,6} +", guide, flags=re.MULTILINE)[1:]
        for key, lead, end in (
            ("cyril-birth", "one signed grant,", "."),
            ("nestorius-passion", "denial of suffering in the divine respect,", "."),
            ("cyril-cross", "**both** direct grants,", "."),
            ("leo-cross", "The sole grant is", ", so **cross** supplies"),
        ):
            passage = self.passages[key]
            matches = [s for s in sections if s.startswith(f"{passage.document} · ")]
            self.assertEqual(len(matches), 1, key)
            section = matches[0]
            label = f"{key} catalog range"
            links = re.findall(
                rf"\[{key}\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", section)
            self.assertEqual(len(links), 1, label)
            start, stop = map(int, links[0])
            self.assertTrue(1 <= start <= stop <= len(self.catalog_lines), label)
            span = "\n".join(self.catalog_lines[start - 1:stop])
            try:
                record = json.loads(span.removesuffix(","))
            except json.JSONDecodeError as error:
                self.fail(f"{label} does not select a complete record: {error}")
            self.assertEqual(record, dict(asdict(passage), grants=list(passage.grants)), label)
            self.assertIn(f"[{passage.edition}]({passage.url})", section)
            self.assertIn(f"**{passage.locator}**", section.splitlines())
            self.assertEqual(re.findall(r"^> (.*)$", section, re.MULTILINE),
                             [passage.excerpt], f"{key} quotation")
            self.assertIn(f"**Local gloss** · {passage.gloss}", section.splitlines())

            # Leo's inference begins in the same sentence as his sole grant.
            prose = " ".join(section.split())
            self.assertEqual(prose.count(lead), 1, key)
            clause, terminator, _ = prose.partition(lead)[2].partition(end)
            self.assertTrue(terminator, f"{key} grants")
            grants = " and ".join(f"`{claim}`" for claim in passage.grants)
            self.assertEqual(clause.strip(), grants, f"{key} grants")

    def test_local_evidence(self):
        self.assert_local_evidence(self.guide)

    def test_linked_reduction_recovers_cyrils_title_without_origin_denial(self):
        study = GUIDE.with_name("10-premises.md")
        self.assertTrue(study.is_file(), study)
        heading = "Reduce the proof by deletion"
        anchor = heading.lower().replace(" ", "-")
        self.assertRegex(self.guide, rf"\[[^\]]+\]\({re.escape(study.name)}#{anchor}\)")
        sections = re.split(r"^## ", study.read_text(encoding="utf-8"), flags=re.M)
        matches = [s for s in sections if s.startswith(heading + "\n")]
        self.assertEqual(len(matches), 1)
        blocks = re.findall(r"^```text\n(.*?)^```$", matches[0], re.M | re.S)
        self.assertEqual(len(blocks), 1)
        session = dialogue.Session()
        for line in blocks[0].splitlines():
            session.turn(line)

        title, origin = "theotokos(mary)", "originates(mary,divine)"
        for speaker in ("A", "B"):
            solo = dialogue.close(*session.context((speaker,)))
            self.assertEqual(dialogue.status(solo, title), "open")
        pool = dialogue.close(*session.context(("A", "B")))
        cyril = dialogue.close(("431",))
        self.assertEqual(dialogue.status(pool, origin), "open")
        self.assertEqual(dialogue.status(cyril, origin), "opposed")

        def argument(proof):
            return proof.claim, tuple(argument(p) for p in proof.premises)

        for known in (pool, cyril):
            self.assertEqual(dialogue.status(known, title), "supported")
        self.assertEqual(argument(pool[title]), argument(cyril[title]))

    def test_swapped_catalog_ranges(self):
        ranges = re.findall(
            r"\[(?:cyril|leo)-cross\]\(\.\./\.\./sources/catalog\.json#(L\d+-L\d+)\)",
            self.guide)
        self.assertEqual(len(ranges), 2)
        first, second = ranges
        self.assertEqual(self.guide.count(first), 1)
        self.assertEqual(self.guide.count(second), 1)
        before, _, after = self.guide.partition(first)
        swapped = before + second + after.replace(second, first)
        with self.assertRaisesRegex(AssertionError, "cyril-cross catalog range"):
            self.assert_local_evidence(swapped)

    def test_swapped_quotations(self):
        greek = self.passages["cyril-cross"].excerpt
        latin = self.passages["leo-cross"].excerpt
        self.assertEqual(self.guide.count(greek), 1)
        self.assertEqual(self.guide.count(latin), 1)
        before, _, after = self.guide.partition(greek)
        swapped = before.replace(latin, greek) + latin + after.replace(latin, greek)
        with self.assertRaisesRegex(AssertionError, "cyril-cross quotation"):
            self.assert_local_evidence(swapped)

    def test_extra_excerpt_grants(self):
        for key, original, extended in (
            ("nestorius-passion", "respect, `!suffered(word,divine)`.",
             "respect, `!suffered(word,divine)` and `christotokos(mary)`."),
            ("leo-cross", ", so **cross** supplies", " and"),
        ):
            with self.subTest(key=key):
                self.assertEqual(self.guide.count(original), 1)
                with self.assertRaisesRegex(AssertionError, f"{key} grants"):
                    self.assert_local_evidence(self.guide.replace(original, extended))

    def test_worked_dialogue(self):
        blocks = re.findall(r"^```text\n(.*?)^```$", self.guide,
                            re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        session = dialogue.Session()
        traces = {}
        diagnostics = []
        for line in blocks[0].splitlines():
            move, _, expected = line.partition("#")
            reply = session.turn(line)
            if any(op in move for op in (" ? ", " + ", " by ")):
                answer = reply[-1] if reply[0].startswith("APPLIES") else reply[0]
                self.assertEqual(answer.removeprefix("BEFORE COMMITMENT  ").split()[0],
                                 expected.strip(), move)
                if answer.startswith(("AMBIGUOUS", "BLOCKED")):
                    diagnostics.append((move.strip(), answer.split()[0]))
                traces[move.strip()] = reply
        self.assertFalse(session.stack)
        self.assertEqual(diagnostics, [
            ("C ? God suffered", "AMBIGUOUS"),
            ("N by birth", "BLOCKED"),
            ("N by title", "BLOCKED"),
        ])
        self.assertEqual(traces["N by birth"], [
            "BLOCKED  birth needs sameperson(child,word), born(child,mary,human)"])
        self.assertEqual(traces["N by title"], ["BLOCKED  title needs born(word,mary,human)"])
        c, n, a, leo, r = ("431",), ("Nestorius",), ("Cyril12",), ("Leo28",), ("1994",)
        birth, title = "born(word,mary,human)", "theotokos(mary)"
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        cross = "crucified(word,human)"
        self.assertEqual([row[:4] for row in session.samples], [
            (c, (), "originates(mary,divine)", "opposed"),
            (c, (), birth, "supported"),
            (c, (), title, "supported"),
            (c, (), human, "supported"),
            (c, (), divine, "opposed"),
            (c, (), cross, "open"),
            (n, (), "christotokos(mary)", "supported"),
            (n, (), "count(subjects,two)", "open"),
            (n, (), title, "open"),
            (n, (), human, "open"),
            (n, (), divine, "opposed"),
            (n, (), birth, "open"),
            (n, (birth,), title, "supported"),
            (n, (), title, "open"),
            (a, (), cross, "supported"),
            (a, (), human, "supported"),
            (a, (), divine, "open"),
            (leo, (), cross, "supported"),
            (leo, (), human, "supported"),
            (leo, (), divine, "open"),
            (r, (), "christotokos(mary)", "supported"),
            (r, (), title, "supported"),
        ])
        for move, origins in [
            ("C by title", ["title", "birth", "431", "431", "431"]),
            ("C ? God suffered", ["passion", "431", "431"]),
            ("A ? " + human, ["Cyril12"]),
            ("L ? " + human, ["cross", "Leo28"]),
            ("R ? " + title, ["1994"]),
        ]:
            self.assertEqual([s.split("←")[1].split()[0] for s in traces[move] if "←" in s],
                             origins, move)
