"""Find minimal hypothetical local grants for a signed ground query."""
import argparse
from collections.abc import Mapping
from functools import partial
from io import StringIO
from itertools import combinations
import json
import sys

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


def _prices(candidates, costs):
    if not isinstance(costs, Mapping):
        raise ValueError("costs must map candidate formulas to nonnegative integers.")
    prices = {}
    for raw, price in costs.items():
        p = typed(raw)
        if p in prices:
            raise ValueError(f"Duplicate cost for {p}.")
        if type(price) is not int or price < 0:
            raise ValueError(f"Cost for {p} must be a nonnegative integer.")
        prices[p] = price
    extra = prices.keys() - set(candidates)
    if extra:
        raise ValueError(f"Cost supplied for non-candidate {min(extra)}.")
    return {p: prices.get(p, 1) for p in candidates}


def _blocks(goal, pool, docs, initial, known, explain_leaves):
    """Trace only premises still missing after granting every eligible candidate."""
    trial = known
    if pool:
        trial = close(docs, initial | dict.fromkeys(pool, "hypothetical local grant"))
    rules = []
    leaves = set()
    if goal not in trial:
        missing = {goal} | _premises(goal, trial)
        leaves = missing.copy()
        for key, rule in RULES.items():
            if rule.conclusion in missing:
                leaves.discard(rule.conclusion)
                rules.append({"rule": key, "conclusion": rule.conclusion,
                              "missing": [p for p in rule.premises if p not in trial]})
    detail = {"eligible": pool, "reachable": goal in trial,
              "leaves": sorted(leaves), "rules": rules}
    if explain_leaves:
        evidence = {}
        for leaf in detail["leaves"]:
            opposite = trial.get(flip(leaf))
            evidence[leaf] = {
                "status": status(trial, leaf),
                "opposite_proof": list(opposite.lines()) if opposite else [],
            }
        detail["leaf_evidence"] = evidence
    return detail


def analyze(target, candidates, *, docs=(), local=(), max_checks=DEFAULT_CHECKS, costs=None,
            explain_blocks=False, explain_leaves=False):
    """Search minimal completions, optionally checking full-pool reachability per sign."""
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    docs = list(dict.fromkeys(docs))
    for code in docs:
        if code not in DOCS:
            raise ValueError(f"Unknown document {code!r}.")
    target = typed(target)
    initial = dict.fromkeys(sorted(set(map(typed, local))), "initial local grant")
    candidates = sorted(set(map(typed, candidates)))
    if costs is not None:
        costs = _prices(candidates, costs)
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
    else:
        _search(report, initial)
    if explain_blocks or explain_leaves:
        opposite = flip(target)
        other_pool = sorted(_premises(opposite, known).intersection(candidates))
        report["blocks"] = {
            target: _blocks(target, pool, docs, initial, known, explain_leaves),
            opposite: _blocks(opposite, other_pool, docs, initial, known, explain_leaves),
        }
    if costs is not None:
        report["costs"] = costs
        for solution in solutions:
            solution["cost"] = sum(costs[p] for p in solution["add"])
        # Stable ties retain the search order (size, then lexical order).
        solutions.sort(key=lambda s: s["cost"])
        report["best_cost"] = solutions[0]["cost"] if solutions else None
        report["optimality_proven"] = bool(solutions) and not report["truncated"]
    return report


def _search(report, initial):
    target, pool = report["target"], report["eligible"]

    # All one-element deletions precede a trial, even at a budget cutoff.
    # Monotonicity makes these checks sufficient for inclusion-minimality.
    verdicts = {frozenset(): report["baseline"]["status"]}
    for size in range(1, len(pool) + 1):
        for additions in combinations(pool, size):
            if report["checked"] == report["max_checks"]:
                report["truncated"] = True
                return
            grants = initial | dict.fromkeys(additions, "hypothetical local grant")
            trial = close(report["documents"], grants)
            report["checked"] += 1
            key = frozenset(additions)
            verdicts[key] = status(trial, target)
            if target in trial:
                without = {p: verdicts[key - {p}] for p in additions}
                if all(v in ("open", "opposed") for v in without.values()):
                    report["solutions"].append(dict(_summary(trial, target),
                                                    add=list(additions), without=without))


def _needs_ascii(text):
    encoding = getattr(sys.stdout, "encoding", None)
    if not encoding or encoding == "utf-8":
        return False
    try:
        text.encode(encoding)
    except UnicodeEncodeError:
        return True
    return False


def _proof_text(line):
    if _needs_ascii(line):
        line = line.replace("←", "<-").replace("·", "*")
        return line.encode("ascii", "backslashreplace").decode("ascii")
    return line


def _show(emit, label, result):
    emit(label, result["status"].upper())
    for lines in result["proof"].values():
        for line in lines:
            emit("  " + _proof_text(line))
    if result["clashes"]:
        emit("  Clashes:", ", ".join(result["clashes"]))


