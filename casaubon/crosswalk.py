"""Link bundled dialogue turns to their emitted Agda answers and source passages."""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from dataclasses import dataclass
from itertools import product
import json

from . import catalog, certify, dialogue
from .provenance import build_graph, minimal_requirements
from .registry import AGDA, CASES, DOCS, get_case
from .replay_html import trace
from .sensitivity import _selection
from .supports import _subgraph


def minimum_passage_additions(query, *, docs, max_checks=4096):
    """All least-cardinality passage additions proving one signed query.

    Pool only the selected keys' exact catalog links. Each (key, registry
    locator) adds all grants mapped there. Return sorted tuples of units,
    ((),) for existing support or () if even the full pool lacks the sign.
    Raise ValueError on an incomplete requirement search.
    """
    return minimum_joint_passage_additions((query,), docs=docs, max_checks=max_checks)


def minimum_joint_passage_additions(queries, *, docs, max_checks=4096):
    """Return all smallest passage sets supporting every requested sign.

    Supply a nonempty iterable of signed queries. Duplicates count once.
    Units and return conventions match minimum_passage_additions. One
    budget covers the proof graph and the final combination of supports.
    An incomplete search raises ValueError.
    """
    signs = _signed_queries(queries)
    pool = _selection(docs, DOCS, "document")
    # Fixed leaves cost nothing, even when their locator has unlinked grants.
    fixed = {p: entry.id for entry in catalog.load() if entry.document in pool
             for p in entry.grants}
    graph = _subgraph(build_graph(pool, local=fixed), signs)
    root = signs[0] if len(signs) == 1 else signs
    if len(signs) > 1 and all(sign in graph for sign in signs):
        # A tuple key cannot collide with a literal. This local last step
        # combines every incomparable route before we minimize by size.
        graph[root] = [dict(premises=signs)]
    return _minimum_passages(graph, root, max_checks)


def _signed_queries(queries):
    if isinstance(queries, str):
        raise ValueError("Supply a collection of signed queries.")
    signs = tuple(sorted({dialogue.typed(query) for query in queries}))
    if not signs:
        raise ValueError("Supply at least one signed query.")
    return signs


@dataclass(frozen=True)
class PassageReading:
    """Independently withhold (excerpt id, sign) and (document, sign) pairs.

    The latter affect only wider grants bought at their registry locator.
    To withhold a premise entirely, remove every source of it in the pool.
    """
    without_links: frozenset[tuple[str, str]] = frozenset()
    without_grants: frozenset[tuple[str, str]] = frozenset()

    def __post_init__(self):
        object.__setattr__(self, "without_links", frozenset(self.without_links))
        object.__setattr__(self, "without_grants", frozenset(self.without_grants))

    def _admits(self, claim, step):
        if "local" in step:
            return (step["local"], claim) not in self.without_links
        if "document" in step:
            return (step["document"], claim) not in self.without_grants
        return True


def _available(graph, signs, allowed):
    """Retain all proofs whose leaves are available, in dependency order."""
    enabled = {}
    for claim, steps in graph.items():
        choices = [step for step in steps if allowed(claim, step)
                   and all(p in enabled for p in step.get("premises", ()))]
        if choices:
            enabled[claim] = choices
    return _subgraph(enabled, signs)


def minimum_passages_across_readings(queries, *, docs, readings, max_checks=4096):
    """Map each smallest passage tuple to its proof graphs in reading order.

    Supply nonempty iterables of signed queries and PassageReading objects.
    Selectors must belong to the chosen documents. Each graph maps signs to
    alternative steps, with local excerpt ids, document/locator pairs or
    rules and their premises. Each returned graph can be annotated
    independently. An empty mapping means impossible, a key of
    () means already supported. One budget covers all readings and their
    combination. An incomplete search raises ValueError.
    """
    signs = _signed_queries(queries)
    _, graphs = _reading_graphs(signs, docs, readings)
    combined = {}
    goals = []
    for i, graph in enumerate(graphs):
        # Distinguish inference nodes, but charge for the same passage
        # across readings. No premise may travel between proof graphs.
        for claim, steps in graph.items():
            combined[i, claim] = [
                dict(step, premises=[(i, p) for p in step.get("premises", ())])
                for step in steps]
        goals.extend((i, sign) for sign in signs)
    root = tuple(goals)
    if all(goal in combined for goal in goals):
        combined[root] = [dict(premises=goals)]
    choices = _minimum_passages(combined, root, max_checks)
    return {units: tuple(_selected_graph(g, signs, units) for g in graphs)
            for units in choices}


