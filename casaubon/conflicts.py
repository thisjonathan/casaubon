"""Find inclusion-minimal pooled contexts proving both signs of a typed query."""
import argparse
from collections.abc import Mapping, Set
from itertools import combinations, islice, product
import json
import re
import sys

from .corpus import RULES
from .dialogue import clashes, close, flip, status, typed
from .provenance import build_graph, minimal_requirements
from .registry import DOCS
from .sensitivity import _selection
from .supports import _cut_family, _omissions, _signed_claims, _subgraph
from .theory import minimal


def _trace(graph, claim):
    # Document and local grants precede rules in the provenance graph.
    step = graph[claim][0]
    if "local" in step:
        return dict(claim=claim, assumption=step["local"])
    if "document" in step:
        return dict(claim=claim, **step)
    return dict(claim=claim, rule=step["rule"], reason=step["reason"],
                premises=[_trace(graph, p) for p in step["premises"]])


def _items(value, message):
    if isinstance(value, (str, bytes, bytearray)):
        raise ValueError(message)
    try:
        return iter(value)
    except TypeError:
        raise ValueError(message) from None


def _document_keys(docs):
    keys = set()
    for key in _items(docs, "Pass document keys as collections, not single strings."):
        if not isinstance(key, str):
            raise ValueError(f"Each document key must be a string, got {key!r}.")
        keys.add(key)
    return sorted(keys)


def _inputs(docs, assumptions, max_checks):
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("Give a positive integer for --max-checks.")
    return _pool(docs, assumptions)


def _pool(docs, assumptions):
    books = _document_keys(docs)
    for code in books:
        if code not in DOCS:
            raise ValueError(f"Unknown document {code!r}.")
    trials = {}
    pair_error = "Each assumption must be a (name, formula) pair."
    for row in _items(assumptions, "Pass an iterable of (name, formula) pairs."):
        if isinstance(row, Mapping):
            raise ValueError(f"{pair_error} Pass assumptions=mapping.items() for a mapping.")
        if isinstance(row, Set):
            raise ValueError("Each assumption must be an ordered (name, formula) pair. "
                             "Use a tuple or list instead of a set or frozenset.")
        fields = tuple(islice(_items(row, pair_error), 3))
        if len(fields) != 2:
            raise ValueError(pair_error)
        name, literal = fields
        if (not isinstance(name, str) or not re.fullmatch("[A-Za-z][A-Za-z0-9]*", name)
                or name in trials):
            raise ValueError(f"Invalid or repeated assumption name {name!r}.")
        trials[name] = typed(literal)
    return books, dict(sorted(trials.items()))


def _document_leaves(tree):
    if "document" in tree:
        yield tree
    for premise in tree.get("premises", ()):
        yield from _document_leaves(premise)


def _pair(left, right):
    # A registry page can host several documents, each with several grants.
    def links(ground):
        return {(leaf["document"], leaf["claim"]): leaf
                for leaf in _document_leaves(ground["proof"])}

    a, b = links(left), links(right)
    return dict(query=left, opposite=right,
                shared_documents=sorted({d for d, _ in a} & {d for d, _ in b}),
                shared_urls=sorted({p["url"] for p in a.values()} &
                                   {p["url"] for p in b.values()}),
                shared_grants=[a[key] for key in sorted(a.keys() & b.keys())])


