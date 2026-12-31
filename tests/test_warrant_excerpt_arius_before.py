"""What can a reader of the opening clause of §4 attribute to Arius?"""
import re
import unittest

from casaubon import catalog, crosswalk, dialogue
from casaubon.registry import ROOT


AGES = "beforeages(word)"
ABSENCE = "priorabsence(word)"
BEGETTING = "begotten(word,father)"


class AriusBeforeTests(unittest.TestCase):
    def test_section_four_without_the_priority_link(self):
        section_four = crosswalk.PassageReading(without_links={("arius-ages", AGES)})
        both = crosswalk.PassageReading()
        free = ((),)
        close = ((("Arius", "Church History I.4, close of letter"),),)

        def additions(reading, *queries):
            return tuple(crosswalk.minimum_passages_across_readings(
                queries, docs=("Arius",), readings=(reading,)))

        self.assertEqual(additions(section_four, ABSENCE), free)
        self.assertEqual(additions(section_four, AGES), close)
        self.assertEqual(additions(section_four, BEGETTING), close)
        self.assertEqual(additions(section_four, AGES, BEGETTING), close)
        self.assertEqual(additions(both, AGES), free)
        self.assertEqual(additions(both, BEGETTING), close)

        no_priority = crosswalk.PassageReading(
            without_links=section_four.without_links, without_grants={("Arius", AGES)})
        self.assertEqual(additions(no_priority, AGES), ())
        self.assertEqual(additions(no_priority, AGES, BEGETTING), ())
        self.assertEqual(additions(no_priority, BEGETTING), close)
        self.assertEqual(additions(no_priority, ABSENCE), free)

        local = {p: entry.id for entry in catalog.load() if entry.document == "Arius"
                 for p in entry.grants if (entry.id, p) not in section_four.without_links}
        self.assertEqual(local, {ABSENCE: "arius-before"})
        self.assertEqual(dialogue.status(dialogue.close(local=local), BEGETTING), "open")
        pooled = dialogue.close(docs=("325",), local=local)
        self.assertEqual(dialogue.status(pooled, BEGETTING), "supported")

    def test_replay_section_four_in_catalog_study(self):
        study = ROOT / "docs/research/catalog-sufficiency.md"
        self.assertTrue(study.is_file())
        blocks = re.findall(r"^```plaintext\n(.*?)^```$", study.read_text(encoding="utf-8"),
                            re.MULTILINE | re.DOTALL)
        questions = [move for block in blocks if ABSENCE in block
                     for move in dialogue.iter_history(block.splitlines()) if move.op == "?"]
        self.assertEqual([move.samples[0][:4] for move in questions], [
            ((), (ABSENCE,), AGES, "open"),
            ((), (ABSENCE,), BEGETTING, "open"),
            (("325",), (), BEGETTING, "supported"),
            (("325",), (ABSENCE,), BEGETTING, "supported"),
            ((), (ABSENCE, AGES), AGES, "supported"),
            ((), (ABSENCE, AGES), BEGETTING, "open"),
        ])
        for move in questions:
            self.assertEqual(move.text.partition("#")[2].strip(), move.samples[0][3].upper())
