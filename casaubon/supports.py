"""Find inclusion-minimal document sets for each sign of a typed query."""
import argparse
from itertools import combinations
import json
import sys

from . import catalog, coverage
from .corpus import DOCS, RULES
from .dialogue import flip, status, typed
from .provenance import build_graph
from .rulecheck import dependencies
from .sensitivity import _required_rules, _selection


def _excerpt_index(pool):
    inventory = coverage.audit({key: DOCS[key] for key in pool}, catalog.load())
    return {(doc["key"], row["grant"]): row["excerpts"]
            for doc in inventory["documents"] for row in doc["grants"]}


def _routes(graph, root, links=None):
    """Keep every enabled alternative below this sign, sharing premise nodes."""
    needed = {root}
    for claim in reversed(graph):
        if claim in needed:
            for step in graph[claim]:
                needed.update(step.get("premises", ()))
    routes = {claim: graph[claim] for claim in graph if claim in needed}
    if links is not None:
        for claim, steps in routes.items():
            routes[claim] = [
                dict(step, excerpts=links[step["document"], claim]) if "document" in step else step
                for step in steps
            ]
    return routes


def _covers_heads(suppliers):
    """Each rule needs one premise whose every supplier also proves its head."""
    for rule in RULES.values():
        heads = suppliers.get(rule.conclusion, set())
        if not any(suppliers.get(p, set()) <= heads for p in rule.premises):
            return False
    return True


def analyze(query, *, docs, max_checks, excerpts=False, relevant_only=False,
            supplier_inclusion=False, survive_rules=()):
    """Return JSON-ready supports, optionally linking direct grants to catalog excerpts.

    All switches require booleans. With relevant_only, search
    documents granting either sign or any of their recursive premises.
    With supplier_inclusion, try to certify completeness before checking pairs.
    The extra certified field records whether this allowed early completion.
    Nonempty survive_rules disables that shortcut and requires each sign
    to survive every named rule's individual omission. Graphs retain all
    baseline proofs. The full verdict uses only the surviving signs.
    Each subset, including the empty one, costs one check.
    """
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("Give a positive integer for --max-checks.")
    if type(relevant_only) is not bool:
        raise ValueError("relevant_only must be a boolean.")
    if type(excerpts) is not bool:
        raise ValueError("excerpts must be a boolean.")
    if type(supplier_inclusion) is not bool:
        raise ValueError("supplier_inclusion must be a boolean.")
    withdrawals = _selection(survive_rules, RULES, "rule")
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
    if withdrawals:
        report["survive_rules"] = withdrawals
    if relevant_only:
        # Include all alternatives, even when another premise is unavailable.
        needed = {claim for sign in supports for layer in dependencies(RULES, sign).layers
                  for claim in layer}
        searched, excluded = [], []
        for key in pool:
            if needed.isdisjoint(DOCS[key].claims):
                excluded.append(key)
            else:
                searched.append(key)
        report.update(searched_documents=searched, excluded_documents=excluded)
        pool = searched
    links = _excerpt_index(pool) if excerpts else None
    suppliers = None
    if supplier_inclusion:
        report["certified"] = False
        # Index only if we can visit every singleton and have pairs to skip.
        # Different singletons can witness different withdrawals.
        if not withdrawals and 2 <= len(pool) < max_checks:
            suppliers = {}
    for size in range(len(pool) + 1):
        # Test before charging for the first pair, even at the exact limit.
        if size == 2 and suppliers is not None:
            if _covers_heads(suppliers):
                report["certified"] = True
                report["full_status"] = status(suppliers, query)
                return report
            suppliers = None
        for subset in combinations(pool, size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            graph = build_graph(subset)
            report["checked"] += 1
            if size == 0 and graph:
                suppliers = None
            if size == 1 and suppliers is not None:
                for claim in graph:
                    suppliers.setdefault(claim, set()).add(subset[0])
            members = frozenset(subset)
            required = None
            for sign, rows in supports.items():
                # Every proper subset has already been visited. Any successful
                # one contains a minimum recorded for this same sign.
                if sign not in graph or any(s <= members for s in minima[sign]):
                    continue
                if withdrawals:
                    if required is None:
                        required = _required_rules(graph)
                    if not required[sign].isdisjoint(withdrawals):
                        continue
                minima[sign].append(members)
                rows.append(dict(documents=list(subset), graph=_routes(graph, sign, links)))
    # Each individual trial is monotone in the documents, hence so is
    # their conjunction. A surviving minimum suffices for the full pool.
    report["full_status"] = status({sign for sign, rows in supports.items() if rows}, query)
    return report


def _display(report):
    print("Query:", report["query"])
    print("Pool:", ", ".join(report["documents"]) or "(empty)")
    if "searched_documents" in report:
        print("Searched:", ", ".join(report["searched_documents"]) or "(empty)")
        print("Excluded:", ", ".join(report["excluded_documents"]) or "(none)")
    print(f"Checked {report['checked']} subsets (limit {report['max_checks']}).")
    if report.get("certified"):
        print("Completeness certified by supplier inclusion.")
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
                    if "excerpts" in step:
                        refs = ", ".join(f"{p['id']} ({p['language']})" for p in step["excerpts"])
                        print("      Excerpts:", refs or "no linked excerpt")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.supports",
                                     description=__doc__, allow_abbrev=False)
    parser.add_argument("query", help="signed typed formula")
    parser.add_argument("--doc", action="append", required=True, help="document key (repeatable)")
    parser.add_argument("--max-checks", type=int, required=True,
                        help="positive subset limit, counting the empty set")
    parser.add_argument("--excerpts", action="store_true",
                        help="show catalog references for each direct document grant")
    parser.add_argument("--relevant-only", action="store_true",
                        help="search only documents granting either sign or a recursive premise")
    parser.add_argument("--supplier-inclusion", action="store_true",
                        help="try to certify completeness from the empty set and singletons")
    parser.add_argument("--json", action="store_true", help="print structured proof graphs")
    args = parser.parse_args(argv)
    try:
        report = analyze(args.query, docs=args.doc, max_checks=args.max_checks,
                         excerpts=args.excerpts, relevant_only=args.relevant_only,
                         supplier_inclusion=args.supplier_inclusion)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
