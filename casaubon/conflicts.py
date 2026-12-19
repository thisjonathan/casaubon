"""Find inclusion-minimal pooled contexts proving both signs of a typed query."""
import argparse
from itertools import combinations
import json
import re
import sys

from .dialogue import flip, status, typed
from .provenance import build_graph
from .registry import DOCS


def _trace(graph, claim):
    # Document and local grants precede rules in the provenance graph.
    step = graph[claim][0]
    if "local" in step:
        return dict(claim=claim, assumption=step["local"])
    if "document" in step:
        return dict(claim=claim, **step)
    return dict(claim=claim, rule=step["rule"], reason=step["reason"],
                premises=[_trace(graph, p) for p in step["premises"]])


def analyze(query, *, docs=(), assumptions=(), max_checks):
    """One check per subset, including the empty set. Assumptions are (name, literal) pairs."""
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("Give a positive integer for --max-checks.")
    query = typed(query)
    books = sorted(set(docs))
    for code in books:
        if code not in DOCS:
            raise ValueError(f"Unknown document {code!r}.")
    trials = {}
    for name, literal in assumptions:
        if not re.fullmatch("[A-Za-z][A-Za-z0-9]*", name) or name in trials:
            raise ValueError(f"Invalid or repeated assumption name {name!r}.")
        trials[name] = typed(literal)
    trials = dict(sorted(trials.items()))
    domain = ["doc:" + d for d in books] + ["trial:" + n for n in trials]
    if not domain:
        raise ValueError("Select at least one --doc or --assume.")
    conflicts = []
    report = dict(query=query, documents=books, assumptions=trials, max_checks=max_checks,
                  checked=0, truncated=False, full_status=None, conflicts=conflicts)

    # Monotonicity makes one-element deletions sufficient. Keep only the
    # preceding layer and the one being filled, even for a partial search.
    previous = {}
    for size in range(len(domain) + 1):
        current = {}
        for subset in combinations(domain, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            selected = []
            local = {}
            for member in subset:
                kind, key = member.split(":")
                if kind == "doc":
                    selected.append(key)
                else:
                    local.setdefault(trials[key], key)
            graph = build_graph(selected, local)
            report["checked"] += 1
            members = frozenset(subset)
            verdict = status(graph, query)
            current[members] = verdict
            if verdict != "both":
                continue
            without = {m: previous[members - {m}] for m in subset}
            if "both" in without.values():
                continue
            proofs = [_trace(graph, p) for p in (query, flip(query))]
            kind = "rule-mediated" if any("rule" in p for p in proofs) else "direct"
            conflicts.append(dict(members=list(subset), kind=kind, proofs=proofs, without=without))
        previous = current
    report["full_status"] = previous[frozenset(domain)]
    return report


def _show(tree, indent="  "):
    if "document" in tree:
        origin = f"{tree['document']} · {tree['locator']} ({tree['url']})"
    elif "assumption" in tree:
        origin = "hypothetical assumption " + tree["assumption"]
    else:
        origin = f"{tree['rule']} · {tree['reason']}"
    print(f"{indent}{tree['claim']} ← {origin}")
    for child in tree.get("premises", ()):
        _show(child, indent + "  ")


def _display(report):
    print("Query:", report["query"])
    print("Documents:", ", ".join(report["documents"]) or "none")
    for name, literal in report["assumptions"].items():
        print(f"Hypothetical assumption {name} = {literal}")
    print(f"Checked {report['checked']} subsets (limit {report['max_checks']}).")
    if report["truncated"]:
        print("INCOMPLETE. Additional minimal conflicts may exist.")
    else:
        print("COMPLETE. Full context:", report["full_status"].upper())
        if not report["conflicts"]:
            print("No conflict for this query in the selected domain.")
    for row in report["conflicts"]:
        print(f"BOTH ({row['kind']})", ", ".join(row["members"]))
        for tree in row["proofs"]:
            _show(tree)
        for member, verdict in row["without"].items():
            print(f"  Without {member}: {verdict.upper()}")


def _assumption(text):
    name, sep, literal = text.partition("=")
    if not sep or not literal:
        raise argparse.ArgumentTypeError("Expected NAME=FORMULA.")
    return name, literal


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.conflicts", description=__doc__,
                                     allow_abbrev=False)
    parser.add_argument("query", help="signed typed formula")
    parser.add_argument("--doc", action="append", default=[], help="document key (repeatable)")
    parser.add_argument("--assume", type=_assumption, action="append", default=[],
                        metavar="NAME=FORMULA", help="hypothetical grant (repeatable)")
    parser.add_argument("--max-checks", type=int, required=True,
                        help="positive subset limit, counting the empty set")
    parser.add_argument("--json", action="store_true", help="print structured proofs and verdicts")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.query, docs=args.doc, assumptions=args.assume,
                         max_checks=args.max_checks)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
