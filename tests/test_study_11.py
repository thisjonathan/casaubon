"""Check the historical index and replay the printed case 11 exercise."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/11-counterpositions.md"
ORIGINAL = ROOT / "sources/11-counterpositions/dialogue.txt"


class CounterpositionStudyTests(unittest.TestCase):
    def test_evidence_and_clashes(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = {p.id: p for p in catalog.load()}
        for key in ("arius-ages", "arius-before", "nicaea-before", "chalcedon-natures"):
            p = passages[key]
            for detail in (p.id, p.url, p.locator, p.excerpt, p.gloss):
                self.assertIn(detail, guide)

        rows = [line for line in guide.splitlines() if line.startswith("| `")]
        self.assertEqual(len(rows), 10)
        session = dialogue.replay(ORIGINAL, quiet=True)
        self.assertEqual(len(session.samples), 27)
        clashes = [s for s in session.samples if s[3] == "both"]
        self.assertEqual(len(clashes), 13)
        for (doc,), local, query, _, label in clashes:
            known = dialogue.close((doc,))
            trial, = [p for p in local if dialogue.status(known, p) == "opposed"]
            matches = [row for row in rows if row.startswith(f"| `{trial}` |")]
            self.assertEqual(len(matches), 1, trial)
            row = matches[0]
            self.assertIn(label.split(" & ")[-1], row)
            self.assertTrue(row.endswith(f"| `{query}` |"), row)
            self.assertIn(f"[{doc}](../../sources/{DOCS[doc].case}/case.json#", row)
            self.assertIn(DOCS[doc].url, guide)
            proof = known[dialogue.flip(trial)]
            grant = proof.premises[0].claim if proof.premises else proof.claim
            self.assertIn(f"`{grant}`", row)
            self.assertIn(DOCS[doc].claims[grant], row)

        lines = ORIGINAL.read_text(encoding="utf-8").splitlines()
        prior, ages = "priorabsence(word)", "beforeages(word)"
        for numbers, claim, expected in [
            ((4, 13, 15), prior, [(prior, "both")]),
            ((4, 14, 15, 16), ages, [(prior, "opposed"), (ages, "supported")]),
        ]:
            with self.subTest(lines=numbers):
                trial = dialogue.run([lines[n - 1] for n in numbers], quiet=True)
                self.assertEqual(trial.samples[0][:4], ((), (), claim, "open"))
                self.assertEqual([row[:4] for row in trial.samples[1:]], [
                    (("325",), (claim,), query, status) for query, status in expected
                ])

        reduced = dialogue.run([lines[n - 1] for n in (9, 38, 40, 41)], quiet=True)
        self.assertEqual([s[2:4] for s in reduced.samples], [
            ("count(naturalwills,one)", "open"),
            ("count(naturalwills,two)", "both"),
            ("count(operations,two)", "supported"),
        ])

    def test_printed_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        self.assertIn("Reader ~ count(subjects,two)", blocks[0])
        session = dialogue.Session()
        saved = None
        for line in blocks[0].splitlines():
            move, _, expected = line.partition("#")
            if move.strip() == "push":
                saved = session.snapshot()
            reply = session.turn(line)
            if move.strip() == "pop":
                self.assertIsNotNone(saved)
                self.assertEqual(session.snapshot().voices, saved.voices)
            if any(op in move for op in (" ? ", " + ", " ~ ")):
                self.assertEqual(reply[0].removeprefix("BEFORE COMMITMENT  ").split()[0],
                                 expected.strip(), line)
        self.assertIsNotNone(saved)
        self.assertEqual(session.stack, [])

        prior, ages = "priorabsence(word)", "beforeages(word)"
        two = "count(subjects,two)"
        council, letter = ("325",), ("Arius",)
        reply_docs, pool = ("Nestorius",), ("431", "Nestorius")
        self.assertEqual([s[:4] for s in session.samples], [
            (council, (), prior, "opposed"),
            (council, (), ages, "open"),
            (letter, (), prior, "supported"),
            (letter, (), ages, "supported"),
            (council + letter, (), prior, "both"),
            (council + letter, (), ages, "supported"),
            (reply_docs, (), "christotokos(mary)", "supported"),
            (reply_docs, (), two, "open"),
            (("431",), (), two, "opposed"),
            (pool, (), two, "opposed"),
            (reply_docs, (), two, "open"),
            (reply_docs, (two,), two, "supported"),
            (pool, (two,), two, "both"),
            (reply_docs, (), two, "open"),
            (pool, (), two, "opposed"),
        ])

    def test_ephesus_birth_trial_leaves_subject_count_open(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        link = "04-ephesus.md#try-the-readings-side-by-side"
        self.assertIn(f"]({link})", guide)
        target, anchor = link.split("#")
        study = GUIDE.parent / target
        self.assertTrue(study.is_file(), study)
        sections = re.split(r"^## ", study.read_text(encoding="utf-8"), flags=re.M)
        matches = [s for s in sections
                   if s.partition("\n")[0].lower().replace(" ", "-") == anchor]
        self.assertEqual(len(matches), 1)
        block = re.search(r"^```text\n(.*?)^```$", matches[0], re.M | re.S)
        self.assertIsNotNone(block)
        session = dialogue.run(block[1].splitlines(), quiet=True)
        birth = "born(word,mary,human)"
        titles = [(local, status) for docs, local, query, status, _ in session.samples
                  if docs == ("Nestorius",) and query == "theotokos(mary)"]
        self.assertEqual(titles, [((), "open"), ((birth,), "supported"), ((), "open")])

        two = "count(subjects,two)"
        trial = re.search(r"^```text\n(.*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(trial)
        self.assertIn(f"`Reader + {birth}`", guide)
        variant = trial[1].replace(f"Reader + {two}", f"Reader + {birth}")
        replay = dialogue.run(variant.splitlines(), quiet=True)
        counts = [(docs, status) for docs, local, query, status, _ in replay.samples
                  if local == (birth,) and query == two]
        self.assertEqual(counts, [(("Nestorius",), "open"),
                                  (("431", "Nestorius"), "opposed")])