def _reading_graphs(signs, docs, readings):
    keys = _selection(docs, DOCS, "document")
    links = {(e.id, p): e for e in catalog.load() if e.document in keys for p in e.grants}
    grants = {(key, p) for key in keys for p in DOCS[key].claims}
    full = _subgraph(build_graph(keys), signs)
    for (excerpt, claim), entry in links.items():
        if claim in full:
            full[claim].append(dict(local=excerpt, key=entry.document, locator=entry.locator))

    graphs = []
    for reading in readings:
        if not isinstance(reading, PassageReading):
            raise ValueError("Supply PassageReading objects.")
        if not reading.without_links <= links.keys() or not reading.without_grants <= grants:
            raise ValueError("Unknown catalog link or wider grant in selected documents.")
        graphs.append(_available(full, signs, reading._admits))
    if not graphs:
        raise ValueError("Supply at least one reading.")
    return full, graphs


def _supplier(step):
    return step["local"] if "local" in step else (step["document"], step["locator"])


def _selected_graph(graph, signs, units, support=None, suppliers=None):
    def selected(claim, step):
        if "rule" in step:
            return True
        if support is not None and claim not in support:
            return False
        if suppliers is not None and suppliers[claim] != _supplier(step):
            return False
        return "document" not in step or (step["document"], step["locator"]) in units

    # Filtering retains shared step dictionaries and rule premise lists.
    # Copy only the selected proof so annotations stay with one reading.
    return deepcopy(_available(graph, signs, selected))


def minimum_passages_with_argument_bound(query, *, docs, readings, max_arguments,
                                         max_checks=4096, preserve_suppliers=False):
    """All smallest passage tuples proving one sign with at most k arguments.

    Return one witness per tuple, a sequence of (support, proof graph) pairs
    in PassageReading order. A support is a frozenset of direct signed
    premises, minimal by inclusion. By default suppliers may differ across
    readings of one argument. With preserve_suppliers=True each argument
    also fixes one supplier per premise, shown in the graph as a local
    excerpt ID or a wider (document, locator) pair.
    As in minimum_passages_across_readings, {} means impossible and () as
    a key means no additions. One check budget covers both requirement
    searches. Raise ValueError on cutoff or an invalid nonnegative bound.
    """
    if type(max_arguments) is not int or max_arguments < 0:
        raise ValueError("max_arguments must be a nonnegative integer.")
    if type(preserve_suppliers) is not bool:
        raise ValueError("preserve_suppliers must be a boolean.")
    sign = dialogue.typed(query)
    full, graphs = _reading_graphs((sign,), docs, readings)

    # First count direct signs, including free links, independently of
    # where they occur. Each sign acts as its own optional requirement.
    abstract = {}
    for claim, steps in full.items():
        abstract[claim] = [dict(premises=s["premises"]) for s in steps if "rule" in s]
        if any("rule" not in s for s in steps):
            abstract[claim].append(dict(rule=claim))
    basis = _requirements(abstract, sign, max_checks, rules=abstract)
    supports = [premises for _, premises in basis["families"][sign]]
    remaining = max_checks - basis["checked"]

    # Now use the two coordinates of minimal_requirements for paid
    # passages and argument IDs. Group alternatives at a leaf only when
    # they are interchangeable for argument identity.
    combined = {}
    argument_ids = {}
    seeds = 0
    for i, graph in enumerate(graphs):
        leaves = defaultdict(list)
        for claim, steps in graph.items():
            for step in steps:
                if "rule" in step:
                    continue
                leaf = claim, _supplier(step) if preserve_suppliers else None
                if (i, leaf) not in combined:
                    leaves[claim].append(leaf)
                    combined[i, leaf] = []
                combined[i, leaf].append(step)
        combined[i] = []
        for index, support in enumerate(supports):
            for assignment in product(*(leaves[p] for p in support)):
                # Each assignment costs at least one seed in the search
                # below. Bound the expansion before materializing it all.
                seeds += 1
                if seeds > remaining:
                    raise ValueError("Incomplete passage search. Increase max_checks.")
                # Preserve the original support ordering for default witnesses.
                number = len(argument_ids) if preserve_suppliers else index
                label = argument_ids.setdefault(assignment, str(number))
                combined[i].append(dict(rule=label, premises=[(i, leaf) for leaf in assignment]))
    arguments = {label: dict(assignment) for assignment, label in argument_ids.items()}
    root = "all"
    combined[root] = [dict(premises=range(len(graphs)))]
    result = _requirements(combined, root, remaining, rules=arguments)
    feasible = [(units, labels) for units, labels in result["families"][root]
                if len(labels) <= max_arguments]
    if not feasible:
        return {}
    size = min(len(units) for units, _ in feasible)

    def witness(graph, units, labels):
        for label in labels:
            assignment = arguments[label]
            support = frozenset(assignment)
            proof = _selected_graph(graph, (sign,), units, support,
                                    assignment if preserve_suppliers else None)
            if sign in proof:
                return support, proof
        raise AssertionError("Argument cover lacks a witness.")

    answers = {}
    for units, labels in sorted(feasible):
        if len(units) == size and units not in answers:
            answers[units] = tuple(witness(g, units, labels) for g in graphs)
    return answers


