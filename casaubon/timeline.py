"""Watch a signed formula through a case, from one speaker's or a pool's perspective."""
import argparse
import json
import re
import sys

from . import dialogue
from .registry import get_case


def _snapshot(session, people, question):
    documents, local = session.context(people)
    known = dialogue.close(documents, local)
    speakers = {}
    for name in people:
        voice = session.voices.get(name, dialogue.Speaker())
        speakers[name] = {
            "documents": list(voice.books),
            "claims": voice.claims.copy(),
            "readings": voice.lexicon.copy(),
        }
    return {
        "depth": len(session.stack),
        "shared": list(session.books),
        "speakers": speakers,
        "documents": list(documents),
        "local": local,
        "verdict": dialogue.status(known, question).upper(),
        "proofs": {
            p: list(known[p].lines()) if p in known else None
            for p in (question, dialogue.flip(question))
        },
    }


def _changes(before, after):
    changes = {}
    for sign, old in before["proofs"].items():
        new = after["proofs"][sign]
        if old != new:
            changes[sign] = "gained" if old is None else "lost" if new is None else "replaced"
    return changes


def trace(lines, who, question, label="session"):
    """Return the actual Session and a JSON-ready record of its nonempty turns."""
    people = who.split("&")
    if not all(re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", name) for name in people):
        raise ValueError("Expected a speaker or an &-separated pool, e.g. A or A&B.")
    if " ".join(question.lower().split()).lstrip("! ") in dialogue.PHRASES:
        raise ValueError("Watch an explicit signed formula, e.g. count(naturalwills,one).")
    try:
        question = dialogue.typed(question)
    except ValueError as error:
        raise ValueError(f"Watch an explicit signed formula. {error}") from error

    session = dialogue.Session(label=label)
    before = _snapshot(session, people, question)
    turns = []
    record = {"source": label, "perspective": who, "question": question,
              "initial": before, "turns": turns}
    openings = []
    for line in lines:
        try:
            reply = session.turn(line)
        except ValueError as error:
            raise ValueError(f"{label}:{session.line} {error}") from error
        if not reply:
            continue
        after = _snapshot(session, people, question)
        if after["depth"] > before["depth"]:
            openings.append(session.line)
        elif after["depth"] < before["depth"]:
            openings.pop()
        turns.append({
            "line": session.line, "text": line.strip(), "reply": reply,
            "before": before, "after": after,
            "verdict_changed": before["verdict"] != after["verdict"],
            "evidence_changes": _changes(before, after),
        })
        before = after
    if openings:
        raise ValueError(f"{label}:{openings[-1]} Unclosed supposition (missing pop).")
    return session, record


def _context(state):
    yield "shared", state["shared"]
    for name, speaker in state["speakers"].items():
        for field, value in speaker.items():
            yield f"{name} {field}", value
    yield "effective documents", state["documents"]
    yield "effective local", state["local"]


def _display(value):
    if isinstance(value, dict):
        return ", ".join(f"{k} = {v}" for k, v in value.items()) or "none"
    return ", ".join(value) or "none"


def render(record):
    """Show context deltas and the full branches affected by each move."""
    initial = record["initial"]
    lines = [f'{record["source"]}  watch {record["perspective"]} ? {record["question"]}',
             f'Initially {initial["verdict"]} with no grants, readings or commitments, '
             f'depth {initial["depth"]}.']
    for turn in record["turns"]:
        old, new = turn["before"], turn["after"]
        lines.extend(["", f'{turn["line"]:>3}  {turn["text"]}',
                      f'     reply  {turn["reply"][0]}',
                      f'     watch  {old["verdict"]} → {new["verdict"]}  '
                      f'depth {old["depth"]} → {new["depth"]}'])
        prior = dict(_context(old))
        for key, value in _context(new):
            if prior[key] != value:
                lines.append(f"     {key}  {_display(prior[key])} → {_display(value)}")
        for sign, change in turn["evidence_changes"].items():
            lines.append(f"     {change} proof of {sign}")
            for side in ("before", "after"):
                proof = turn[side]["proofs"][sign]
                if proof:
                    lines.append(f"       {side}")
                    lines.extend("         " + step for step in proof)
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.timeline", description=__doc__)
    parser.add_argument("case", metavar="CASE", help="case number or slug")
    parser.add_argument("who", metavar="WHO", help="speaker or ordered pool, e.g. 'Q&A'")
    parser.add_argument("question", metavar="QUESTION", help="typed formula, e.g. '!concord'")
    parser.add_argument("--json", action="store_true", help="include complete snapshots and replies")
    args = parser.parse_args(argv)
    try:
        case = get_case(args.case)
        lines = case.path.read_text(encoding="utf-8").splitlines()
        _, record = trace(lines, args.who, args.question, case.name + "/dialogue.txt")
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True)
          if args.json else render(record))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