def analyze(query, *, docs=(), assumptions=(), max_checks, explain_pooling=False,
            max_pairs=None, full_without=False, known_signs=False, first_witnesses=False):
    """One check per subset, including the empty set. Assumptions are (name, literal) pairs.

    With explain_pooling, each conflict lists signed roots in requires_pooling
    (query first) that no single member derives alone. A whole document or
    one named hypothetical grant counts as a member, regardless of speaker.
    This reuses singleton checks and covers only conflicts reached by max_checks.

    A positive max_pairs adds up to that many pairs of inclusion-minimal
    grounds per conflict, with one proof per ground and their shared links.

    With full_without=True, full_without maps each member to the verdict
    after removing it from the entire pool. Each row's without still removes
    members from that conflict alone. The map is None until all 2**n subsets
    of n distinct members have been checked. It costs no additional checks.

    With known_signs=True, list the query and its opposite, query first,
    whenever witnessed in any checked subset. They may come from different
    subsets. An absent sign remains unresolved until the search is complete.

    With first_witnesses=True, return the first checked subset and one proof
    for each witnessed sign, query first. This omits alternative grounds.
    """
    if max_pairs is not None and (type(max_pairs) is not int or max_pairs < 1):
        raise ValueError("Give a positive integer for --max-pairs.")
    query = typed(query)
    roots = (query, flip(query))
    books, trials = _inputs(docs, assumptions, max_checks)
    domain = ["doc:" + d for d in books] + ["trial:" + n for n in trials]
    if not domain:
        raise ValueError("Select at least one --doc or --assume.")
    conflicts = []
    report = dict(query=query, documents=books, assumptions=trials, max_checks=max_checks,
                  checked=0, truncated=False, full_status=None, conflicts=conflicts)
    if full_without:
        report["full_without"] = None
    if known_signs:
        report["known_signs"] = []
    if first_witnesses:
        witnesses = {}
        report["first_witnesses"] = []

    # Monotonicity makes one-element deletions sufficient for each sign too.
    if max_pairs is not None:
        report["max_pairs"] = max_pairs
        minima = {p: {} for p in roots}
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
            if known_signs and len(report["known_signs"]) < 2:
                seen = report["known_signs"]
                report["known_signs"] = [p for p in roots if p in seen or p in graph]
            if first_witnesses and len(witnesses) < 2:
                for p in roots:
                    if p in graph and p not in witnesses:
                        witnesses[p] = dict(members=list(subset), proof=_trace(graph, p))
                        report["first_witnesses"] = [witnesses[r] for r in roots if r in witnesses]
            members = frozenset(subset)
            verdict = status(graph, query)
            current[members] = verdict
            if full_without and size == len(domain):
                report["full_without"] = {m: previous[members - {m}] for m in domain}
            if explain_pooling and size == 1:
                singletons[subset[0]] = {p for p in roots if p in graph}
            if max_pairs is not None:
                for p, single in zip(roots, ("supported", "opposed")):
                    if p in graph and all(previous[members - {m}] not in (single, "both")
                                          for m in subset):
                        minima[p][members] = dict(members=list(subset), proof=_trace(graph, p))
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
            if max_pairs is not None:
                # Every such pair covers the conflict, or its union would
                # be a smaller clash. No further graph checks are needed.
                sides = [[g for s, g in minima[p].items() if s <= members] for p in roots]
                row["pairs"] = [_pair(a, b) for _, (a, b) in
                                zip(range(max_pairs), product(*sides))]
                row["pairs_truncated"] = len(sides[0]) * len(sides[1]) > max_pairs
            conflicts.append(row)
        previous = current
    report["full_status"] = previous[frozenset(domain)]
    return report


def _trial_graph(books, trials, selected):
    # Reachability needs one origin per literal. For withdrawals, each
    # selected name supplies a separate alternative to any fixed origin.
    tokens = {"trial:" + name: trials[name] for name in selected}
    fixed_names = trials.keys() - selected
    fixed = {p: name for name, p in trials.items() if name in fixed_names}
    local = {p: token for token, p in tokens.items()}
    graph = build_graph(books, local | fixed)
    for literal in local.keys() - fixed.keys():
        graph[literal] = [s for s in graph[literal] if "local" not in s]
    for token, literal in tokens.items():
        graph[literal].append(dict(rule=token))
    return graph, tokens


