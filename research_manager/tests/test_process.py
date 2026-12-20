"""Transport diagnostics must stay separate from research material."""

import tempfile
import unittest
from pathlib import Path

from research_manager import process
from research_manager.store import encode


RECONNECT = {
    "type": "error",
    "message": "Reconnecting... 2/5 (stream disconnected before completion: idle timeout waiting for websocket)",
}
COMPLETE = {"type": "turn.completed", "usage": {"total_tokens": 17}}
WAITING = {"type": "error", "message": "Reconnecting... waiting for network (Connection failed)"}
OUTPUT = {
    "type": "item.completed",
    "item": {
        "type": "command_execution",
        "aggregated_output": "A short quotation authorizes no new reading. Test: quota exhausted.",
    },
}


class OutcomeTests(unittest.TestCase):
    def outcome(self, *events, stderr="", exit_code=0, final=True):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            lines = [e if isinstance(e, str) else encode(e) for e in events]
            (folder / "stdout").write_text("\n".join(lines), encoding="utf-8")
            (folder / "stderr").write_text(stderr, encoding="utf-8")
            if final:
                (folder / "final").write_bytes(b"{}")
            receipt = {"reason": None, "exit": exit_code}
            process.outcome(folder, receipt)
            return receipt

    def test_recovered_connection_preserves_completed_turn(self):
        result = self.outcome(RECONNECT, OUTPUT, COMPLETE)
        self.assertIsNone(result["reason"])
        self.assertEqual(result["usage"], COMPLETE["usage"])
        self.assertEqual(self.outcome(RECONNECT, COMPLETE, final=False)["reason"], "missing final")

    def test_reconnect_needs_a_later_clean_completion(self):
        for events in (
            [OUTPUT, RECONNECT],
            [COMPLETE, RECONNECT],
            [RECONNECT, "{", COMPLETE],
            [RECONNECT, {"type": "turn.failed"}, COMPLETE],
            [{"type": "error", "message": "bad stream"}, COMPLETE],
        ):
            with self.subTest(events=events):
                self.assertEqual(self.outcome(*events)["reason"], "transient")
        self.assertEqual(self.outcome(RECONNECT, OUTPUT, COMPLETE, exit_code=1)["reason"], "transient")

    def test_numbered_retries_can_lead_to_a_network_wait(self):
        stream = [RECONNECT, WAITING, WAITING]
        self.assertIsNone(self.outcome(*stream, COMPLETE)["reason"])
        self.assertEqual(self.outcome(*stream)["reason"], "transient")
        terminal = {"type": "turn.failed", "error": {"message": "quota exhausted"}}
        self.assertEqual(self.outcome(*stream, terminal)["reason"], "provider quota")

    def test_only_provider_diagnostics_classify_a_failure(self):
        for event, reason in (
            ({"type": "error", "message": "quota exhausted"}, "provider quota"),
            ({"type": "turn.failed", "error": {"message": "Authentication failed"}}, "provider auth"),
            ({"type": "response.failed", "error": {"code": "rate_limit_exceeded"}}, "provider rate limit"),
            ({"type": "thread.failed", "message": "quotation by an author"}, "transient"),
        ):
            with self.subTest(event=event):
                self.assertEqual(self.outcome(OUTPUT, event)["reason"], reason)
        self.assertEqual(self.outcome(OUTPUT, stderr="login required", exit_code=1)["reason"], "provider login")
