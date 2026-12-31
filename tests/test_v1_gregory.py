"""Check Letter 101's passage links and the three readings of the passion."""
import json
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


class GregoryEdition(unittest.TestCase):
    def test_passage_index(self):
        directory = ROOT / "sources/_editions"
        packet = (directory / "passages.json").read_text(encoding="utf-8")
        records = [r for r in json.loads(packet) if r["document"] == "Gregory101"]
        note = directory / "gregory.md"
        self.assertTrue(note.is_file(), note)
        text = note.read_text(encoding="utf-8")
        links = re.findall(r"\[(E\d+)\]\(passages\.json#L(\d+)-L(\d+)\) ([^\n]+)", text)
        self.assertCountEqual([i for i, _, _, _ in links], [r["id"] for r in records])
        for key, first, last, locator in links:
            record = next(r for r in records if r["id"] == key)
            lines = packet.splitlines()[int(first) - 1:int(last)]
            self.assertEqual(json.loads("\n".join(lines).rstrip(",")), record)
            self.assertEqual(locator, record["locator"])
            self.assertIn(f"]({record['url']})", text)

    def test_event_readings(self):
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        cross = "crucified(word,human)"
        events, = (p for p in catalog.load() if p.id == "gregory-passion")
        self.assertEqual(events.document, "Gregory101")
        self.assertEqual(set(events.grants), {human, "!" + divine})
        grants = set(DOCS[events.document].claims)
        retained = {"theotokos(mary)", "mind(word)", "requires(intellect)"}
        self.assertEqual(grants, retained | set(events.grants))
        capacity = grants - set(events.grants)
        readings = [
            dialogue.close((events.document,)),
            dialogue.close(local=dict.fromkeys(capacity, "capacity")),
            dialogue.close(local=dict.fromkeys(capacity | {cross}, "trial")),
        ]
        self.assertEqual([set(c) for c in readings],
                         [grants, retained, retained | {cross, human}])
        self.assertEqual(readings[2][human].premises, (readings[2][cross],))
        # Restore the divine denial alone. It cannot supply the human event.
        denial = dialogue.close(local=dict.fromkeys(grants - {human}, "denial"))
        self.assertEqual(dialogue.status(denial, divine), "opposed")
        self.assertEqual(dialogue.status(denial, human), "open")
        note = ROOT / "sources/_editions/gregory.md"
        self.assertTrue(note.is_file(), note)
        rows = note.read_text(encoding="utf-8").splitlines()
        for query in (human, divine, cross):
            answers = [dialogue.status(c, query).upper() for c in readings]
            self.assertIn("| " + " | ".join([f"`{query}`", *answers]) + " |", rows)