def clash_requirements(query, *, docs=(), assumptions=(), rules=(), omissions=(), max_checks=4096):
    """Minimal pooled BOTH requirements at grant and passage scale.

    Each route is (evidence pairs, optional rule labels, trial names).
    Discard routes using omitted (document, signed grant) pairs before
    projecting to passages. The budget is unchanged.
    Count provenance steps, premise unions and opposing support pairs.
    Return families=None if the positive budget cannot cover both signs
    and their complete product. Unlisted rules remain available.
    """
    query = typed(query)
    signs = (query, flip(query))
    books, trials = _inputs(docs, assumptions, max_checks)
    if not books and not trials:
        raise ValueError("Select at least one --doc or --assume.")
    optional = _selection(rules, RULES, "rule")
    omissions = _omissions(omissions, books)
    graph, tokens = _trial_graph(books, trials, trials)
    graph = _subgraph(graph, signs)
    result = minimal_requirements(dict(graph=graph, signs=signs), unit="grant",
                                  rules=set(optional).union(tokens), max_checks=max_checks)
    report = dict(query=query, documents=books, assumptions=trials, rules=optional,
                  max_checks=max_checks, checked=result["checked"], truncated=True, families=None)
    if omissions:
        report["omissions"] = list(omissions)
    if result["truncated"]:
        return report
    left, right = (result["families"][sign] for sign in signs)
    cost = len(left) * len(right)
    if report["checked"] + cost > max_checks:
        return report
    report["checked"] += cost

    def routes(family):
        return [frozenset(evidence + labels) for evidence, labels in family]

    grants = minimal(a | b for a, b in product(routes(left), routes(right)))
    if omissions:
        # Every superset of a discarded route also uses the omitted grant.
        withheld = set(omissions)
        grants = [route for route in grants if withheld.isdisjoint(route)]
    # Project only documentary coordinates. A surviving permission can
    # make one route strictly larger once two grants share a locator.
    def passage(item):
        if isinstance(item, str):
            return item
        doc, claim = item
        return doc, DOCS[doc].claims[claim]

    passages = minimal(map(passage, route) for route in grants)

    def separate(route):
        return (tuple(sorted(x for x in route if isinstance(x, tuple))),
                tuple(sorted(route.intersection(optional))),
                tuple(sorted(t.removeprefix("trial:") for t in route.intersection(tokens))))

    report.update(truncated=False, families={
        unit: tuple(sorted(map(separate, family), key=lambda row: (sum(map(len, row)), row)))
        for unit, family in (("grant", grants), ("passage", passages))})
    return report


def audit_objections(document, *, max_trials):
    """Try one hypothetical grant at a time against a single document.

    >>> from casaubon.conflicts import audit_objections
    >>> report = audit_objections("431", max_trials=98)
    >>> [r["query"] for r in report["trials"]["count(subjects,two)"]]
    ['count(subjects,one)', 'count(subjects,two)']

    Test both signs of each atom in the document, rule premises and rule
    conclusions, in lexical order of signed literals. A positive max_trials
    bounds this prefix. Missing trials remain unresolved when truncated.
    Each checked literal maps to sorted analyze reports for all clashes
    after adding it, including any already listed in baseline. An empty
    list means no clash. Grounds count the whole document as one member
    and the hypothetical grant T as the other, with one proof per ground.
    """
    if type(max_trials) is not int or max_trials < 1:
        raise ValueError("Give a positive integer for max_trials.")
    if not isinstance(document, str) or document not in DOCS:
        raise ValueError(f"Unknown document {document!r}.")

    vocabulary = set(DOCS[document].claims)
    for rule in RULES.values():
        vocabulary.update((*rule.premises, rule.conclusion))
    candidates = sorted(vocabulary | {flip(p) for p in vocabulary})
    books = [document]
    baseline = sorted(clashes(close(books)))
    trials = {}
    for literal in candidates[:max_trials]:
        queries = clashes(close(books, {literal: "T"}))
        # Two members have four subsets and at most two incomparable
        # minimal grounds per sign, hence at most four pairs.
        trials[literal] = [
            analyze(query, docs=books, assumptions=[("T", literal)],
                    max_checks=4, max_pairs=4, explain_pooling=True, full_without=True)
            for query in sorted(queries)
        ]
    return dict(document=document, baseline=baseline, candidates=len(candidates),
                max_trials=max_trials, checked=len(trials),
                truncated=len(trials) < len(candidates), trials=trials)


def repairs(*, docs, protected=(), assumptions=(), max_checks, explain=False):
    """Count nonempty drops after two fixed closures. Explanations cost one
    extra closure per dropped key in each reported repair, outside max_checks.
    """
    books, trials = _inputs(docs, assumptions, max_checks)
    fixed = _document_keys(protected)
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


