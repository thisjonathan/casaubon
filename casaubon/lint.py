"""Check dialogue transcripts without emitting certificates."""
import argparse
from dataclasses import dataclass, field
from io import StringIO
import json
from pathlib import Path
import sys

from .dialogue import PHRASES, Session, close, flip


def diagnostic(file, line, code, message, severity="error"):
    return dict(file=file, line=line, severity=severity, code=code, message=message)


@dataclass
class _Binding:
    line: int
    depth: int
    speaker: str
    kind: str
    value: str
    state: str = "active"
    end: int | None = None
    shadows: list = field(default_factory=list)
    queries: list = field(default_factory=list)
    utterances: list = field(default_factory=list)
    masked: list = field(default_factory=list)

    def explain(self, label):
        parts = [f"{self.speaker} {self.kind} {self.value}"]
        parts.extend(f"shadowed at {start}, restored at {stop}" for start, stop in self.shadows)
        parts.append(f"{self.state} at {self.end}" if self.end else "active at EOF")
        if self.utterances:
            parts.append("other utterances " + ", ".join(map(str, self.utterances)))
        if self.queries:
            parts.append("query lines " + ", ".join(map(str, self.queries)))
        else:
            parts.append("never queried" if self.kind == "reading" else "never used in a query proof")
        parts.extend(f"query {item['line']} used {item['origin']} instead" for item in self.masked)
        row = diagnostic(label, self.line, "BINDING", " · ".join(parts), "info")
        row.update(vars(self))
        return row


class _Bindings:
    def __init__(self):
        self.history = []
        self.active = {}
        self.stack = []

    def bind(self, line, speaker, kind, key, value):
        slot = speaker, kind, key
        previous = self.active.get(slot)
        if previous:
            if previous.depth == len(self.stack):
                previous.state, previous.end = "superseded", line
            else:
                previous.shadows.append([line, None])
        binding = _Binding(line, len(self.stack), speaker, kind, value)
        self.active[slot] = binding
        self.history.append(binding)

    def observe(self, session, text, prior):
        line = session.line
        if len(session.stack) > len(self.stack):
            # Share the history objects so inherited uses survive restoration.
            self.stack.append(self.active.copy())
            return
        if len(session.stack) < len(self.stack):
            saved = self.stack.pop()
            for slot, binding in self.active.items():
                if binding is not saved.get(slot):
                    binding.state, binding.end = "popped", line
                    if slot in saved:
                        saved[slot].shadows[-1][1] = line
            self.active = saved
            return

        command = text.partition("#")[0].strip()
        if command.startswith("use "):
            return
        actor, op, body = command.split(None, 2)
        if op == "read":
            key, sense = body.split()
            self.bind(line, actor, "reading", key, f"{key}={sense}")
            return
        if op not in ("?", "~", "+", "-"):
            return
        phrase = " ".join(body.lower().split()).removeprefix("!").strip()
        if phrase in PHRASES:
            reading = self.active[actor, "reading", PHRASES[phrase][0]]
            (reading.queries if op == "?" else reading.utterances).append(line)
        if op == "~":
            return
        # The first sample contains the signed assertion, before any new clashes.
        query = session.samples[prior][2]
        if op == "?":
            self.question(session, actor.split("&"), query)
        else:
            self.bind(line, actor, "commitment", query, query)

    def question(self, session, people, query):
        docs, local = session.context(people)
        if not local:
            return
        # Follow both displayed derivations, respecting document and pool order.
        known = close(docs, local)
        pending = [p for p in (query, flip(query)) if p in known]
        seen = set()
        while pending:
            claim = pending.pop()
            if claim in seen:
                continue
            seen.add(claim)
            proof = known[claim]
            pending.extend(p.claim for p in proof.premises)
            if claim in local:
                for name in dict.fromkeys(people):
                    binding = self.active.get((name, "commitment", claim))
                    if binding is None:
                        continue
                    if proof.origin == session.voices[name].claims[claim]:
                        binding.queries.append(session.line)
                    else:
                        binding.masked.append(dict(line=session.line, origin=proof.origin))


def lint(lines, label, *, bindings=False):
    """Continue after rejected turns, using the interpreter's recovery contract."""
    session = Session(label=label)
    tracker = _Bindings() if bindings else None
    openings = []
    issues = []
    for line in lines:
        depth = len(session.stack)
        prior = len(session.samples)
        try:
            reply = session.turn(line)
        except ValueError as error:
            tracker = None  # File replay would stop here. Discard speculative histories.
            issues.append(diagnostic(label, session.line, "REJECTED", str(error)))
            continue
        if len(session.stack) > depth:
            openings.append(session.line)
        elif len(session.stack) < depth:
            openings.pop()
        if reply:
            code, _, message = reply[0].partition("  ")
            if code in ("AMBIGUOUS", "ILL-TYPED"):
                issues.append(diagnostic(label, session.line, code, message, "warning"))
            elif tracker:
                tracker.observe(session, line, prior)

    for line in openings:
        issues.append(diagnostic(label, line, "UNCLOSED", "Supposition needs a matching pop."))
    if tracker and not openings:
        issues.extend(binding.explain(label) for binding in tracker.history)
    return sorted(issues, key=lambda issue: issue["line"])


def check_input(path, *, bindings=False):
    label = str(path) if path is not None else "<stdin>"
    try:
        data = sys.stdin.buffer.read() if path is None else Path(path).read_bytes()
        text = data.decode("utf-8")
    except OSError as error:
        return [diagnostic(label, None, "INPUT", error.strerror or str(error))]
    except UnicodeDecodeError as error:
        prefix = data[:error.start].decode("utf-8")
        line = prefix.count("\n") + 1 if path is None else len((prefix + "?").splitlines())
        return [diagnostic(label, line, "INPUT", f"Invalid UTF-8 at byte {error.start + 1}.")]

    # Piped dialogue iterates stdin, where a bare CR stays inside a turn.
    # File replay uses read_text().splitlines(), including Unicode separators.
    lines = StringIO(text, newline="\n") if path is None else text.splitlines()
    return lint(lines, label, bindings=bindings)


def human(issue):
    location = issue["file"]
    if issue["line"] is not None:
        location += f':{issue["line"]}'
    line = f'{location}: {issue["severity"]} {issue["code"]} {issue["message"]}'
    return "".join(c if c.isprintable() else ascii(c)[1:-1] for c in line)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", help="UTF-8 transcripts (default: stdin)")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    parser.add_argument("--json", action="store_true", help="print a JSON array")
    parser.add_argument("--bindings", action="store_true",
                        help="explain reading and commitment lifetimes and query lines")
    args = parser.parse_args(argv)
    issues = [issue for path in args.files or [None]
              for issue in check_input(path, bindings=args.bindings)]
    if args.json:
        output = json.dumps(issues, ensure_ascii=False) + "\n"
    else:
        output = "".join(human(issue) + "\n" for issue in issues)
    sys.stdout.buffer.write(output.encode("utf-8", errors="backslashreplace"))
    if any(issue["code"] == "INPUT" for issue in issues):
        return 2
    return int(any(issue["severity"] == "error" or
                   (args.strict and issue["severity"] == "warning") for issue in issues))


if __name__ == "__main__":
    sys.exit(main())
