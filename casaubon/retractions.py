"""Find inclusion-minimal withdrawals of direct grants that change a signed verdict."""
import argparse
from itertools import combinations
import json
import sys

from .dialogue import close, flip, status, typed
from .provenance import build_graph
from .registry import DOCS
from .supports import _excerpt_index, _routes
from .terms import SortError


DEFAULT_CHECKS = 4096


def analyze(query, *, docs, max_checks=DEFAULT_CHECKS, excerpts=False, passages=False):
    """Return withdrawals with optional catalog references on direct grants.

    The budget counts nonempty subsets of eligible grants, or of whole
    (document, locator) passages when passages=True.
    """
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    if type(passages) is not bool:
        raise ValueError("passages must be a boolean.")
    try:
        query = typed(query)
    except SortError as error:
        if error.code != "syntax":
            raise
        raise SortError("Retractions require a signed typed formula such as "
                        "suffered(word,human) or suffered(word,divine). "
                        "Prefix the formula with ! for a denial.",
                        code=error.code, value=error.value) from None
    if isinstance(docs, str):
        raise ValueError("Pass an iterable of document keys, not a single string.")
    keys = set()
    for key in docs:
        if not isinstance(key, str) or key not in DOCS:
            raise ValueError(f"Unknown document {key!r}.")
        keys.add(key)
    documents = sorted(keys)
    graph = build_graph(documents)
    baseline = status(graph, query)
    # Withdrawal can only disable proofs. Include direct leaves even when
    # the same sign also follows by a rule or from another document.
    routes = _routes(graph, query) | _routes(graph, flip(query))
    grants = {(key, claim): f"{key} · {locator}" for key in documents
              for claim, locator in DOCS[key].claims.items()}
    # Select units by proof relevance, then include all their grants.
    units = {(d, p): (d, DOCS[d].claims[p]) if passages else (d, p) for d, p in grants}
    relevant = {unit for (_, claim), unit in units.items() if claim in routes}
    links = _excerpt_index(documents) if excerpts else None
    eligible = {}
    for key, claim in sorted(grants):
        unit = units[key, claim]
        if unit not in relevant:
            continue
        locator = DOCS[key].claims[claim]
        grant = dict(document=key, claim=claim, locator=locator, url=DOCS[key].url)
        if links is not None:
            grant["excerpts"] = links[key, claim]
        if passages:
            group = eligible.setdefault(unit, dict(document=key, locator=locator, grants=[]))
            group["grants"].append(grant)
        else:
            eligible[unit] = grant
    eligible = dict(sorted(eligible.items()))
    solutions = []
    report = dict(query=query, documents=documents, baseline=baseline,
                  eligible=list(eligible.values()), solutions=solutions,
                  max_checks=max_checks, checked=0, truncated=False)
    if passages:
        report["passages"] = True
    changed = set()
    for size in range(1, len(eligible) + 1):
        for subset in combinations(eligible, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            removed = frozenset(subset)
            # Collapse identical claims only after filtering their attributions.
            survivors = {pair[1]: origin for pair, origin in grants.items()
                         if units[pair] not in removed}
            verdict = status(close(local=survivors), query)
            report["checked"] += 1
            if verdict != baseline:
                # A lost sign stays lost. Every immediate subset came earlier.
                if all(removed - {unit} not in changed for unit in subset):
                    solutions.append(dict(remove=[eligible[unit] for unit in subset], status=verdict))
                changed.add(removed)
    return report


def _display(report):
    print("Query:", report["query"])
    print("Documents:", ", ".join(report["documents"]) or "none")
    print("Baseline:", report["baseline"].upper())
    passages = report.get("passages", False)
    print("Eligible passages:" if passages else "Eligible direct grants:")
    field = "locator" if passages else "claim"
    numbers = {}
    for i, row in enumerate(report["eligible"], 1):
        numbers[row["document"], row[field]] = str(i)
        if passages:
            print(f"  [{i}] {row['document']} · {row['locator']} ({row['grants'][0]['url']})")
        else:
            print(f"  [{i}] {row['claim']} ← {row['document']} · {row['locator']} ({row['url']})")
        for grant in row["grants"] if passages else [row]:
            if passages:
                print("     ", grant["claim"])
            if "excerpts" in grant:
                refs = ", ".join(f"{p['id']} ({p['language']})" for p in grant["excerpts"])
                print("      Excerpts:", refs or "no linked excerpt")
    for solution in report["solutions"]:
        ids = [numbers[g["document"], g[field]] for g in solution["remove"]]
        print(f"Hypothetically withdraw [{', '.join(ids)}] → {solution['status'].upper()}")
    print(f"Checked {report['checked']} nonempty subsets (limit {report['max_checks']}).")
    if report["truncated"]:
        print("TRUNCATED. Further minimal withdrawals may exist.")
    elif not report["solutions"]:
        print("No withdrawal changes this verdict.")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.retractions",
                                     description=__doc__, allow_abbrev=False)
    parser.add_argument("query", help="signed typed formula")
    parser.add_argument("--doc", action="append", required=True, help="document key (repeatable)")
    parser.add_argument("--max-checks", type=int, default=DEFAULT_CHECKS,
                        help="nonempty withdrawal limit (default %(default)s)")
    parser.add_argument("--passages", action="store_true",
                        help="withdraw all grants at each document and exact case locator together")
    parser.add_argument("--excerpts", action="store_true",
                        help="show catalog references for each eligible direct grant")
    parser.add_argument("--json", action="store_true", help="print the structured report")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.query, docs=args.doc, max_checks=args.max_checks,
                         excerpts=args.excerpts, passages=args.passages)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