def _after_omissions(graph, withheld):
    if not withheld:
        return graph
    # Premises precede conclusions. Remove disabled steps before passage
    # minimization can merge grants at one locator.
    edited = {}
    for claim, steps in graph.items():
        enabled = [step for step in steps
                   if (step.get("document"), claim) not in withheld
                   and all(p in edited for p in step.get("premises", ()))]
        if enabled:
            edited[claim] = enabled
    return edited


def _shared_graph(books, withheld, unit):
    """Conjoin suppliers of each common grant before applying ordinary rules."""
    graph = {}
    for claim, steps in _after_omissions(build_graph(books), withheld).items():
        suppliers = [s for s in steps if "document" in s]
        alternatives = []
        if suppliers and len(suppliers) == len(books):
            # Each document grants a sign at most once. Private leaf keys
            # distinguish its suppliers from the sign used by rule steps.
            leaves = []
            for step in suppliers:
                doc = step["document"]
                leaf = (doc, claim)
                key = claim if unit == "grant" else step["locator"]
                graph[leaf] = [dict(document=doc, locator=key)]
                leaves.append(leaf)
            alternatives.append(dict(premises=leaves))
        alternatives.extend(s for s in steps if "rule" in s
                            and all(p in graph for p in s["premises"]))
        if alternatives:
            graph[claim] = alternatives
    return graph


def _group_goals(groups, books):
    if groups is None:
        return {}
    if not isinstance(groups, Mapping):
        raise ValueError("Expected a mapping from document groups to signed goals.")
    combined = {}
    for members, goals in groups.items():
        group = tuple(_selection(members, books, "document"))
        if not group:
            raise ValueError("Each group must contain at least one selected document.")
        combined.setdefault(group, set()).update(_signed_claims(goals))
    return {group: tuple(sorted(combined[group])) for group in sorted(combined)}


def _preservation_goals(books, goals, separate, shared, groups):
    """Reduce the search without changing the normalized requests in the report."""
    requests = list(groups.items())
    requests.extend(((doc,), signs) for doc, signs in separate.items())
    requests.append((tuple(books), shared))
    # Largest first, so every possible superset has already been considered.
    suppliers = {}
    contexts = {}
    for members, signs in sorted(requests, key=lambda item: -len(item[0])):
        group = frozenset(members)
        for sign in signs:
            larger = suppliers.setdefault(sign, [])
            if not any(group <= other for other in larger):
                larger.append(group)
                contexts.setdefault(members, []).append(sign)
    return tuple(p for p in goals if p not in suppliers), contexts


