"""Find inclusion-minimal document sets for each sign of a typed query."""
import argparse
from itertools import combinations
import json
import sys

from .dialogue import flip, status, typed
from .provenance import build_graph
from .registry import DOCS


def _routes(graph, root):
    """Keep every enabled alternative below this sign, sharing premise nodes."""
    needed = {root}
    for claim in reversed(graph):
        if claim in needed:
            for step in graph[claim]:
                needed.update(step.get("premises", ()))
    return {claim: graph[claim] for claim in graph if claim in needed}


def analyze(query, *, docs, max_checks):
    """Return JSON-ready supports. Each subset, including the empty one, costs one check."""
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("Give a positive integer for --max-checks.")
    query = typed(query)
    if isinstance(docs, str):
        raise ValueError("Pass an iterable of document keys, not a single string.")
    keys = set()
    for key in docs:
        if not isinstance(key, str) or key not in DOCS:
            raise ValueError(f"Unknown document {key!r}.")
        keys.add(key)
    pool = sorted(keys)
    supports = {query: [], flip(query): []}
    minima = {sign: [] for sign in supports}
    report = dict(query=query, documents=pool, max_checks=max_checks, checked=0,
                  truncated=False, full_status=None, supports=supports)
    for size in range(len(pool) + 1):
        for subset in combinations(pool, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            graph = build_graph(subset)
            report["checked"] += 1
            members = frozenset(subset)
            for sign, rows in supports.items():
                # Every proper subset has already been visited. Any successful
                # one contains a minimum recorded for this same sign.
                if sign in graph and not any(s <= members for s in minima[sign]):
                    minima[sign].append(members)
                    rows.append(dict(documents=list(subset), graph=_routes(graph, sign)))
    report["full_status"] = status(graph, query)
    return report


def _display(report):
    print("Query:", report["query"])
    print("Pool:", ", ".join(report["documents"]) or "(empty)")
    print(f"Checked {report['checked']} subsets (limit {report['max_checks']}).")
    if report["truncated"]:
        print("TRUNCATED. Further supports may exist. Full pool verdict unknown.")
    else:
        print("Full pool:", report["full_status"].upper())
    for sign, rows in report["supports"].items():
        print(f"{sign} · {len(rows)} minimal sets found")
        for row in rows:
            print("  Documents:", ", ".join(row["documents"]) or "(empty)")
            for claim, steps in row["graph"].items():
                for step in steps:
                    if "document" in step:
                        origin = f"{step['document']} · {step['locator']} ({step['url']})"
                    else:
                        origin = f"{step['rule']}({', '.join(step['premises'])}) · {step['reason']}"
                    print(f"    {claim} ← {origin}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.supports",
                                     description=__doc__, allow_abbrev=False)
    parser.add_argument("query", help="signed typed formula")
    parser.add_argument("--doc", action="append", required=True, help="document key (repeatable)")
    parser.add_argument("--max-checks", type=int, required=True,
                        help="positive subset limit, counting the empty set")
    parser.add_argument("--json", action="store_true", help="print structured proof graphs")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.query, docs=args.doc, max_checks=args.max_checks)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
