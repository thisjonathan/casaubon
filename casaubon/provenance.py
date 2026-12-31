"""Explore alternative proofs of a signed formula and its opposite."""
import argparse
from collections import defaultdict, namedtuple
from collections.abc import Mapping
from graphlib import TopologicalSorter
from itertools import product
import json
import sys

from .corpus import DOCS, RULES
from .dialogue import documents, flip, status, typed
from .terms import require_canonical
from .theory import minimal


DEFAULT_LIMIT = 10
_Branch = namedtuple("_Branch", "claim choice children")


def passage_routes(routes, budget):
    """Project minimal grant routes, charging only additional locator choices.

    Labels stay in the route. Two distinct grants may choose the same
    passage, so minimize only after making all independent choices.
    """
    expanded = []
    for route in routes:
        choices = []
        count = 1
        for item in route:
            if isinstance(item, str):
                options = [item]
            else:
                key, sign = item
                options = [(key, loc) for p, loc in DOCS[key].grant_locations() if p == sign]
            count *= len(options)
            choices.append(options)
        if count - 1 > budget:
            return None, budget
        budget -= count - 1
        expanded.extend(product(*choices))
    return minimal(expanded), budget


def voice_trace(reading, claim, *, speaker=None):
    """Collect located speech acts for one proposition in an editorial reading.

    Each row is (speaker, act, proposition, locator). Only 'affirm' and
    'deny' record commitments. A speaker may 'quote' a premise or 'press'
    a consequence without adopting it. Keep all occurrences in input order
    within each act, including the voice when no speaker filter is given.
    Propositions and locators are local to the reading. No rules are run.
    """
    evidence = {act: [] for act in ("affirm", "deny", "quote", "press")}
    for voice, act, proposition, locator in reading:
        if act not in evidence:
            raise ValueError(f"Unknown speech act {act!r}.")
        if proposition == claim and (speaker is None or speaker == voice):
            evidence[act].append((voice, locator))
    return evidence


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
        for claim, locator in doc.grant_locations():
            steps[claim].append(dict(document=code, locator=locator, url=doc.url))
    if local is None:
        local = {}
    elif not isinstance(local, Mapping):
        raise ValueError("Expected a mapping from local claims to origin strings.")
    for claim, origin in local.items():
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


def verify_tree(tree, sign, graph, docs=(), local=None):
    """Check one explore() tree against an independently supplied signed root.

    Pass the canonical sign, trusted document sequence in its original order
    and trusted local origins. Return None on success or raise ValueError.
    Rebuild enabled steps from DOCS and RULES without expanding other trees.
    Only selected choices are checked, even for a truncated report. Report
    completeness, status and historical readings remain unchecked.

    >>> from casaubon.provenance import explore, verify_tree
    >>> sign, docs = "!priorabsence(word)", ("325", "Arius")
    >>> report = explore(sign, docs, limit=1)
    >>> tree = report["signs"][sign]["proofs"][0]
    >>> verify_tree(tree, sign, report["graph"], docs)
    """
    require_canonical(sign)
    if not isinstance(graph, dict):
        raise ValueError("Expected a proof graph.")
    trusted = build_graph(docs, local)

    def check(node, claim):
        if (not isinstance(node, dict) or node.keys() != {"claim", "choice", "premises"}
                or node["claim"] != claim):
            raise ValueError(f"Expected a proof node for {claim}.")
        choice = node["choice"]
        steps = trusted.get(claim, ())
        shown = graph.get(claim)
        if (type(choice) is not int or not 0 <= choice < len(steps)
                or not isinstance(shown, list) or choice >= len(shown)):
            raise ValueError(f"Invalid proof choice for {claim}.")
        step = steps[choice]
        if shown[choice] != step:
            raise ValueError(f"Incorrect witness for {claim} at choice {choice}.")
        premises = step.get("premises", ())
        children = node["premises"]
        if not isinstance(children, list) or len(children) != len(premises):
            raise ValueError(f"Wrong premise count for {claim}.")
        for child, expected in zip(children, premises, strict=True):
            check(child, expected)

    check(tree, sign)


def _counts(graph, roots, cap=None, *, excluded=None):
    counts = {}
    for claim, steps in graph.items():
        total = 0
        for step in steps:
            if excluded is not None and excluded(claim, step):
                continue
            ways = 1
            for premise in step.get("premises", ()):
                ways *= counts[premise]
                # Only an unfiltered graph guarantees positive later factors.
                if cap is not None and excluded is None and ways > cap:
                    break
            total += ways
            if cap is not None and total > cap:
                total = cap + 1
                break
        counts[claim] = total
    return {sign: counts.get(sign, 0) for sign in roots}


def capped_proof_counts(query, docs=(), local=None, *, cap):
    """Count trees without expanding any, reporting overflow per sign.

    Inputs match explore(). A positive integer cap bounds each returned
    count. Only a strict excess sets truncated, so an exact fit is visible.
    """
    if type(cap) is not int or cap < 1:
        raise ValueError("The proof count cap must be a positive integer.")
    query = typed(query)
    totals = _counts(build_graph(docs, local), (query, flip(query)), cap)
    return {sign: dict(count=min(n, cap), truncated=n > cap)
            for sign, n in totals.items()}