def preserving_repairs(*, docs, preserve=(), preserve_by_document=None, preserve_shared=(),
                       preserve_by_group=None,
                       assumptions=(), withdrawable_assumptions=(),
                       rules=(), omissions=(), unit="grant",
                       max_requirements=4096, max_combinations=4096):
    """Minimal pooled withdrawals clearing all clashes and retaining each signed goal.

    A repair pairs withdrawn (document, grant or locator) keys with rule labels.
    Omit (document, signed grant) pairs before finding clashes and goal proofs.
    With a nonempty withdrawable_assumptions collection, each repair adds
    a third tuple of withdrawn trial names. Equal formulas can have distinct
    suppliers. Unlisted trials and rules are fixed. Charge steps, premise unions and
    opposing support pairs to max_requirements, then cut extensions to
    max_combinations. Either cutoff gives repairs=None instead of a partial family.

    preserve requires proofs in the pool. Additionally, preserve_by_document
    maps selected document keys to collections of signed goals that each
    document must prove alone, after omissions and without any trials.
    preserve_shared requires proofs from the intersection of all selected
    documents' surviving direct grants, excluding trials. With no documents
    there are no shared grants. In a multi-document group each common
    grant costs one step per supplier plus a conjunction step and its
    premise unions. Singletons use the individual document's graph.
    preserve_by_group maps nonempty groups of selected documents (tuples
    or frozensets) to signed goals. Each group uses its own intersection
    after omissions, without trials. Reordered groups combine their goals.
    All contexts share the same evidence and rule withdrawals. A proof
    from a group's surviving intersection also works in every nonempty
    subgroup and in the pool. Before charging the requirement budget, keep
    only inclusion-maximal groups for each signed goal, counting individual
    documents as singletons and preserve_shared as the full group. Search
    pooled goals separately only when no documentary request implies them.
    The report retains all normalized requests. Both limits default to
    4096. A complete search with an unprovable goal returns repairs=().

    Before charging combinations, intersect the alternatives for each
    protected goal and take the union of those intersections. Every repair
    must keep these evidence keys, rule permissions and trial names. Remove
    them from each clash's withdrawal choices and count identical choices
    only once. An empty choice set makes repair impossible. Even when every
    clash offers a choice, several withdrawals together can destroy all
    alternative proofs of a goal, so each candidate still needs checking.

    >>> from casaubon.conflicts import preserving_repairs
    >>> objections = [("A", "!theotokos(mary)"), ("B", "!theotokos(mary)")]
    >>> report = preserving_repairs(docs=["431"], preserve=["theotokos(mary)"],
    ...     assumptions=objections, withdrawable_assumptions=["A", "B"], rules=["title"])
    >>> report["repairs"]
    (((), (), ('A', 'B')),)

    >>> docs = ["431", "Gregory101"]
    >>> preserving_repairs(docs=docs, unit="passage", rules=["passion"],
    ...     assumptions=[("H", "!suffered(word,human)")], withdrawable_assumptions=["H"],
    ...     preserve_by_document={d: ["theotokos(mary)"] for d in docs})["repairs"]
    (((), (), ('H',)),)

    >>> preserving_repairs(docs=["Cyril12", "Gregory101"], unit="passage",
    ...     assumptions=[("H", "!crucified(word,human)")], withdrawable_assumptions=["H"],
    ...     rules=["cross"], preserve_shared=["suffered(word,human)"])["repairs"]
    (((), (), ('H',)),)

    >>> c, g, k = "Cyril12", "Gregory101", "553"
    >>> suffering = ["suffered(word,human)"]
    >>> groups = {(c, g): suffering, (c, k): suffering, (g, k): ["theotokos(mary)"]}
    >>> options = dict(docs=[c, g, k], preserve_by_group=groups, rules=["cross"],
    ...                assumptions=[("H", "!god(word)")], withdrawable_assumptions=["H"])
    >>> preserving_repairs(**options)["repairs"]
    (((), (), ('H',)), ((('553', 'god(word)'),), (), ()))
    >>> preserving_repairs(**options, unit="passage")["repairs"]
    (((), (), ('H',)),)
    >>> preserving_repairs(**options, preserve=suffering, max_requirements=20,
    ...     preserve_by_document={d: suffering for d in options["docs"]})["requirement_checks"]
    20

    In 553, Anathema 10 supplies both divinity and the crucifixion needed
    for the shared inference to suffering. Withdrawing divinity alone is
    possible at grant scale. At passage scale only the objection can go.

    >>> pair = dict(docs=["Cyril12", "553"], preserve_shared=["suffered(word,human)"],
    ...             assumptions=[("H", "!god(word)")], rules=["cross"], unit="passage")
    >>> fixed = preserving_repairs(**pair, max_combinations=0)
    >>> fixed["truncated"], fixed["repairs"], fixed["combination_checks"]
    (False, (), 0)
    >>> preserving_repairs(**pair, withdrawable_assumptions=["H"], max_combinations=1)["repairs"]
    (((), (), ('H',)),)
    """
    for name, limit in (("max_requirements", max_requirements),
                        ("max_combinations", max_combinations)):
        if type(limit) is not int or limit < 0:
            raise ValueError(f"{name} must be a nonnegative integer.")
    books, trials = _pool(docs, assumptions)
    goals = _signed_claims(preserve)
    shared = _signed_claims(preserve_shared)
    groups = _group_goals(preserve_by_group, books)
    separate = {}
    if preserve_by_document is not None:
        if not isinstance(preserve_by_document, Mapping):
            raise ValueError("Expected a mapping from selected documents to signed goals.")
        for doc in _selection(preserve_by_document, books, "document"):
            separate[doc] = _signed_claims(preserve_by_document[doc])
    labels = _selection(rules, RULES, "rule")
    selected = _selection(withdrawable_assumptions, trials, "assumption")
    omissions = _omissions(omissions, books)
    withheld = set(omissions)
    graph, tokens = _trial_graph(books, trials, selected)
    graph = _after_omissions(graph, withheld)
    # Withdrawals can only lose proofs, so these are all possible clashes.
    baseline = sorted(clashes(graph))
    pooled, contexts = _preservation_goals(books, goals, separate, shared, groups)
    roots = set(pooled).union(baseline, map(flip, baseline))
    result = minimal_requirements(dict(graph=_subgraph(graph, roots), signs=sorted(roots)),
                                  unit=unit, rules=set(labels).union(tokens),
                                  max_checks=max_requirements)
    report = dict(documents=books, assumptions=trials, preserve=goals, rules=labels,
                  unit=unit, baseline=baseline, max_requirements=max_requirements,
                  requirement_checks=result["checked"], max_combinations=max_combinations,
                  combination_checks=0, truncated=True, repairs=None)
    if selected:
        report["withdrawable_assumptions"] = selected
    if separate:
        report["preserve_by_document"] = separate
    if shared:
        report["preserve_shared"] = shared
    if groups:
        report["preserve_by_group"] = groups
    if omissions:
        report["omissions"] = list(omissions)
    if result["truncated"]:
        return report
    families = result["families"]
    survivors = [families[p] for p in pooled]
    # A fixed trial can subsume every documentary proof in the pooled
    # antichain. Compute each witness's alternatives independently.
    for members, signs in contexts.items():
        if len(members) == 1:
            local = _after_omissions(build_graph(members), withheld)
            scale = unit
        else:
            # Shared leaves already carry the requested evidence key in
            # their locator field, independent of the private graph key.
            local = _shared_graph(members, withheld, unit)
            scale = "passage"
        result = minimal_requirements(
            dict(graph=_subgraph(local, signs), signs=signs), unit=scale, rules=labels,
            max_checks=max_requirements - report["requirement_checks"])
        report["requirement_checks"] += result["checked"]
        if result["truncated"]:
            return report
        survivors.extend(result["families"].values())
    if not all(survivors):
        report.update(truncated=False, repairs=())
        return report

    # Evidence pairs and permission strings are disjoint. Each protected
    # family needs at least one untouched alternative.
    indispensable = set()
    for proofs in survivors:
        alternatives = iter(proofs)
        evidence, permissions = next(alternatives)
        common = set(evidence + permissions)
        for evidence, permissions in alternatives:
            common.intersection_update(evidence + permissions)
            if not common:
                break
        indispensable.update(common)

    # Each union is one way to prove both signs. Hit all unions together,
    # since cutting one clash can also destroy a required proof elsewhere.
    routes = set()
    for claim in baseline:
        left, right = families[claim], families[flip(claim)]
        cost = len(left) * len(right)
        if report["requirement_checks"] + cost > max_requirements:
            return report
        report["requirement_checks"] += cost
        for (a, r), (b, s) in product(left, right):
            evidence = set(a).union(b) - indispensable
            permissions = set(r).union(s) - indispensable
            routes.add((tuple(sorted(evidence)), tuple(sorted(permissions))))
    ordered = sorted(routes, key=lambda pair: (len(pair[0]) + len(pair[1]), pair))
    cuts = _cut_family(ordered, survivors, report)
    if selected and cuts is not None:
        triples = ((evidence, tuple(p for p in permissions if p not in tokens),
                    tuple(p.removeprefix("trial:") for p in permissions if p in tokens))
                   for evidence, permissions in cuts)
        cuts = tuple(sorted(triples, key=lambda row: (sum(map(len, row)), row)))
    report.update(truncated=cuts is None, repairs=cuts)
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
    if "known_signs" in report:
        print("Known signs:", ", ".join(report["known_signs"]) or "none witnessed")
    if "first_witnesses" in report:
        print("First witnesses (one proof per sign):" if report["first_witnesses"]
              else "First witnesses: none witnessed")
        for witness in report["first_witnesses"]:
            print("  Subset:", ", ".join(witness["members"]) or "(empty)")
            _show(witness["proof"], "    ")
    signs = report.get("known_signs", report.get("first_witnesses"))
    if signs is not None and report["truncated"] and len(signs) < 2:
        print("Unwitnessed signs remain unresolved until the search is complete.")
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
        for index, pair in enumerate(row.get("pairs", ()), 1):
            print(f"  Minimal grounds {index}")
            for side in ("query", "opposite"):
                ground = pair[side]
                print(f"    {side}:", ", ".join(ground["members"]) or "(empty)")
                _show(ground["proof"], "      ")
            print("    Shared documents:", ", ".join(pair["shared_documents"]) or "none")
            print("    Shared URLs:", ", ".join(pair["shared_urls"]) or "none")
            print("    Shared grants:", ", ".join(
                f"{leaf['document']} {leaf['claim']}" for leaf in pair["shared_grants"]) or "none")
        if row.get("pairs_truncated"):
            print("  PAIRS TRUNCATED. Increase --max-pairs for more grounds.")
        for member, verdict in row["without"].items():
            print(f"  Without {member}: {verdict.upper()}")
    if "full_without" in report:
        if report["full_without"] is None:
            print("Full-pool deletions unavailable (incomplete search).")
        else:
            for member, verdict in report["full_without"].items():
                print(f"Full pool without {member}: {verdict.upper()}")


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
    --assume 'Deny=!theotokos(mary)' --max-checks 8 --explain-pooling

