"""Scripted process for offline demonstrations and failure injection."""

import json
import subprocess
import sys
import time
from pathlib import Path


def partial():
    return {
        "outcome": "partial",
        "summary": "Offline demonstration. No inference performed.",
        "claims": [],
        "reproduction": [],
        "limitations": ["Fixture only"],
        "objection": "No research evidence",
        "question_for_owner": "Which observation would settle this?",
        "artifacts": [],
        "followups": [],
    }


def negative():
    return dict(
        partial(),
        outcome="bounded_negative",
        summary="No second line in the fixture.",
        question_for_owner="",
        limitations=["Domain: README.md", "Strategy: count lines", "Stop: EOF"],
        reproduction=["wc -l README.md"],
        claims=[
            {
                "kind": "computation",
                "statement": "One line",
                "scope": "fixture",
                "evidence": ["README.md"],
            }
        ],
    )


def answer(name):
    if name == "critic":
        return {
            "verdict": "pass",
            "observed": ["Independently counted one line in README.md"],
            "objection": "An extra newline could change this",
            "reproduction": "Confirmed against file",
            "reproduction_status": "reproduced",
            "criteria_basis": "computation",
            "qualifications": ["Only the pinned README.md was examined."],
            "unresolved": [],
            "followups": [],
        }
    if name == "replan":
        return {"proposals": []}
    if name == "editorial":
        return {"reviewed": [], "findings": []}
    if name == "planner":
        return {
            "seeds": [
                {
                    "key": "planned",
                    "role": "research",
                    "priority": 40,
                    "inputs": [],
                    "depends_on": [],
                    "question": "Count lines?",
                    "accept": ["Report the count"],
                }
            ]
        }
    if name == "negative":
        return negative()
    return partial()


if __name__ == "__main__":
    prompt = sys.stdin.read()
    step = json.loads(Path(sys.argv[1]).read_text())
    if step["kind"] == "editorial" and "result" not in step:
        studies = json.loads(prompt.splitlines()[-1])["inputs"]
        step["result"] = dict(answer("editorial"), reviewed=studies)
    if step["kind"] == "historian" and "result" not in step:
        excerpt = json.loads(prompt.splitlines()[-1])["excerpt"]
        step["result"] = dict(quotation=excerpt[:200], minimal_reading="Fixture",
                              rival_reading="Alternative", missing_evidence="Context")
    if step["kind"] == "synthesis" and "result" not in step:
        step["result"] = dict(results=[], common_theorem="None", duplicate_definitions="None",
                              modeling_choices="Fixture", historical_objection="None",
                              retire="Repetition", next_result="Check coverage")
    if step.get("grandchild"):
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
        print(json.dumps({"pid": child.pid}), flush=True)
    time.sleep(step.get("delay", 0))
    if step.get("bytes"):
        print("x" * step["bytes"])
    if "error" in step:
        print(step["error"], file=sys.stderr)
        sys.exit(1)
    if not step.get("missing"):
        Path(sys.argv[2]).write_text(
            step.get("raw", json.dumps(step.get("result", answer(step["kind"]))))
        )
    print(step.get("events", '{"type":"turn.completed"}'))