def proof_counts(report):
    """Count all complete trees per signed root, including omitted trees.

    Requires the finite acyclic graph from explore() in premises-first order.
    Each grant contributes one tree. Alternative last steps add, and ordered
    premise positions choose independently even when they share a subproof.
    No trees are expanded. The display limit does not bound integer sizes.

    >>> from casaubon.provenance import explore, proof_counts
    >>> report = explore("count(naturalwills,two)", ("681", "2014"), limit=1)
    >>> proof_counts(report)
    {'count(naturalwills,two)': 2, '!count(naturalwills,two)': 0}
    """
    return _counts(report["graph"], report["signs"])


def _rule_labels(rules):
    if isinstance(rules, str):
        raise ValueError("Supply a collection of rule labels.")
    labels = set(rules)
    if not all(isinstance(label, str) for label in labels):
        raise ValueError("Expected rule labels as strings.")
    return labels


def surviving_proof_counts(report, *, grants=(), rules=()):
    """Count both signs after hypothetical withdrawals from an explore report.

    Supply iterables of (document, signed claim) pairs and rule labels to
    exclude. Unmatched selectors have no effect. Local grants always remain.
    As for proof_counts, the graph must be complete and premises first.
    """
    withdrawn = set()
    for pair in grants:
        if (not isinstance(pair, tuple) or len(pair) != 2
                or not all(isinstance(key, str) for key in pair)):
            raise ValueError("Expected (document, signed claim) tuples.")
        withdrawn.add(pair)
    labels = _rule_labels(rules)

    def excluded(claim, step):
        if "document" in step:
            return (step["document"], claim) in withdrawn
        return "rule" in step and step["rule"] in labels

    return _counts(report["graph"], report["signs"], excluded=excluded)


def minimal_requirements(report, *, rules=(), unit="passage", max_checks=4096):
    """Find minimal (evidence, permissions) pairs for both signs of explore().

    Vary each (document, locator) for unit="passage" or each (document,
    signed claim) for unit="grant", alongside the selected rule labels.
    Local grants and unselected rules stay fixed. Count one seed per step and
    one union per pair in each premise product. Stop before an unaffordable
    product and return families=None if the complete graph exceeds the budget.
    """
    if unit not in ("passage", "grant"):
        raise ValueError("Expected unit='passage' or unit='grant'.")
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    optional = _rule_labels(rules)
    checked = 0
    supports = {}
    for claim, steps in report["graph"].items():
        alternatives = set()
        for step in steps:
            if checked == max_checks:
                return dict(truncated=True, checked=checked, families=None)
            checked += 1
            # Evidence tuples and label strings occupy disjoint coordinates.
            seed = frozenset()
            if "document" in step:
                key = claim if unit == "grant" else step["locator"]
                seed = frozenset({(step["document"], key)})
            elif step.get("rule") in optional:
                seed = frozenset({step["rule"]})
            routes = (seed,)
            for premise in step.get("premises", ()):
                choices = supports[premise]
                cost = len(routes) * len(choices)
                if checked + cost > max_checks:
                    return dict(truncated=True, checked=checked, families=None)
                checked += cost
                routes = minimal(a | b for a in routes for b in choices)
            alternatives.update(routes)
        supports[claim] = minimal(alternatives)

    def separate(route):
        return (tuple(sorted(x for x in route if isinstance(x, tuple))),
                tuple(sorted(x for x in route if isinstance(x, str))))

    def family(sign):
        pairs = map(separate, supports.get(sign, ()))
        return tuple(sorted(pairs, key=lambda pair: (len(pair[0]) + len(pair[1]), pair)))

    return dict(truncated=False, checked=checked,
                families={sign: family(sign) for sign in report["signs"]})


def compare_proofs(report, sign, left, right):
    """Compare two distinct zero-based tree indices for one sign of explore()."""
    if not isinstance(sign, str) or sign not in report["signs"]:
        raise ValueError("Select the query or its signed opposite.")
    side = report["signs"][sign]
    proofs = side["proofs"]
    if any(type(i) is not int or i < 0 for i in (left, right)) or left == right:
        raise ValueError("Select two distinct nonnegative integer proof indices.")
    if max(left, right) >= len(proofs):
        hint = " TRUNCATED. Increase --limit to see more." if side["truncated"] else ""
        raise ValueError(f"Proof index outside the {len(proofs)} shown for {sign}.{hint}")

    # Index complete subtrees independent of where a rule uses them. Keep
    # every occurrence, even when a premise appears under different parents.
    def index(node, seen):
        children = tuple(index(child, seen) for child in node["premises"])
        branch = _Branch(node["claim"], node["choice"], children)
        seen.add(branch)
        return branch

    left_seen, right_seen = set(), set()
    a = index(proofs[left], left_seen)
    b = index(proofs[right], right_seen)
    shared = left_seen & right_seen
    rows = []

    def walk(path, x, y):
        if x is None or y is None:
            key = x or y
            relation = "left only" if x else "right only"
            if key in shared:
                relation = "shared elsewhere"
        elif x == y:
            relation = "common"
        elif x.choice == y.choice:
            relation = "same rule"
        else:
            relation = "first difference"
        rows.append(dict(path=list(path), claim=(x or y).claim, relation=relation,
                         left=x and x.choice, right=y and y.choice))
        # Only the same rule establishes correspondence between child slots.
        if x and y and x.choice == y.choice:
            for i, (u, v) in enumerate(zip(x.children, y.children, strict=True)):
                walk(path + (i,), u, v)
        else:
            for i, u in enumerate(x.children if x else ()):
                walk(path + (i,), u, None)
            for i, v in enumerate(y.children if y else ()):
                walk(path + (i,), None, v)

    walk((), a, b)
    return dict(sign=sign, left=left, right=right, truncated=side["truncated"], rows=rows)


