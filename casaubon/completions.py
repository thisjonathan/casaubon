"""Find minimal hypothetical local grants for a signed ground query."""
import argparse
from itertools import combinations
import json

from .corpus import DOCS, RULES
from .dialogue import clashes, close, flip, status, typed


DEFAULT_CHECKS = 4096


def _premises(target, known):
    """Follow every rule for each missing sign, sharing repeated subgoals."""
    needed = {target}
    pending = [target]
    while pending:
        goal = pending.pop()
        if goal in known:
            continue
        for rule in RULES.values():
            if rule.conclusion == goal:
                for p in rule.premises:
                    if p not in needed:
                        needed.add(p)
                        pending.append(p)
    return needed - {target} - known.keys()


def _summary(known, target):
    return {
        "status": status(known, target),
        "clashes": sorted(clashes(known)),
        "proof": {p: list(known[p].lines()) for p in (target, flip(target)) if p in known},
    }


def analyze(target, candidates, *, docs=(), local=(), max_checks=DEFAULT_CHECKS):
    """Return a JSON-ready report. The budget counts nonempty subset closures."""
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    docs = list(dict.fromkeys(docs))
    for code in docs:
        if code not in DOCS:
            raise ValueError(f"Unknown document {code!r}.")
    target = typed(target)
    initial = dict.fromkeys(sorted(set(map(typed, local))), "initial local grant")
    candidates = sorted(set(map(typed, candidates)))
    known = close(docs, initial)
    pool = sorted(_premises(target, known).intersection(candidates))
    baseline = _summary(known, target)
    solutions = []
    report = {
        "target": target, "documents": docs, "local": list(initial),
        "candidates": candidates, "eligible": pool, "baseline": baseline,
        "max_checks": max_checks, "checked": 0, "truncated": False,
        "solutions": solutions,
    }
    if target in known:
        solutions.append(dict(baseline, add=[], without={}))
        return report

    # All one-element deletions precede a trial, even at a budget cutoff.
    # Monotonicity makes these checks sufficient for inclusion-minimality.
    verdicts = {frozenset(): baseline["status"]}
    for size in range(1, len(pool) + 1):
        for additions in combinations(pool, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            trial = close(docs, initial | dict.fromkeys(additions, "hypothetical local grant"))
            report["checked"] += 1
            key = frozenset(additions)
            verdicts[key] = status(trial, target)
            if target in trial:
                without = {p: verdicts[key - {p}] for p in additions}
                if all(v in ("open", "opposed") for v in without.values()):
                    solutions.append(dict(_summary(trial, target),
                                          add=list(additions), without=without))
    return report


def _show(label, result):
    print(label, result["status"].upper())
    for lines in result["proof"].values():
        for line in lines:
            print("  " + line)
    if result["clashes"]:
        print("  Clashes:", ", ".join(result["clashes"]))


def _display(report):
    print("Target:", report["target"])
    print("Documents:", ", ".join(report["documents"]) or "none")
    print("Initial local grants:", ", ".join(report["local"]) or "none")
    print("Eligible candidates:", ", ".join(report["eligible"]) or "none")
    _show("Baseline", report["baseline"])
    for solution in report["solutions"]:
        if not solution["add"]:
            print("No additional grants needed.")
            continue
        print("Hypothetical additions:", ", ".join(solution["add"]))
        _show("Result", solution)
        for p, verdict in solution["without"].items():
            print(f"  Without {p}: {verdict.upper()}")
    print(f"Checked {report['checked']} nonempty subsets (limit {report['max_checks']}).")
    if report["truncated"]:
        print("TRUNCATED. Further solutions may exist.")
    elif not report["solutions"]:
        print("No solution with the supplied candidates.")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.completions", description=__doc__)
    parser.add_argument("target", help="signed typed formula")
    parser.add_argument("--doc", action="append", default=[], help="document key (repeatable)")
    parser.add_argument("--local", action="append", default=[], help="initial grant (repeatable)")
    parser.add_argument("--candidate", action="append", default=[],
                        help="possible additional grant (repeatable, target excluded)")
    parser.add_argument("--max-checks", type=int, default=DEFAULT_CHECKS,
                        help="limit nonempty subset checks (default %(default)s)")
    parser.add_argument("--json", action="store_true", help="print the full report as JSON")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.target, args.candidate, docs=args.doc, local=args.local,
                         max_checks=args.max_checks)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    main()
