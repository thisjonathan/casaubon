"""Explore alternative proofs of a signed formula and its opposite."""
import argparse
from collections import defaultdict
from graphlib import TopologicalSorter
import json
import sys

from .corpus import DOCS, RULES
from .dialogue import documents, flip, status, typed
from .terms import require_canonical


DEFAULT_LIMIT = 10


def build_graph(docs=(), local=None):
    """Map each reachable literal to all its last steps, premises first.

    Accept the document sequence and local origin mapping of Session.context.
    A rule points at signed literal keys, independently of how many ways
    each premise can be proved.
    """
    steps = defaultdict(list)
    for code in dict.fromkeys(docs):
        if code not in DOCS:
            raise ValueError(f"Unknown document {code!r}.")
        doc = DOCS[code]
        for claim, locator in doc.claims.items():
            steps[claim].append(dict(document=code, locator=locator, url=doc.url))
    for claim, origin in (local or {}).items():
        require_canonical(claim)
        if not isinstance(origin, str):
            raise ValueError("Local origins must be strings.")
        steps[claim].append(dict(local=origin))

    # Sort the entire dependency relation, even for directly granted heads.
    # TopologicalSorter rejects cycles before any trees are expanded.
    order = TopologicalSorter()
    for claim in steps:
        order.add(claim)
    for name, rule in RULES.items():
        order.add(rule.conclusion, *rule.premises)
        steps[rule.conclusion].append(dict(rule=name, reason=rule.reason,
                                           premises=list(rule.premises)))
    graph = {}
    for claim in order.static_order():
        enabled = [step for step in steps[claim]
                   if all(p in graph for p in step.get("premises", ()))]
        if enabled:
            graph[claim] = enabled
    return graph


def _trees(graph, claim):
    """Choose one last step, then lazily combine its premise proofs."""
    def combinations(premises):
        if not premises:
            yield []
            return
        # itertools.product would materialize the input proof streams.
        for first in _trees(graph, premises[0]):
            for rest in combinations(premises[1:]):
                yield [first, *rest]

    for choice, step in enumerate(graph.get(claim, ())):
        for children in combinations(step.get("premises", ())):
            yield dict(claim=claim, choice=choice, premises=children)


def explore(query, docs=(), local=None, *, limit=DEFAULT_LIMIT):
    """Return a JSON-ready graph and at most limit complete trees per sign."""
    if type(limit) is not int or limit < 1:
        raise ValueError("The expansion limit must be a positive integer.")
    query = typed(query)
    graph = build_graph(docs, local)
    roots = (query, flip(query))
    # Reverse dependency order visits each needed node before its premises.
    needed = set(roots)
    for claim in reversed(graph):
        if claim in needed:
            for step in graph[claim]:
                needed.update(step.get("premises", ()))
    relevant = {p: steps for p, steps in graph.items() if p in needed}
    signs = {}
    for claim in roots:
        trees = _trees(relevant, claim)
        proofs = [tree for _, tree in zip(range(limit), trees)]
        signs[claim] = dict(proofs=proofs, truncated=next(trees, None) is not None)
    return dict(query=query, status=status(graph, query), limit=limit,
                graph=relevant, signs=signs)


def _label(step):
    if "document" in step:
        return f"{step['document']} · {step['locator']}"
    if "local" in step:
        return f"local · {step['local']}"
    return f"{step['rule']} ← {', '.join(step['premises'])} · {step['reason']}"


def format_text(report):
    """Display the full relevant graph once and refer to its choices by number."""
    lines = [f"{report['status'].upper()}  {report['query']}"]
    for claim, steps in report["graph"].items():
        lines.append(claim)
        for i, step in enumerate(steps):
            lines.append(f"  [{i}] {_label(step)}")

    def trace(tree):
        label = f"{tree['claim']}[{tree['choice']}]"
        if tree["premises"]:
            label += " {" + ", ".join(map(trace, tree["premises"])) + "}"
        return label

    lines.append(f"Proofs (limit {report['limit']} per sign)")
    for claim, side in report["signs"].items():
        marker = " · TRUNCATED" if side["truncated"] else ""
        lines.append(f"{claim} · {len(side['proofs'])} shown{marker}")
        lines.extend("  " + trace(tree) for tree in side["proofs"])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docs", nargs="+", metavar="DOC", help="document keys, seven or none")
    parser.add_argument("query", help="signed formula")
    parser.add_argument("--local", action="append", default=[], metavar="CLAIM",
                        help="add a signed assumption (repeatable)")
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT,
                        help=f"positive expansion limit per sign (default {DEFAULT_LIMIT})")
    parser.add_argument("--json", action="store_true", help="show the graph and trees as JSON")
    args = parser.parse_args(argv)
    try:
        docs = documents(" ".join(args.docs))
        local = {typed(p): "command line" for p in args.local}
        report = explore(args.query, docs, local, limit=args.limit)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else format_text(report))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
