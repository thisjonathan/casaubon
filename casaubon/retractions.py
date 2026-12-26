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


def analyze(query, *, docs, max_checks=DEFAULT_CHECKS, excerpts=False):
    """Return withdrawals with optional catalog references on direct grants.

    The budget counts nonempty withdrawal trials.
    """
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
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
    links = _excerpt_index(documents) if excerpts else None
    eligible = {}
    for key, claim in sorted(grants):
        if claim in routes:
            eligible[key, claim] = dict(document=key, claim=claim,
                                        locator=DOCS[key].claims[claim], url=DOCS[key].url)
            if links is not None:
                eligible[key, claim]["excerpts"] = links[key, claim]
    solutions = []
    report = dict(query=query, documents=documents, baseline=baseline,
                  eligible=list(eligible.values()), solutions=solutions,
                  max_checks=max_checks, checked=0, truncated=False)
    changed = set()
    for size in range(1, len(eligible) + 1):
        for subset in combinations(eligible, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            removed = frozenset(subset)
            # Collapse identical claims only after filtering their attributions.
            survivors = {pair[1]: origin for pair, origin in grants.items() if pair not in removed}
            verdict = status(close(local=survivors), query)
            report["checked"] += 1
            if verdict != baseline:
                # A lost sign stays lost. Every immediate subset came earlier.
                if all(removed - {pair} not in changed for pair in subset):
                    solutions.append(dict(remove=[eligible[pair] for pair in subset], status=verdict))
                changed.add(removed)
    return report


def _display(report):
    print("Query:", report["query"])
    print("Documents:", ", ".join(report["documents"]) or "none")
    print("Baseline:", report["baseline"].upper())
    print("Eligible direct grants:")
    numbers = {}
    for i, grant in enumerate(report["eligible"], 1):
        numbers[grant["document"], grant["claim"]] = str(i)
        print(f"  [{i}] {grant['claim']} ← {grant['document']} · {grant['locator']} ({grant['url']})")
        if "excerpts" in grant:
            refs = ", ".join(f"{p['id']} ({p['language']})" for p in grant["excerpts"])
            print("      Excerpts:", refs or "no linked excerpt")
    for solution in report["solutions"]:
        ids = [numbers[g["document"], g["claim"]] for g in solution["remove"]]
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
    parser.add_argument("--excerpts", action="store_true",
                        help="show catalog references for each eligible direct grant")
    parser.add_argument("--json", action="store_true", help="print the structured report")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.query, docs=args.doc, max_checks=args.max_checks,
                         excerpts=args.excerpts)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
