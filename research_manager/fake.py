"""Deterministic worker. Never contacts a provider."""
import json
from pathlib import Path
import sys


def partial():
    return dict(outcome="partial", summary="Offline demonstration. No inference performed.",
                claims=[], reproduction=[], limitations=["Fixture only"], objection="No research evidence",
                question_for_owner="Which observation would settle this?", artifacts=[], followups=[])


if __name__ == "__main__":
    sys.stdin.read()
    Path(sys.argv[-1]).write_text(json.dumps(partial()))
    print('{"type":"turn.completed"}')