def minimum_shared_passage_additions(query, *, docs, max_checks=4096):
    """All smallest additions proving query from the common direct grants.

    Intersect grants before inference across a nonempty selection of keys.
    Each exact catalog link is free only at its own key. Return ((),) for
    existing support or () for impossibility. Raise ValueError on cutoff.
    """
    sign = dialogue.typed(query)
    keys = _selection(docs, DOCS, "document")
    if not keys:
        raise ValueError("Supply at least one document.")
    linked = {(entry.document, p) for entry in catalog.load() if entry.document in keys
              for p in entry.grants}
    common = set.intersection(*(set(DOCS[key].claims) for key in keys))
    graph = _subgraph(build_graph(local=dict.fromkeys(sorted(common), "common")), (sign,))
    # Each missing witness must supply the claim, but any of its granting
    # passages suffices. minimal_requirements charges shared locators once.
    passages = {}
    for claim, steps in graph.items():
        for step in steps:
            if "local" in step:
                units = [(key, claim) for key in keys if (key, claim) not in linked]
                for key, literal in units:
                    passages[key, literal] = [dict(document=key, locator=locator)
                                              for p, locator in DOCS[key].grant_locations()
                                              if p == literal]
                step["premises"] = units
    return _minimum_passages(passages | graph, sign, max_checks)


def _requirements(graph, root, max_checks, *, rules=()):
    result = minimal_requirements(dict(graph=graph, signs=(root,)),
                                  rules=rules, unit="passage", max_checks=max_checks)
    if result["truncated"]:
        raise ValueError("Incomplete passage search. Increase max_checks.")
    return result


def _minimum_passages(graph, root, max_checks):
    result = _requirements(graph, root, max_checks)
    routes = result["families"][root]
    if not routes:
        return ()
    # With no optional rules, requirements are ordered by passage count.
    size = len(routes[0][0])
    return tuple(units for units, _ in routes if len(units) == size)


def _passage(key, literal):
    doc = DOCS[key]
    return dict(document=key, locator=doc.claims[literal], mapping=f"sources/{doc.case}/case.json")


def _lemma(step, excerpts, documents, constructor_lines):
    row = dict(name=step.name, literal=step.literal, constructor=step.constructor)
    if step.constructor is None:
        row.update(kind="absent", excluded=list(step.excluded),
                   blocked=[list(pair) for pair in step.blocked])
    elif step.constructor == "given":
        row.update(kind="personal", grant=step.grant)
    elif step.grant:
        # Use the emitted read grant. Several books can grant the same sign.
        key = step.grant.removeprefix("read-")
        row.update(kind="document", grant=step.grant, **_passage(key, step.literal),
                   constructor_line=constructor_lines[step.constructor],
                   url=DOCS[key].url, excerpts=excerpts.get((key, step.literal), []))
        row["unused_alternatives"] = [
            _passage(other, step.literal) for other in documents
            if other != key and step.literal in DOCS[other].claims
        ]
    else:
        row.update(kind="derived", premises=list(step.premises))
    return row


def _turns():
    for case in CASES.values():
        label = case.name + "/dialogue.txt"
        lines = case.path.read_text(encoding="utf-8").splitlines()
        for step in trace(lines, label):
            words = step.text.partition("#")[0].split()
            if len(words) < 2 or words[1] not in ("?", "by", "+", "-", "~"):
                continue
            who, op = words[:2]
            row = dict(case=case.name, line=step.line, text=step.text, op=op,
                       readings={name: step.voices[name].lexicon for name in who.split("&")},
                       depth=step.depth, answers=[],
                       diagnostic=None if step.answers else step.reply[0])
            yield row, step.answers


