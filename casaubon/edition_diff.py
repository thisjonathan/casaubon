"""Compare two validated catalog snapshots by stable passage ID."""

import argparse
from dataclasses import asdict
from difflib import SequenceMatcher
import json
from pathlib import Path
import sys

from . import catalog
from .dialogue import flip


_GROUPS = {
    "transcription": ("excerpt",),
    "gloss": ("gloss",),
    "provenance": ("language", "work", "edition", "url", "locator"),
    "mapping": ("reading", "document", "grants"),
}


def _snapshot(path):
    rows = {}
    for passage in catalog.load(Path(path)):
        rows[passage.id] = dict(asdict(passage), grants=sorted(passage.grants))
    return rows


def _spans(old, new, label):
    # Anchor equal ends first, including in long runs of repeated letters.
    start = 0
    limit = min(len(old), len(new))
    while start < limit and old[start] == new[start]:
        start += 1
    end, stop = len(old), len(new)
    while end > start and stop > start and old[end - 1] == new[stop - 1]:
        end -= 1
        stop -= 1
    if (end - start) * (stop - start) > 1_000_000:
        raise ValueError(f"{label} exceeds 1000000 character pairs")
    if start == end or start == stop:
        return [{"before": [start, end, old[start:end]], "after": [start, stop, new[start:stop]]}]
    left, right = old[start:end], new[start:stop]
    matcher = SequenceMatcher(None, left, right, autojunk=False)
    return [
        {"before": [start + i, start + j, left[i:j]],
         "after": [start + a, start + b, right[a:b]]}
        for tag, i, j, a, b in matcher.get_opcodes() if tag != "equal"
    ]


def _changes(old, new):
    changes = {}
    for group, fields in _GROUPS.items():
        for name in fields:
            before, after = old[name], new[name]
            if before == after:
                continue
            delta = dict(before=before, after=after)
            if name == "grants":
                removed = sorted(set(before) - set(after))
                added = sorted(set(after) - set(before))
                delta.update(removed=removed, added=added, reversals=[
                    dict(before=g, after=flip(g)) for g in removed if flip(g) in added
                ])
            elif before is not None and after is not None:
                delta["spans"] = _spans(before, after, f"{old['id']}.{name}")
            changes.setdefault(group, {})[name] = delta
    return changes


def compare(before, after):
    """Read two catalog paths and return a JSON-ready report keyed by ID."""
    left, right = _snapshot(before), _snapshot(after)
    changed = {}
    for key in sorted(left.keys() & right.keys()):
        changes = _changes(left[key], right[key])
        if changes:
            changed[key] = changes
    return {
        "added": {key: right[key] for key in sorted(right.keys() - left.keys())},
        "removed": {key: left[key] for key in sorted(left.keys() - right.keys())},
        "changed": changed,
    }


def _quote(value):
    return json.dumps(value, ensure_ascii=False)


def _span(span):
    start, end, text = span
    return f"[{start}:{end}] {_quote(text)}"


def _report(report):
    if not any(report.values()):
        yield "No catalog changes."
    for kind in ("added", "removed"):
        for key, row in report[kind].items():
            yield f"{kind.title()} {key}"
            for group, fields in _GROUPS.items():
                for name in fields:
                    yield f"  {group}.{name}  {_quote(row[name])}"
    for key, groups in report["changed"].items():
        yield f"Changed {key}"
        for group, fields in groups.items():
            for name, delta in fields.items():
                yield f"  {group}.{name}  {_quote(delta['before'])} → {_quote(delta['after'])}"
                for span in delta.get("spans", ()):
                    yield f"    {_span(span['before'])} → {_span(span['after'])}"
                for reversal in delta.get("reversals", ()):
                    yield f"    Sign reversal  {reversal['before']} → {reversal['after']}"


class _ArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        printable = "".join(c if c.isprintable() else ascii(c)[1:-1] for c in message)
        super().error(printable)


def main(argv=None):
    parser = _ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--json", action="store_true", help="emit structured changes")
    args = parser.parse_args(argv)
    try:
        report = compare(args.before, args.after)
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("\n".join(_report(report)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