# Escape the line boundaries recognized by str.splitlines() before sizing cells.
_LINE_BREAKS = str.maketrans({
    "\n": r"\n", "\r": r"\r", "\v": r"\x0b", "\f": r"\x0c",
    "\x1c": r"\x1c", "\x1d": r"\x1d", "\x1e": r"\x1e",
    "\x85": r"\x85", "\u2028": r"\u2028", "\u2029": r"\u2029",
})


def _label(step):
    if "document" in step:
        return f"{step['document']} · {step['locator']}"
    if "local" in step:
        return f"local · {step['local'].translate(_LINE_BREAKS)}"
    return f"{step['rule']} ← {', '.join(step['premises'])} · {step['reason']}"


def _comparison_lines(report):
    pair = report["comparison"]
    marker = " · TRUNCATED" if pair["truncated"] else ""
    yield f"Comparing {pair['sign']}{marker}"
    table = [("Path", "Claim", f"Proof {pair['left']}", f"Proof {pair['right']}", "Relation")]
    for row in pair["rows"]:
        claim = row["claim"]
        cells = []
        for side in ("left", "right"):
            choice = row[side]
            if choice is None:
                cells.append("—")
            else:
                step = report["graph"][claim][choice]
                label = step["rule"] if "rule" in step else _label(step)
                cells.append(f"[{choice}] {label}")
        path = ".".join(map(str, row["path"])) or "root"
        table.append((path, claim, *cells, row["relation"]))
    widths = [max(map(len, column)) for column in zip(*table)]
    for row in table:
        yield " | ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip()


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
        for i, tree in enumerate(side["proofs"]):
            prefix = f"Proof {i}  " if "comparison" in report else ""
            lines.append("  " + prefix + trace(tree))
    if "comparison" in report:
        lines.extend(_comparison_lines(report))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docs", nargs="+", metavar="DOC", help="document keys, seven or none")
    parser.add_argument("query", help="signed formula")
    parser.add_argument("--local", action="append", default=[], metavar="CLAIM",
                        help="add a signed assumption (repeatable)")
    parser.add_argument("--limit", type=int,
                        help=f"positive expansion limit per sign (default {DEFAULT_LIMIT})")
    parser.add_argument("--json", action="store_true", help="show the result as JSON")
    # Preserve the abbreviations that --count-cap would make ambiguous.
    parser.add_argument("--compare", "--co", "--c", type=int, nargs=2, metavar=("LEFT", "RIGHT"),
                        help="compare two zero-based proof indices for the signed query")
    parser.add_argument("--count-cap", type=int, metavar="N",
                        help="count up to N proofs per sign without expanding trees")
    args = parser.parse_args(argv)
    if args.count_cap is not None and (args.limit is not None or args.compare is not None):
        parser.error("--count-cap cannot be combined with --limit or --compare")
    try:
        docs = documents(" ".join(args.docs))
        local = {typed(p): "command line" for p in args.local}
        if args.count_cap is not None:
            counts = capped_proof_counts(args.query, docs, local, cap=args.count_cap)
            if args.json:
                print(json.dumps(counts, ensure_ascii=False, indent=2))
            else:
                for sign, side in counts.items():
                    marker = " · TRUNCATED" if side["truncated"] else ""
                    print(f"{sign} · {side['count']}{marker}")
            return
        limit = DEFAULT_LIMIT if args.limit is None else args.limit
        report = explore(args.query, docs, local, limit=limit)
        if args.compare:
            report["comparison"] = compare_proofs(report, report["query"], *args.compare)
    except ValueError as error:
        message = str(error)
        # Shared parsers give option names relative to the dialogue CLI.
        if message.endswith("See --sources."):
            message = message.removesuffix("See --sources.") + "Run python3.12 -B -m casaubon list"
            if args.count_cap is None:
                message += " or python3.12 -B dialogue.py --sources"
        elif message.endswith("See --language."):
            message = message.removesuffix("See --language.") + "Run python3.12 -B dialogue.py --language"
        parser.error(message)
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else format_text(report))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