def _totals(rows):
    questions = [r for r in rows if r["op"] == "?"]
    missing = Counter(r["diagnostic"].split()[0] for r in questions if not r["answers"])
    answers = [a for r in rows for a in r["answers"]]
    roots = Counter(s["kind"] for a in answers if a["kind"] == "question"
                    for s in a["lemmas"] if s["name"] in (a["left"], a["right"]))
    return dict(questions=len(questions), answered=len(questions) - missing.total(),
                missing=dict(missing), answers=len(answers), question_roots=dict(roots),
                kinds=dict(Counter(a["kind"] for a in answers)),
                scopes=len({a["scope"] for a in answers}))


def build(case=None):
    """Return JSON-ready rows. Select a case only after global answer numbering."""
    selected = get_case(case).name if case is not None else None
    dialogue.validate()
    excerpts = defaultdict(list)
    for passage in catalog.load():
        for literal in passage.grants:
            excerpts[passage.document, literal].append(passage.id)

    turns = list(_turns())
    samples = (record.sample for _, records in turns for record in records)
    source, answers = certify.session_trace(samples)
    kernel = certify.kernel()
    for filename, generated in (("Councils.agda", kernel), ("Sessions.agda", source)):
        if (AGDA / filename).read_bytes() != generated.encode("utf-8"):
            raise ValueError(f"{filename} differs from bundled replay. Run python3 -m casaubon check.")
    constructor_lines = {line.split()[0]: i for i, line in enumerate(kernel.splitlines(), 1)
                         if line.startswith("  from-") and " : Γ (book " in line}
    locations = {line.split()[0]: i for i, line in enumerate(source.splitlines(), 1)
                 if line.startswith("  answer-") and " : Status " in line}

    rows = []
    emitted = iter(answers)
    for row, records in turns:
        for index in range(len(records)):
            a = next(emitted)
            kind = {"?": "question", "by": "rule"}.get(row["op"], "clash" if index else "before")
            row["answers"].append(dict(
                kind=kind, scope=a.scope, name=a.name, agda_line=locations[a.name],
                query=a.query, verdict=a.verdict, note=a.note,
                documents=list(a.documents), assumptions=list(a.assumptions),
                left=a.left, right=a.right,
                lemmas=[_lemma(s, excerpts, a.documents, constructor_lines) for s in a.lemmas]))
        if selected is None or row["case"] == selected:
            rows.append(row)
    return dict(totals=_totals(rows), rows=rows)


def _text(report):
    t = report["totals"]
    yield f"{t['answered']}/{t['questions']} questions answered · {t['answers']} answers in {t['scopes']} scopes"
    for key, label in (("missing", "Questions without answers"), ("kinds", "Answers by kind"),
                       ("question_roots", "Question roots across both signs")):
        if t[key]:
            yield label + " · " + ", ".join(f"{n} {k}" for k, n in t[key].items())
    yield "Trials and personal premises are hypothetical. OPEN applies only to this fragment."
    for r in report["rows"]:
        yield f"\nsources/{r['case']}/dialogue.txt:{r['line']}  {r['text']}"
        for name, readings in r["readings"].items():
            if readings:
                yield f"  {name} reads " + ", ".join(f"{k}={v}" for k, v in readings.items())
        if r["diagnostic"]:
            yield f"  No answer · {r['diagnostic']}"
        for a in r["answers"]:
            yield (f"  {a['kind']} · {a['verdict'].upper()} {a['query']} · "
                   f"agda/Sessions.agda:{a['agda_line']} {a['scope']}.{a['name']} "
                   f"= {a['left']} , {a['right']}")
            yield ("  Books " + (", ".join(a["documents"]) or "none") +
                   " · Personal " + (", ".join(a["assumptions"]) or "none"))
            for s in a["lemmas"]:
                if s["kind"] == "absent":
                    continue
                args = s["premises"] if s["kind"] == "derived" else [s["grant"]]
                proof = " ".join([s["constructor"], *args])
                if s["kind"] == "document":
                    proof += f" · agda/Councils.agda:{s['constructor_line']}"
                yield f"    {s['name']} {s['literal']} · {s['kind']} · {proof}"
                if s["kind"] == "document":
                    yield f"      {s['document']} · {s['locator']} · {s['mapping']}"
                    if s["excerpts"]:
                        yield "      Catalog · " + ", ".join(s["excerpts"])
                    for alt in s["unused_alternatives"]:
                        yield f"      Unused alternative · {alt['document']} · {alt['locator']} · {alt['mapping']}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", action="append", default=[],
                        help="select one case by number, folder or slug (at most once)")
    parser.add_argument("--json", action="store_true", help="include both full dependency traces")
    args = parser.parse_args(argv)
    if len(args.case) > 1:
        parser.error("--case may be specified only once")
    try:
        report = build(args.case[0] if args.case else None)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else "\n".join(_text(report)))


if __name__ == "__main__":
    main()