Full-pool deletions require all 2^n subsets (three members, eight checks):
  python3.12 -B -m casaubon.conflicts 'count(naturalwills,two)' \
    --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' \
    --max-checks 8 --full-without

Both signs are witnessed separately before the fourth check tests the pair:
  python3.12 -B -m casaubon.conflicts 'priorabsence(word)' \
    --doc 325 --doc Arius --max-checks 3 --known-signs

The first witness for each sign gives one proof and omits alternative grounds:
  python3.12 -B -m casaubon.conflicts 'priorabsence(word)' \
    --doc 325 --doc Arius --max-checks 3 --first-witnesses --json""")
    parser.add_argument("query", nargs="?", help="signed typed formula (omit for --repairs)")
    parser.add_argument("--repairs", action="store_true",
                        help="drop documents to clear all clashes, keeping assumptions fixed")
    parser.add_argument("--explain", action="store_true",
                        help="with --repairs, show clashes on restoring each drop individually")
    parser.add_argument("--explain-pooling", action="store_true",
                        help="show signs no single document or hypothetical grant in each "
                             "conflict derives alone, reusing checks within the subset limit")
    parser.add_argument("--max-pairs", type=int, metavar="N",
                        help="show up to N minimal ground pairs and shared links per conflict")
    parser.add_argument("--full-without", action="store_true",
                        help="show the query verdict after dropping each member separately "
                             "from the full pool, reusing checks from a complete search")
    parser.add_argument("--known-signs", action="store_true",
                        help="list signs witnessed in checked subsets, query first. "
                             "Unwitnessed signs remain unresolved until exhaustion.")
    parser.add_argument("--first-witnesses", action="store_true",
                        help="show the first checked subset and one proof per witnessed sign, "
                             "query first, even before a conflict is found")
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
            if args.first_witnesses:
                parser.error("--first-witnesses requires a query without --repairs.")
            if args.known_signs:
                parser.error("--known-signs requires a query without --repairs.")
            if args.full_without:
                parser.error("--full-without requires a query without --repairs.")
            if args.max_pairs is not None:
                parser.error("--max-pairs requires a query without --repairs.")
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
                             max_checks=args.max_checks, explain_pooling=args.explain_pooling,
                             max_pairs=args.max_pairs, full_without=args.full_without,
                             known_signs=args.known_signs, first_witnesses=args.first_witnesses)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _display(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
