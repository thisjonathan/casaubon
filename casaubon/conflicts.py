"""Find inclusion-minimal pooled contexts proving both signs of a typed query."""
import argparse
from itertools import combinations
import json
import re
import sys

from .dialogue import clashes, close, flip, status, typed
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


def _inputs(docs, assumptions, max_checks):
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("Give a positive integer for --max-checks.")
    books = sorted(set(docs))
    for code in books:
        if code not in DOCS:
            raise ValueError(f"Unknown document {code!r}.")
    trials = {}
    for name, literal in assumptions:
        if not re.fullmatch("[A-Za-z][A-Za-z0-9]*", name) or name in trials:
            raise ValueError(f"Invalid or repeated assumption name {name!r}.")
        trials[name] = typed(literal)
    return books, dict(sorted(trials.items()))


def analyze(query, *, docs=(), assumptions=(), max_checks, explain_pooling=False):
    """One check per subset, including the empty set. Assumptions are (name, literal) pairs.

    With explain_pooling, each conflict lists signed roots in requires_pooling
    (query first) that no single member derives alone. A whole document or
    one named hypothetical grant counts as a member, regardless of speaker.
    This reuses singleton checks and covers only conflicts reached by max_checks.
    """
    query = typed(query)
    roots = (query, flip(query))
    books, trials = _inputs(docs, assumptions, max_checks)
    domain = ["doc:" + d for d in books] + ["trial:" + n for n in trials]
    if not domain:
        raise ValueError("Select at least one --doc or --assume.")
    conflicts = []
    report = dict(query=query, documents=books, assumptions=trials, max_checks=max_checks,
                  checked=0, truncated=False, full_status=None, conflicts=conflicts)

    # Monotonicity makes one-element deletions sufficient. Beyond two
    # adjacent layers, explanations need only the two root tests per member.
    singletons = {}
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
            if explain_pooling and size == 1:
                singletons[subset[0]] = {p for p in roots if p in graph}
            if verdict != "both":
                continue
            without = {m: previous[members - {m}] for m in subset}
            if "both" in without.values():
                continue
            proofs = [_trace(graph, p) for p in roots]
            kind = "rule-mediated" if any("rule" in p for p in proofs) else "direct"
            row = dict(members=list(subset), kind=kind, proofs=proofs, without=without)
            if explain_pooling:
                row["requires_pooling"] = [p for p in roots
                                           if not any(p in singletons[m] for m in subset)]
            conflicts.append(row)
        previous = current
    report["full_status"] = previous[frozenset(domain)]
    return report


