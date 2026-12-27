"""Compare explicit questions in two independently replayed UTF-8 transcripts."""
import argparse
from collections import Counter, defaultdict, deque
import json
from pathlib import Path
import re
import sys

from . import dialogue


def _questions(lines, label):
    session = dialogue.Session(label=label)
    scopes = []
    reading_lines = {}
    questions = []
    groups = defaultdict(list)
    for text in lines:
        prior = len(session.samples)
        try:
            reply = session.turn(text)
        except ValueError as error:
            raise ValueError(f"{label}:{session.line} {error}") from error
        if len(session.stack) > len(scopes):
            scopes.append((session.line, reading_lines.copy()))
        elif len(session.stack) < len(scopes):
            _, reading_lines = scopes.pop()

        # Only inspect the operator after the interpreter has accepted the move.
        parts = text.partition("#")[0].split(None, 2)
        if len(parts) != 3:
            continue
        actor, op, body = parts
        if op == "read":
            key, _ = body.split()
            reading_lines[actor, key] = session.line
        if op != "?":
            continue
        people = actor.split("&")
        readings = {n: session.voices[n].lexicon.copy() for n in people}
        q = dict(line=session.line, text=text.rstrip("\r\n"), actor=actor,
                 wording=" ".join(body.lower().split()), pushes=[line for line, _ in scopes],
                 readings=readings,
                 reading_lines={n: {key: reading_lines[n, key] for key in lexicon}
                                for n, lexicon in readings.items()})
        questions.append(q)
        if len(session.samples) == prior:
            q["diagnostic"] = reply[0]
            continue

        _, _, formula, verdict, _ = session.samples[-1]
        docs, local = session.context(people)
        known = dialogue.close(docs, local)
        proofs = {p: list(known[p].lines()) if p in known else None
                  for p in (formula, dialogue.flip(formula))}
        q.update(formula=formula, verdict=verdict.upper(), documents=list(docs),
                 local=local, proofs=proofs)
        groups[actor, formula].append(q)
    if scopes:
        raise ValueError(f"{label}:{scopes[-1][0]} Unclosed supposition (missing pop).")
    for group in groups.values():
        for i, question in enumerate(group, 1):
            question["occurrence"] = [i, len(group)]
    return questions


def _grounds(q):
    # A shifted line number does not change the local speaker or signed claim.
    return {p: [re.sub(r", turn [0-9]+$", "", step) for step in steps or ()]
            for p, steps in q["proofs"].items()}


def _wording_counts(questions, matched):
    return Counter((q["actor"], q["wording"]) for q in questions
                   if "formula" in q and q["line"] not in matched)


def compare(left, right, left_label="left", right_label="right"):
    """Return JSON-ready rows for two iterables of physical lines, starting empty."""
    before = _questions(left, left_label)
    after = _questions(right, right_label)
    pairs = {}
    used = set()
    for field, kind in (("formula", "typed"), ("wording", "meaning")):
        if kind == "meaning":
            # Snapshot both sides before the first wording match consumes a candidate.
            left_counts = _wording_counts(before, pairs)
            right_counts = _wording_counts(after, used)
        candidates = defaultdict(deque)
        for q in after:
            if "formula" in q and q["line"] not in used:
                candidates[q["actor"], q[field]].append(q)
        for q in before:
            if "formula" not in q or q["line"] in pairs:
                continue
            queue = candidates.get((q["actor"], q[field]))
            if queue:
                match = queue.popleft()
                pairs[q["line"]] = kind, match
                used.add(match["line"])

    rows = []
    for q in before:
        default = "diagnostic" if "diagnostic" in q else "deletion"
        kind, match = pairs.get(q["line"], (default, None))
        changes = []
        if kind == "typed":
            if q["verdict"] != match["verdict"]:
                changes.append("verdict")
            if _grounds(q) != _grounds(match):
                changes.append("grounds")
        row = dict(kind=kind, left=q, right=match, changes=changes)
        if kind == "meaning":
            key = q["actor"], q["wording"]
            row["wording_candidates"] = dict(left=left_counts[key], right=right_counts[key])
        rows.append(row)
    for q in after:
        if q["line"] not in used:
            kind = "diagnostic" if "diagnostic" in q else "insertion"
            rows.append(dict(kind=kind, left=None, right=q, changes=[]))
    return rows


def _display(text):
    return "".join(c if c.isprintable() else ascii(c)[1:-1] for c in text)


def render(rows):
    """Display each alignment with both original questions and selected proofs."""
    lines = ["Match by actor and signed formula, then remaining wording, in occurrence order.",
             "Repeated matches are provisional. Diagnostics stay unpaired."]
    for row in rows:
        kind = row["kind"]
        title = kind if kind != "meaning" else "meaning changed (same wording)"
        if "wording_candidates" in row:
            counts = row["wording_candidates"]
            title += f' · wording candidates: left {counts["left"]}, right {counts["right"]}'
        if kind == "typed":
            title += " · " + (", ".join(row["changes"]) or "same verdict and grounds")
        if row["left"] and row["right"]:
            if len(row["left"]["pushes"]) != len(row["right"]["pushes"]):
                title += " · different supposition depths"
        lines.append("\n" + title)
        for side in ("left", "right"):
            q = row[side]
            if q is None:
                continue
            lines.append(f'  {side}:{q["line"]}  {_display(q["text"])}')
            lines.append(f'    open pushes {q["pushes"]}  readings {q["readings"]}'
                         f'  reading lines {q["reading_lines"]}')
            if "diagnostic" in q:
                lines.append("    " + _display(q["diagnostic"]))
                continue
            i, total = q["occurrence"]
            lines.append(f'    {q["verdict"]}  {q["formula"]}  occurrence {i}/{total}')
            for proof in q["proofs"].values():
                lines.extend("      " + step for step in proof or ())
    if not rows:
        lines.append("No questions.")
    return "\n".join(lines)


def _read_lines(path):
    data = path.read_bytes()
    try:
        return data.decode("utf-8").splitlines()
    except UnicodeDecodeError as error:
        prefix = data[:error.start].decode("utf-8")
        # Give splitlines a character on the failing line even after a separator.
        line = len((prefix + "?").splitlines())
        raise ValueError(f"{path}:{line} Invalid UTF-8 at byte {error.start + 1}.") from error


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    parser.add_argument("--json", action="store_true", help="include effective documents and claims")
    args = parser.parse_args(argv)
    try:
        rows = compare(_read_lines(args.left), _read_lines(args.right),
                       str(args.left), str(args.right))
    except (OSError, ValueError) as error:
        parser.error(_display(str(error)))
    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        print(f"left = {_display(str(args.left))}\nright = {_display(str(args.right))}")
        print(render(rows))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
