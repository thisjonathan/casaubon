"""Check dialogue transcripts without emitting certificates."""
import argparse
from io import StringIO
import json
from pathlib import Path
import sys

from .dialogue import Session


def diagnostic(file, line, code, message, severity="error"):
    return dict(file=file, line=line, severity=severity, code=code, message=message)


def lint(lines, label):
    """Continue after rejected turns, using the interpreter's recovery contract."""
    session = Session(label=label)
    openings = []
    issues = []
    for line in lines:
        depth = len(session.stack)
        try:
            reply = session.turn(line)
        except ValueError as error:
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

    for line in openings:
        issues.append(diagnostic(label, line, "UNCLOSED", "Supposition needs a matching pop."))
    return sorted(issues, key=lambda issue: issue["line"])


def check_input(path):
    label = path if path is not None else "<stdin>"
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
    return lint(lines, label)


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
    args = parser.parse_args(argv)
    issues = [issue for path in args.files or [None] for issue in check_input(path)]
    if args.json:
        output = json.dumps(issues, ensure_ascii=False) + "\n"
    else:
        output = "".join(human(issue) + "\n" for issue in issues)
    sys.stdout.buffer.write(output.encode("utf-8", errors="backslashreplace"))
    if any(issue["code"] == "INPUT" for issue in issues):
        return 2
    return int(any(args.strict or issue["severity"] == "error" for issue in issues))


if __name__ == "__main__":
    sys.exit(main())
