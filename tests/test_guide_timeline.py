"""Follow Chalcedon's denial into the timeline guide's hypothetical exchange."""
import json
import re
import unittest

from casaubon import dialogue, timeline
from casaubon.registry import ROOT


class TimelineGuideTests(unittest.TestCase):
    def test_reporting_and_adopting_the_same_denial(self):
        page = ROOT / "docs/timeline/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        link = re.search(r"\]\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", guide)
        self.assertIsNotNone(link)
        start, end = map(int, link.groups())
        catalog = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        passage = json.loads("\n".join(catalog[start - 1:end]).rstrip(","))
        self.assertEqual((passage["id"], passage["document"]), ("chalcedon-natures", "451"))
        claim = dialogue.elaborate("one incarnate nature", {"nature": "fusion"})
        denial = dialogue.flip(claim)
        self.assertIn(denial, passage["grants"])

        examples = [block.splitlines() for block in re.findall(
            r"```text\n(.*?)```", guide, re.S) if "B read nature fusion" in block]
        self.assertTrue(examples)
        lines = examples[0]
        moves = list(dialogue.iter_history(lines))
        use, reading, push, report, deny, pop, ask = moves
        self.assertEqual(use.after.books, (passage["document"],))
        self.assertEqual(reading.after.voices["B"].lexicon, {"nature": "fusion"})
        self.assertEqual(report.op, "~")
        self.assertEqual(report.reply[0].split()[1], denial)
        self.assertFalse(report.samples)
        self.assertEqual(report.after.voices, push.after.voices)
        self.assertEqual(deny.op, "-")
        self.assertEqual(deny.samples[0][:4], (("451",), (), denial, "supported"))
        self.assertEqual(deny.after.depth, 1)
        self.assertEqual(pop.after.voices, reading.after.voices)
        self.assertEqual(pop.after.depth, 0)
        self.assertEqual(ask.samples[0][:4], (("451",), (), claim, "opposed"))

        _, trace = timeline.trace(lines, "B", claim)
        events = timeline.evidence_history(trace, kind="direct", side="opposite")
        self.assertEqual([(e["line"], e["change"], e["verdict"]) for e in events], [
            (use.line, "gained", "OPPOSED"), (deny.line, "gained", "OPPOSED"),
            (pop.line, "retracted", "OPPOSED")])
        origin = deny.after.voices["B"].claims[denial]
        self.assertIn(origin, events[1]["proof"][0])
        self.assertEqual(events[1]["proof"], events[2]["proof"])
        self.assertTrue(all(not t["evidence_changes"] for t in trace["turns"][1:]))

        # Changing only the reading changes what B denies and where a clash occurs.
        rival = lines.copy()
        rival[reading.line - 1] = "B read nature union"
        moves = list(dialogue.iter_history(rival))
        trial = next(m for m in moves if m.op == "-")
        self.assertEqual(trial.post_status("united"), "both")
        self.assertEqual(trial.post_status(claim), "opposed")
        self.assertEqual(moves[-1].samples[0][2:4], ("united", "supported"))