def _display(report, emit):
    emit("Target:", report["target"])
    emit("Documents:", ", ".join(report["documents"]) or "none")
    emit("Initial local grants:", ", ".join(report["local"]) or "none")
    emit("Eligible candidates:", ", ".join(report["eligible"]) or "none")
    _show(emit, "Baseline", report["baseline"])
    if "costs" in report:
        if report["optimality_proven"]:
            emit("Minimum cost:", report["best_cost"])
        elif report["truncated"]:
            emit("Optimality unproven.")
            if report["best_cost"] is not None:
                emit("Best cost so far:", report["best_cost"])
    for solution in report["solutions"]:
        if "cost" in solution:
            emit("Cost:", solution["cost"])
        if not solution["add"]:
            emit("No additional grants needed.")
            continue
        emit("Hypothetical additions:", ", ".join(solution["add"]))
        _show(emit, "Result", solution)
        for p, verdict in solution["without"].items():
            emit(f"  Without {p}: {verdict.upper()}")
    emit(f"Checked {report['checked']} nonempty subsets (limit {report['max_checks']}).")
    if report["truncated"]:
        if "blocks" in report and not report["blocks"][report["target"]]["reachable"]:
            emit("TRUNCATED. The full pool cannot reach the target.")
        else:
            emit("TRUNCATED. Further solutions may exist.")
    elif not report["solutions"]:
        emit("No solution with the supplied candidates.")
    # Direct document grants take precedence over duplicate locals in close().
    local_proofs = set(report["local"])
    for code in report["documents"]:
        local_proofs.difference_update(DOCS[code].claims)
    for sign, detail in report.get("blocks", {}).items():
        emit(f"Hypothetical pool for {sign}:", ", ".join(detail["eligible"]) or "none")
        if detail["reachable"]:
            emit("  Reachable.")
            continue
        emit("  Unreachable leaves:", ", ".join(detail["leaves"]))
        for leaf, evidence in detail.get("leaf_evidence", {}).items():
            emit(f"    {leaf}: {evidence['status'].upper()}")
            for line in evidence["opposite_proof"]:
                emit("      " + (line if flip(leaf) in local_proofs else _proof_text(line)))
        for rule in detail["rules"]:
            emit(f"  {rule['conclusion']} via {rule['rule']} needs {', '.join(rule['missing'])}")


def _parse_costs(items):
    costs = {}
    for item in items:
        formula, _, value = item.partition("=")
        if not value.isdecimal():
            raise ValueError("Expected --cost FORMULA=NONNEGATIVE_INTEGER.")
        if formula in costs:
            raise ValueError(f"Duplicate cost for {formula}.")
        costs[formula] = int(value)
    return costs


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.completions", description=__doc__)
    parser.add_argument("target", help="signed typed formula")
    parser.add_argument("--doc", action="append", default=[], help="document key (repeatable)")
    parser.add_argument("--local", action="append", default=[], help="initial grant (repeatable)")
    parser.add_argument("--candidate", "--c", action="append", default=[],
                        help="possible additional grant (repeatable, target excluded)")
    parser.add_argument("--cost", action="append", metavar="FORMULA=N",
                        help="rank by nonnegative candidate costs (repeatable, others cost 1)")
    parser.add_argument("--max-checks", type=int, default=DEFAULT_CHECKS,
                        help="limit nonempty subset checks (default %(default)s)")
    parser.add_argument("--explain-blocks", action="store_true",
                        help="show unreachable leaves and blocked rules for each sign "
                             "(up to two extra closures outside the subset limit)")
    # These abbreviations selected blocks before --explain-leaves shared their prefix.
    parser.add_argument("--e", "--ex", "--exp", "--expl", "--expla", "--explai",
                        "--explain", "--explain-", dest="explain_blocks",
                        action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--explain-leaves", action="store_true",
                        help="include --explain-blocks and show OPEN or OPPOSED with "
                             "any opposite proof for each missing leaf")
    parser.add_argument("--json", action="store_true", help="print the full report as JSON")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.target, args.candidate, docs=args.doc, local=args.local,
                         max_checks=args.max_checks, costs=_parse_costs(args.cost) if args.cost else None,
                         explain_blocks=args.explain_blocks, explain_leaves=args.explain_leaves)
    except ValueError as error:
        parser.error(str(error))
    if args.cost and report["solutions"]:
        # Preflight the largest total before either format writes to stdout.
        # Each price parsed successfully, but adding them can gain a digit.
        try:
            str(report["solutions"][-1]["cost"])
        except ValueError:
            parser.error("A total cost exceeds Python's decimal digit limit.")
    if args.json:
        output = json.dumps(report, ensure_ascii=False, indent=2)
        if _needs_ascii(output):
            output = json.dumps(report, ensure_ascii=True, indent=2)
        print(output)
    else:
        buffer = StringIO()
        _display(report, partial(print, file=buffer))
        output = buffer.getvalue()
        if _needs_ascii(output):
            parser.error(f"stdout encoding {sys.stdout.encoding} cannot represent the report. "
                         "Use UTF-8 or --json.")
        sys.stdout.write(output)


if __name__ == "__main__":
    main()