def repairs(*, docs, protected=(), assumptions=(), max_checks, explain=False):
    """Count nonempty drops after two fixed closures. Explanations cost one
    extra closure per dropped key in each reported repair, outside max_checks.
    """
    if isinstance(docs, str) or isinstance(protected, str):
        raise ValueError("Pass document keys as collections, not single strings.")
    books, trials = _inputs(docs, assumptions, max_checks)
    fixed = sorted(set(protected))
    if not set(fixed).issubset(books):
        raise ValueError("Every --protect key must also be selected with --doc.")
    local = {literal: name for name, literal in trials.items()}
    baseline = sorted(clashes(close(books, local)))
    unavoidable = sorted(clashes(close(fixed, local)))
    rows = []
    report = dict(documents=books, protected=fixed, assumptions=trials,
                  baseline=baseline, unavoidable=unavoidable, repairs=rows,
                  checked=0, max_checks=max_checks, truncated=False)

    def record(drop, keep):
        row = dict(drop=list(drop), keep=keep)
        if explain:
            row["restored"] = {key: sorted(clashes(close(keep + [key], local)))
                               for key in drop}
        rows.append(row)

    if not baseline:
        record((), books)
        return report
    if unavoidable:
        return report

    eligible = sorted(set(books) - set(fixed))
    # All strict subsets precede a candidate. Every successful nonminimal
    # drop contains a minimal one already in rows, even at a cutoff.
    for size in range(1, len(eligible) + 1):
        for drop in combinations(eligible, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            report["checked"] += 1
            removed = set(drop)
            if any(removed.issuperset(row["drop"]) for row in rows):
                continue
            keep = [key for key in books if key not in removed]
            if not clashes(close(keep, local)):
                record(drop, keep)
    return report


def _display_repairs(report):
    print("Protected:", ", ".join(report["protected"]) or "none")
    print("Initial clashes:", ", ".join(report["baseline"]) or "none")
    print(f"Checked {report['checked']} nonempty drop sets (limit {report['max_checks']}).")
    if not report["baseline"]:
        print("Already consistent. Keep all documents.")
    elif report["unavoidable"]:
        print("Unavoidable clashes:", ", ".join(report["unavoidable"]))
    else:
        for row in report["repairs"]:
            print("Hypothetically drop", ", ".join(row["drop"]), "→ keep",
                  ", ".join(row["keep"]) or "none")
            for key, claims in row.get("restored", {}).items():
                print(f"  Restore {key} alone → BOTH: {', '.join(claims)}")
        if report["truncated"]:
            print("TRUNCATED. Further inclusion-minimal repairs may exist.")
        else:
            print("COMPLETE. All inclusion-minimal repairs shown.")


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
    if "query" in report:
        print("Query:", report["query"])
    print("Documents:", ", ".join(report["documents"]) or "none")
    for name, literal in report["assumptions"].items():
        print(f"Hypothetical assumption {name} = {literal}")
    if "repairs" in report:
        _display_repairs(report)
        return
    print(f"Checked {report['checked']} subsets (limit {report['max_checks']}).")
    if report["truncated"]:
        print("INCOMPLETE. Additional minimal conflicts may exist.")
    else:
        print("COMPLETE. Full context:", report["full_status"].upper())
        if not report["conflicts"]:
            print("No conflict for this query in the selected domain.")
    for row in report["conflicts"]:
        print(f"BOTH ({row['kind']})", ", ".join(row["members"]))
        if "requires_pooling" in row:
            print("  Requires pooling:", ", ".join(row["requires_pooling"]) or "none")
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
    parser = argparse.ArgumentParser(
        prog="python3 -m casaubon.conflicts", description=__doc__, allow_abbrev=False,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=r"""Example (only the positive title requires pooling):
  python3.12 -B -m casaubon.conflicts 'theotokos(mary)' \
    --assume 'Birth=born(word,mary,human)' --assume 'God=god(word)' \
    --assume 'Deny=!theotokos(mary)' --max-checks 8 --explain-pooling""")
    parser.add_argument("query", nargs="?", help="signed typed formula (omit for --repairs)")
    parser.add_argument("--repairs", action="store_true",
                        help="drop documents to clear all clashes, keeping assumptions fixed")
    parser.add_argument("--explain", action="store_true",
                        help="with --repairs, show clashes on restoring each drop individually")
    parser.add_argument("--explain-pooling", action="store_true",
                        help="show signs no single document or hypothetical grant in each "
                             "conflict derives alone, reusing checks within the subset limit")
    parser.add_argument("--protect", action="append", default=[], metavar="KEY",
                        help="keep a selected document in every repair (repeatable)")
    parser.add_argument("--doc", action="append", default=[], help="document key (repeatable)")
    parser.add_argument("--assume", type=_assumption, action="append", default=[],
                        metavar="NAME=FORMULA", help="hypothetical grant (repeatable)")
    parser.add_argument("--max-checks", type=int, required=True,
                        help="positive subset limit, counting the empty set except in repair mode")
    parser.add_argument("--json", action="store_true", help="print structured proofs and verdicts")
    args = parser.parse_args(argv)
    try:
        if args.repairs:
            if args.explain_pooling:
                parser.error("--explain-pooling requires a query without --repairs.")
            if args.query is not None:
                parser.error("--repairs checks all clashes. Omit the query.")
            report = repairs(docs=args.doc, protected=args.protect, assumptions=args.assume,
                             max_checks=args.max_checks, explain=args.explain)
        else:
            if args.explain:
                parser.error("--explain requires --repairs.")
            if args.query is None or args.protect:
                parser.error("Give a query or use --repairs. --protect requires --repairs.")
            report = analyze(args.query, docs=args.doc, assumptions=args.assume,
                             max_checks=args.max_checks, explain_pooling=args.explain_pooling)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
