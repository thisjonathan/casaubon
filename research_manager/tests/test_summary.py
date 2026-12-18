from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch

from fixture import Repo

from research_manager import terminal
from research_manager.fake import negative
from research_manager.store import parse


class Summary(Repo):
    def test_end_of_run_and_replay(self):
        self.add()
        self.cli("summary", "demo", code=3)
        proposal = {
            "role": "research",
            "question": "Count words?",
            "accept": ["Count"],
            "why": "New unit",
        }
        result = dict(negative(), followups=[proposal, proposal])
        text = self.cli("run", "demo", *self.script({"a/work": {"result": result}}))
        self.assertIn("Run summary · demo", text)
        self.assertIn("T001 · bounded negative · critic pass · computation only", text)
        self.assertIn(result["summary"], text)
        self.assertIn("./rmgr review T002", text)
        self.assertIn("1 admitted · 1 declined (duplicate question)", text)
        self.assertIn("./rmgr report demo", text)
        before = self.db("SELECT * FROM events")
        self.assertEqual(text, self.cli("summary", "demo", "--no-color"))
        data = parse(self.cli("summary", "demo", "--json"))
        self.assertEqual(data["by_purpose"], {"work": 2, "critic": 1})
        self.assertEqual(data["followups"], ["T002"])
        self.assertEqual(data["stop_reason"], "waiting")
        self.assertEqual(self.db("SELECT * FROM events"), before)
        self.cli("decide", "T002", "reject", "--revision", "1", "--note", "Stop here")
        self.cli("cancel", "T001")
        self.assertEqual(data, parse(self.cli("summary", "demo", "--json")))
        second = parse(self.cli("run", "demo", "--json"))
        self.assertEqual(second["calls"], 0)
        self.assertEqual(second["campaign_calls"], 3)
        self.assertFalse(any("finding" in t for t in second["tasks"]))
        self.assertEqual(second["tasks"][1]["state"], "stale")

    def test_retry_and_call_limit(self):
        self.add()
        script = {"work": [{"raw": "[]"}, {"kind": "negative"}]}
        data = parse(self.cli("run", "demo", "--json", "--max-calls", "2", *self.script(script)))
        self.assertEqual(data["calls"], 2)
        self.assertEqual(data["retries"], 1)
        self.assertEqual(data["by_purpose"], {"work": 2})
        self.assertEqual(data["tasks"][0]["state"], "awaiting_critic")
        text = self.cli("summary", "demo")
        self.assertIn("call limit", text)
        self.assertIn("All 2 campaign calls used", text)
        self.assertIn("Awaiting critic (1) · T001", text)
        self.assertNotIn("./rmgr run demo", text)
        self.assertNotIn("Resume with", self.cli("report", "demo"))

    def test_summary_on_follow_only_for_a_new_stop(self):
        self.add()
        self.cli("pause", "demo")
        self.cli("run", "demo")
        store = SimpleNamespace(
            rows=self.db,
            sql=self.db,
            one=lambda *args: self.db(*args)[0],
            campaign=lambda cid: self.db("SELECT * FROM campaigns WHERE id=?", cid)[0],
        )

        def finish(_):
            # A second stop arrives after the viewer has read the history.
            if timer.sleep.call_count > 1:
                raise KeyboardInterrupt
            self.cli("run", "demo")

        with patch.object(terminal, "time") as timer, redirect_stdout(StringIO()) as output:
            timer.monotonic.return_value = 0
            timer.sleep.side_effect = finish
            with self.assertRaises(KeyboardInterrupt):
                terminal.log(store, None, True, False)
        self.assertEqual(output.getvalue().count("Run summary · demo"), 1)
        self.assertIn("./rmgr resume demo && ./rmgr run demo", output.getvalue())
