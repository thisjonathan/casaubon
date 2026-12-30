"""Compare two fragments or show signed judgments across a document matrix."""
import argparse
from collections.abc import Collection, Iterator, Mapping, Sequence
from itertools import combinations, islice, product
import json
from math import prod
import sys

from . import agreement, dialogue, standpoints, theory
from .observations import realizations
from .registry import DOCS
from .terms import SortError


def _check_documents(keys):
    for key in keys:
        if not isinstance(key, str) or key not in DOCS:
            raise ValueError(f"Unknown document {key!r}. Run python3 -m casaubon list.")


def _speaker(side: str | dialogue.Speaker, name: str) -> dialogue.Speaker:
    voice = dialogue.Speaker(books=(side,)) if isinstance(side, str) else side
    if not isinstance(voice, dialogue.Speaker):
        raise ValueError(f"The {name} side must be a document key or Speaker.")
    books = voice.books
    # Validation and context construction each need a fresh traversal.
    if (not isinstance(books, tuple) or isinstance(books, Iterator)
            or type(books).__iter__ is not tuple.__iter__):
        raise ValueError(f"The {name} Speaker.books must be a tuple of document keys "
                         "with standard tuple iteration, e.g. ('John1526',).")
    _check_documents(books)
    return voice


def _proofs(known):
    """Index one derivation per sign. Premises reference entries in the same index."""
    return {
        claim: {"origin": proof.origin, "premises": [p.claim for p in proof.premises]}
        for claim, proof in sorted(known.items())
    }


def _direct_origins(books):
    """Use provenance.build_graph's document records without expanding rules."""
    origins = {}
    for key in books:
        doc = DOCS[key]
        for claim, locator in doc.grant_locations():
            origins.setdefault(claim, []).append(dict(document=key, locator=locator, url=doc.url))
    return origins


def compare(left: str | dialogue.Speaker, right: str | dialogue.Speaker,
            query: str | None = None, *, direct_origins: bool = False) -> dict:
    """Return JSON-ready signed consequences for two keys or speaker contexts.

    A query must be an explicit formula. Each speaker supplies their own books
    and canonical local grants. No readings or commitments are changed.

    Set direct_origins=True to add a signed claim index for each of left,
    right and pooled. Lists contain one document, locator and URL record per
    granting book in first-use order. The index covers all direct document
    grants regardless of query. It omits local grants and rule steps and
    leaves the selected proof for each sign unchanged.

    >>> from casaubon.compare import compare
    >>> from casaubon.dialogue import Speaker
    >>> left = Speaker(books=("325", "381"))
    >>> result = compare(left, Speaker(), "!created(word)", direct_origins=True)
    >>> [r["document"] for r in result["direct_origins"]["left"]["!created(word)"]]
    ['325', '381']
    """
    voices = {"left": _speaker(left, "left"), "right": _speaker(right, "right")}
    session = dialogue.Session(voices=voices)
    inputs = {"left": session.context(("left",)), "right": session.context(("right",)),
              "pooled": session.context(("left", "right"))}
    contexts = {name: dialogue.close(*context) for name, context in inputs.items()}
    a, b, pooled = contexts["left"], contexts["right"], contexts["pooled"]

    answer = None
    if query is not None:
        p = dialogue.typed(query)
        answer = {"claim": p}
        for name, known in contexts.items():
            answer[name] = dialogue.status(known, p)

    result = {
        "documents": {name: list(voice.books) for name, voice in voices.items()},
        **{name: _proofs(known) for name, known in contexts.items()},
        "common": sorted(a.keys() & b.keys()),
        "left_only": sorted(a.keys() - b.keys()),
        "right_only": sorted(b.keys() - a.keys()),
        "new": sorted(pooled.keys() - (a.keys() | b.keys())),
        "conflicts": [[p, dialogue.flip(p)] for p in sorted(dialogue.clashes(pooled))],
        "query": answer,
    }
    if direct_origins:
        result["direct_origins"] = {name: _direct_origins(books)
                                    for name, (books, _) in inputs.items()}
    return result


def _support(index, claim, origins=None):
    """Follow the chosen proof once per signed claim, in premise order."""
    steps = {}
    pending = [claim]
    while pending:
        p = pending.pop()
        if p not in steps:
            proof = index[p]
            steps[p] = {"claim": p, **proof}
            if origins is not None and not proof["premises"]:
                steps[p]["direct_origins"] = origins.get(p, [])
            pending.extend(reversed(proof["premises"]))
    return {"status": dialogue.status(index, claim),
            "kind": "derived" if index[claim]["premises"] else "direct",
            "steps": list(steps.values())}


def pooled_proof(left: str | dialogue.Speaker, right: str | dialogue.Speaker,
                 query: str) -> dict | None:
    """Explain one chosen proof of a signed claim newly derived by pooling.

    Return None if the pool lacks the sign or either side already proves it.
    The report gives the pooled status, proof kind and steps in premise order,
    starting with the conclusion. Each direct leaf lists all sides granting
    that sign through documents or local commitments, even when their origin
    labels coincide. Suppliers describe direct grants only. The report does
    not enumerate alternative proofs or establish which grants are necessary.

    Hypothetical speakers sharing a premise:

    >>> from casaubon.compare import pooled_proof
    >>> from casaubon.dialogue import Speaker
    >>> a = Speaker(claims={"born(child,mary,human)": "trial", "god(word)": "trial"})
    >>> b = Speaker(claims={"sameperson(child,word)": "trial", "god(word)": "trial"})
    >>> proof = pooled_proof(a, b, "theotokos(mary)")
    >>> for step in proof["steps"]:
    ...     if "suppliers" in step:
    ...         print(step["claim"], step["suppliers"])
    sameperson(child,word) ['right']
    born(child,mary,human) ['left']
    god(word) ['left', 'right']
    """
    result = compare(left, right, query)
    claim = result["query"]["claim"]
    if claim not in result["new"]:
        return None

    proof = _support(result["pooled"], claim)
    for step in proof["steps"]:
        if not step["premises"]:
            leaf = step["claim"]
            step["suppliers"] = [
                side for side in ("left", "right")
                if leaf in result[side] and not result[side][leaf]["premises"]
            ]
    return proof


def proof_diff(left: str | dialogue.Speaker, right: str | dialogue.Speaker,
               query: str | None = None, *, direct_origins: bool = False) -> dict:
    """Show shared signs granted directly on just one side, optionally for one sign.

    With direct_origins=True each direct step lists all granting documents
    on that side in first-use order, or an empty list for a local grant alone.
    The chosen proof and its origin labels stay unchanged.
    """
    result = compare(left, right, query, direct_origins=direct_origins)
    origins = result.get("direct_origins", {})
    selected = result["query"]["claim"] if result["query"] else None
    a, b = result["left"], result["right"]
    rows = []
    for claim in result["common"]:
        if selected is not None and claim != selected:
            continue
        if bool(a[claim]["premises"]) != bool(b[claim]["premises"]):
            rows.append({"claim": claim,
                         "left": _support(a, claim, origins.get("left")),
                         "right": _support(b, claim, origins.get("right"))})
    return {"documents": result["documents"], "query": selected, "rows": rows}


def _proof_report(result):
    docs = result["documents"]
    yield f"Left = {', '.join(docs['left'])}    Right = {', '.join(docs['right'])}"
    if result["query"]:
        yield f"Query  {result['query']}"
    yield f"Direct versus derived ({len(result['rows'])})"
    for row in result["rows"]:
        yield row["claim"]
        for side in ("left", "right"):
            support = row[side]
            yield f"  {side}  {support['status'].upper()}  {support['kind']}"
            for step in support["steps"]:
                yield f"    {step['claim']}  ←  {step['origin']}"
                if step["premises"]:
                    yield "      from " + " and ".join(step["premises"])


def _check_projection(projection):
    if projection not in ("closure", "direct", "additional", "enabled"):
        raise ValueError("Use closure, direct, additional or enabled.")


def _evidence(keys, projection):
    if projection == "closure":
        return dialogue.close(keys)
    if projection == "enabled":
        # A direct grant can mask a second last step in close's chosen proof.
        known = dialogue.close(keys)
        return {rule.conclusion for rule in dialogue.RULES.values()
                if all(p in known for p in rule.premises)}
    grants = {claim for key in keys for claim in DOCS[key].claims}
    return grants if projection == "direct" else dialogue.close(keys).keys() - grants


def matrix(documents: Sequence[str], claims: Sequence[str], *, projection: str = "closure") -> dict:
    """Compare signed claims in selector order, retaining repeated rows and columns.

    Each document and the pool have their own evidence. The default "closure"
    includes all consequences. "direct" keeps the original grants. "additional"
    keeps only signs in closure absent from those grants. "enabled" keeps every
    sign with a rule proof, even when a document also grants it directly.
    Rules use the full context before filtering. The matrix never closes the
    filtered evidence again. OPEN means neither sign occurs in the chosen view.

    Cyril grants suffering directly, so it drops out of the pool's additional
    consequences even though Leo and 553 each infer it from crucifixion.

    >>> from casaubon.compare import matrix
    >>> docs = ["Leo28", "Cyril12", "553"]
    >>> row = matrix(docs, ["suffered(word,human)"], projection="additional")["rows"][0]
    >>> row["statuses"], row["pooled"]
    (['supported', 'open', 'supported'], 'open')
    >>> matrix(docs, ["suffered(word,human)"], projection="enabled")["rows"][0]["statuses"]
    ['supported', 'supported', 'supported']
    """
    for name, values in (("documents", documents), ("claims", claims)):
        if not isinstance(values, Sequence) or isinstance(values, str) or not values:
            raise ValueError(f"Give a nonempty sequence of {name}.")
    keys = list(documents)
    _check_documents(keys)
    _check_projection(projection)
    queries = []
    for number, claim in enumerate(claims, 1):
        try:
            queries.append(dialogue.typed(claim))
        except SortError as error:
            message = f"Matrix claim {number} requires an explicit signed formula."
            if error.code == "syntax":
                message += " Use a predicate with typed arguments and an optional leading '!' for denial."
            elif error.code == "unknown_predicate":
                message += f" Unknown predicate {error.head}."
            else:
                message += f" {error}"
            # Keep the parser's fields, including the argument position within this row.
            error.args = (message,)
            raise
    unique = tuple(dict.fromkeys(keys))
    individual = {key: _evidence((key,), projection) for key in unique}
    pooled = _evidence(unique, projection)
    rows = [
        {"claim": p, "statuses": [dialogue.status(individual[key], p) for key in keys],
         "pooled": dialogue.status(pooled, p)}
        for p in queries
    ]
    return {"documents": keys, "rows": rows}


def common_representatives(blocks: Sequence[Sequence[str]], readings: Mapping,
                           query: str, *, max_checks: int = 10000) -> dict:
    """Find one choice of witnesses that works across successful readings.

    Supply disjoint, nonempty blocks of witness names in selection order.
    Each reading name maps to (direct grants by witness, accepted rule names).
    Supply all selected witnesses explicitly, including those with no grants.
    Names can be local. Only the rules are looked up in the registry.

    For each reading, merge direct grants by union within each block, then
    close their intersection under that reading's rules. If it contains the
    signed query, selections lists the choices proving it from the original
    witnesses' shared grants. The intersection keeps whole choices, one
    name per block in input order. Proofs may differ between readings.
    If no merged comparison succeeds, every choice qualifies vacuously.

    max_checks bounds complete choices tested in Cartesian product order,
    excluding the merged checks. Each choice costs one closure per successful
    reading. Both lists and intersection cover only the checked prefix.
    On truncation possible is True for a found witness and None otherwise.
    False requires exhausting the product. This tests one sign and group
    of blocks, without deciding preservation for all groups of original names.

    >>> from casaubon.compare import common_representatives
    >>> from casaubon.corpus import DOCS, RULES
    >>> blocks = [("John1526", "Augustine5"), ("Quicumque",)]
    >>> grants = {k: DOCS[k].claims for block in blocks for k in block}
    >>> trial = dict(grants, Quicumque={"jointorigin(spirit,father,word)", "!created(spirit)"})
    >>> readings = {"direct": (grants, RULES), "collective": (trial, RULES)}
    >>> report = common_representatives(blocks, readings, "proceeds(spirit,father)", max_checks=2)
    >>> report["selections"]
    {'direct': [['John1526', 'Quicumque']], 'collective': [['Augustine5', 'Quicumque']]}
    >>> report["intersection"], report["possible"], report["truncated"]
    ([], False, False)
    """
    claim, inputs = _representative_inputs(blocks, readings, query, max_checks)
    merged, successful = {}, {}
    for label, (grants, rules, pools) in inputs.items():
        merged[label] = claim in theory.closure(set.intersection(*pools), rules)
        if merged[label]:
            successful[label] = grants, rules

    total = prod(map(len, blocks))
    checked = min(total, max_checks)
    selections = {label: [] for label in successful}
    intersection = []
    for choice in islice(product(*blocks), checked):
        uniform = True
        for label, (grants, rules) in successful.items():
            shared = set.intersection(*(grants[k] for k in choice))
            if claim in theory.closure(shared, rules):
                selections[label].append(list(choice))
            else:
                uniform = False
        if uniform:
            intersection.append(list(choice))
    truncated = checked < total
    return {
        "claim": claim, "merged": merged, "selections": selections, "intersection": intersection,
        "possible": True if intersection else None if truncated else False,
        "max_checks": max_checks, "checked": checked, "total": total, "truncated": truncated,
    }


def _representative_inputs(blocks, readings, query, max_checks):
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    if not isinstance(blocks, Sequence) or isinstance(blocks, str) or not blocks:
        raise ValueError("Give a nonempty sequence of blocks.")
    names = set()
    for block in blocks:
        if not isinstance(block, Sequence) or isinstance(block, str) or not block:
            raise ValueError("Each block needs a nonempty sequence of witnesses.")
        for key in block:
            if not isinstance(key, str) or not key or key in names:
                raise ValueError("Use each nonempty witness name exactly once.")
            names.add(key)
    if not isinstance(readings, Mapping) or not readings:
        raise ValueError("Supply at least one reading.")
    claim = dialogue.typed(query)
    inputs = {}
    for label, (records, accepted) in readings.items():
        if not isinstance(records, Mapping) or not names.issubset(records):
            raise ValueError("Supply direct grants for every selected witness.")
        if not isinstance(accepted, Collection) or isinstance(accepted, str):
            raise ValueError("Supply a collection of accepted rule names.")
        rules = {}
        for rule in accepted:
            if rule not in dialogue.RULES:
                raise ValueError(f"Unknown rule {rule!r}.")
            rules[rule] = dialogue.RULES[rule]
        grants = {}
        for key in names:
            raw = records[key]
            if not isinstance(raw, Collection) or isinstance(raw, str):
                raise ValueError("Supply a collection of direct grants per witness.")
            grants[key] = set(map(dialogue.typed, raw))
        pools = [set.union(*(grants[k] for k in block)) for block in blocks]
        inputs[label] = grants, rules, pools
    return claim, inputs


def _optional_grants(blocks, pairs):
    if not isinstance(pairs, Collection) or isinstance(pairs, str):
        raise ValueError("Supply a collection of witness and grant pairs.")
    if not pairs:
        return {}
    optional = {key: set() for block in blocks for key in block}
    for pair in pairs:
        if (not isinstance(pair, Sequence) or isinstance(pair, str) or len(pair) != 2
                or not all(isinstance(item, str) for item in pair)):
            raise ValueError("Each withdrawal needs a witness name and a signed grant.")
        key, grant = pair
        if key not in optional:
            raise ValueError(f"Unknown witness {key!r}.")
        optional[key].add(dialogue.typed(grant))
    return optional


def _sole_optional_grants(blocks, grants, optional):
    # For a given choice we can keep every unchosen supplier. Only a
    # unique supplier can be forced to retain an optional premise.
    unique = {}
    for block in blocks:
        seen, repeated = set(), set()
        for key in block:
            repeated.update(seen & grants[key])
            seen.update(grants[key])
        for key in block:
            present = optional[key] & grants[key]
            if present:
                # Keep even an empty set here. All duplicates may be dropped.
                unique[key] = present - repeated
    return unique


def _withdrawal_requirements(blocks, grants, rules, pools, claim, withdrawable, optional):
    stock = set.union(*pools)
    unique = _sole_optional_grants(blocks, grants, optional) if optional else {}
    # grounds treats unmarked rules as fixed. Mark absent rules too, then
    # exclude every proof that needs one, even if it is absent in just this reading.
    absent = dialogue.RULES.keys() - rules.keys()
    routes = standpoints.grounds(stock, absent | withdrawable, claim)
    routes = [route for route in routes if route.accepts.isdisjoint(absent)]
    for permissions in agreement.ordered({route.accepts for route in routes}):
        available = tuple(route.grants for route in routes if route.accepts <= permissions)
        if unique:
            # Even equal groups may force different grants for different supports.
            for route in routes:
                if route.accepts != permissions:
                    continue
                group = tuple(i for i, pool in enumerate(pools) if route.grants <= pool)
                if group:
                    retained = grants.copy()
                    for key, sole in unique.items():
                        retained[key] = (grants[key] - optional[key]) | (sole & route.grants)
                    yield group, retained, available
            continue
        # With fixed grants, smaller groups at these permissions are redundant.
        groups = agreement.maximal(
            {i for i, pool in enumerate(pools) if route.grants <= pool}
            for route in routes if route.accepts == permissions
        )
        for group in groups:
            yield group, grants, available


def fixed_representatives(blocks: Sequence[Sequence[str]], readings: Mapping,
                          query: str, *, max_checks: int = 10000,
                          withdrawable: Collection[str] = (),
                          withdrawable_grants: Collection[tuple[str, str]] = ()) -> dict:
    """Keep one name per block across every successful nonempty group.

    Inputs follow common_representatives. For each reading, maximal_groups
    lists zero-based block indices. Dropping blocks enlarges the shared
    grants, so a proof on each maximal group covers all its subgroups.
    The chosen names may use different supports across groups and readings.

    Each accepted rule in withdrawable and each (name, signed grant) in
    withdrawable_grants may be removed independently where present. A grant
    withdrawal affects only that name. maximal_groups describes the supplied
    readings before withdrawal. selections and possible account for all withdrawals.

    max_checks bounds complete choices in product order, excluding support
    and group computation. selections contains all witnesses in that prefix.
    With no witness, possible is None on truncation and False on exhaustion.
    """
    claim, inputs = _representative_inputs(blocks, readings, query, max_checks)
    if not isinstance(withdrawable, Collection) or isinstance(withdrawable, str):
        raise ValueError("Supply a collection of withdrawable rule names.")
    for name in withdrawable:
        if not isinstance(name, str) or name not in dialogue.RULES:
            raise ValueError(f"Unknown rule {name!r}.")
    withdrawable = frozenset(withdrawable)
    optional = _optional_grants(blocks, withdrawable_grants)
    maximal_groups = {}
    requirements = []
    for label, (grants, rules, pools) in inputs.items():
        if withdrawable.intersection(rules) or optional:
            checks = list(_withdrawal_requirements(
                blocks, grants, rules, pools, claim, withdrawable, optional))
            maximal_groups[label] = [list(g) for g in agreement.maximal(g for g, _, _ in checks)]
            requirements.extend(checks)
            continue
        stock = set.union(*pools)
        basis = theory.supports(stock, rules)
        supports = basis.requirements.get(claim, ())
        groups = agreement.maximal(
            {i for i, pool in enumerate(pools) if support <= pool} for support in supports
        )
        maximal_groups[label] = [list(group) for group in groups]
        requirements.extend((group, grants, supports) for group in groups)

    total = prod(map(len, blocks))
    checked = min(total, max_checks)
    selections = []
    for _, choice in zip(range(checked), product(*blocks)):
        for group, grants, supports in requirements:
            shared = set.intersection(*(grants[choice[i]] for i in group))
            if not any(s <= shared for s in supports):
                break
        else:
            selections.append(list(choice))
    truncated = checked < total
    return {
        "claim": claim, "maximal_groups": maximal_groups, "selections": selections,
        "possible": True if selections else None if truncated else False,
        "max_checks": max_checks, "checked": checked, "total": total, "truncated": truncated,
    }


def _minimum_sets(coverage, rivals, max_size, max_checks, *, first_only=False):
    # A question separating nobody cannot occur in a minimum cover.
    useful = [q for q in coverage if coverage[q]]
    checked = 0
    minima = []
    for size in range(min(max_size, len(useful)) + 1):
        for group in combinations(useful, size):
            if checked == max_checks:
                return minima, checked, True
            checked += 1
            if set().union(*(coverage[q] for q in group)) == rivals:
                minima.append(list(group))
                if first_only:
                    return minima, checked, False
        if minima:
            return minima, checked, False
    # All useful questions together cover every separable rival.
    return [], checked, True


def _separations(target, documents, questions, projection, *, verdicts=None):
    """Index verdict differences by atom and count them by rival."""
    _check_documents([target])
    if not isinstance(questions, Sequence) or isinstance(questions, str) or not questions:
        raise ValueError("Give a nonempty sequence of questions.")
    _check_projection(projection)
    coverage = {dialogue.typed(q).removeprefix("!"): set() for q in questions}
    known = _evidence((target,), projection)
    answers = {q: dialogue.status(known, q) for q in coverage}
    if verdicts is not None:
        verdicts[target] = list(answers.values())
    distances = {}
    for key in documents:
        if key == target:
            continue
        other = _evidence((key,), projection)
        distances[key] = 0
        if verdicts is not None:
            verdicts[key] = []
        for q, answer in answers.items():
            status = dialogue.status(other, q)
            if verdicts is not None:
                verdicts[key].append(status)
            if status != answer:
                coverage[q].add(key)
                distances[key] += 1
    return coverage, distances


def _selected_documents(documents):
    if not isinstance(documents, Sequence) or isinstance(documents, str) or not documents:
        raise ValueError("Give a nonempty sequence of documents.")
    _check_documents(documents)
    return dict.fromkeys(documents)


def minimum_witness(target: str, documents: Sequence[str], questions: Sequence[str],
                    *, projection: str = "closure", max_states: int = 4096) -> dict:
    """Find one shortest list of questions separating target from all separable rivals.

    Each selected key is read in isolation. Repeated keys and the target itself
    are ignored after selection. As in distinguish, explicit ground questions
    count once per atom in input order. Reversing polarity exchanges supported
    and opposed, preserving every distinction. The witness uses unsigned atoms.
    Projection "closure" includes all consequences, "direct" only grants,
    "additional" only signs in closure absent from the grants, and "enabled"
    all enabled rule heads, including any also granted directly.

    Ties agree on every supplied question under this projection. The search
    keeps the first shortest witness found for each union of separated keys.
    max_states bounds distinct unions including the empty one, not the cost
    of computing verdicts. On overflow ties remain exact and witness is None.
    An empty witness means every selected rival tied.

    >>> from casaubon.compare import minimum_witness
    >>> keys = ["Nestorius", "John1526", "431", "1994"]
    >>> questions = ["!suffered(word,divine)", "christotokos(mary)"]
    >>> result = minimum_witness("Nestorius", keys, questions, max_states=4)
    >>> result["ties"], result["witness"], result["truncated"]
    ([], ['suffered(word,divine)', 'christotokos(mary)'], False)
    """
    coverage, distances = _separations(target, _selected_documents(documents), questions, projection)
    rivals = frozenset(key for key, count in distances.items() if count)
    try:
        best = realizations(coverage, max_states=max_states)
    except ValueError as error:
        if str(error) != "Distinct unions exceed max_states.":
            raise
        witness = None
    else:
        witness = list(best[rivals])
    return {
        "target": target, "projection": projection, "questions": list(coverage),
        "ties": [key for key in distances if key not in rivals],
        "witness": witness, "max_states": max_states, "truncated": witness is None,
    }


def distinguish(target: str, questions: Sequence[str], *, projection: str = "closure",
                max_size: int = 3, max_checks: int = 10000) -> dict:
    """Compare one document with every other registered fragment in isolation.

    Supply a nonempty sequence of explicit formulas. Each atom counts once,
    in first occurrence order, since reversing its sign just permutes verdicts.
    Compare both signs using closure, direct grants ("direct"), closure
    minus direct grants ("additional") or enabled rule heads ("enabled").
    Ties agree on every supplied atom.
    The nearest separable documents minimize the positive number of differing
    verdicts. With only ties, distance is None and the empty set suffices.

    Search by increasing size through max_size (nonnegative), checking at
    most max_checks (positive) subsets of informative questions including
    the empty set. If truncated, minimum_sets may omit equally small answers
    or be empty because no cover was reached. Ties and distances are exact.

    >>> from casaubon.compare import distinguish
    >>> result = distinguish("431", ["!originates(mary,divine)"], max_size=1)
    >>> result["ties"], result["minimum_sets"], result["truncated"]
    ([], [['originates(mary,divine)']], False)
    """
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("max_checks must be a positive integer.")
    return _distinguish(target, DOCS, questions, projection, max_size, max_checks)


def distinguish_documents(target: str, documents: Sequence[str], questions: Sequence[str],
                           *, projection: str = "closure", max_size: int = 3,
                           max_checks: int = 10000, include_verdicts: bool = False,
                           first_only: bool = False) -> dict:
    """Find minimum question sets separating a target from all separable rivals.

    Each document stands alone. Give nonempty sequences of registered keys
    and explicit formulas. Ignore the target and repeated keys in documents.
    Both signs of an atom give the same distinctions, so results use unsigned
    atoms in first occurrence order. Ties agree on every supplied question.

    Each verdict observes both signs in closure, grants ("direct"), closure
    minus grants ("additional"), or heads of rules whose premises hold in
    closure ("enabled"), even when granted directly. OPEN is relative to
    that view. Distances and nearest rivals follow distinguish.

    checked counts subsets of informative atoms, starting with the empty
    set. max_size bounds cardinality and max_checks bounds subset checks,
    excluding verdict computation. By default, if either limit prevents finishing the
    first successful size, ties remain exact but minimum is None and
    minimum_sets is empty. With max_checks=0 even the empty set goes
    unchecked. When all rivals tie, one check establishes a minimum of zero.

    With first_only=True the search finishes at the first cover in input
    combination order. All smaller sizes have already failed, so minimum
    is exact and truncated is False even if other minima remain untested.
    In this mode minimum_sets contains just that witness on success.

    With include_verdicts=True, verdicts maps the target and then each
    distinct rival in selection order to its answers in questions order.
    These rows remain complete on truncation and cost one entry per key
    and unsigned question. For a negative query, exchange supported and
    opposed in the unsigned answer. Both and open stay unchanged.

    >>> from casaubon.compare import distinguish_documents
    >>> result = distinguish_documents("Leo28", ["Cyril12", "553"],
    ...                                ["crucified(word,human)", "theotokos(mary)"])
    >>> result["ties"], result["minimum_sets"], result["truncated"]
    (['Cyril12'], [['theotokos(mary)']], False)
    >>> result = distinguish_documents("451", ["553"], ["!suffered(word,divine)"],
    ...                                include_verdicts=True, max_size=1, max_checks=2)
    >>> result["questions"], result["verdicts"]
    (['suffered(word,divine)'], {'451': ['opposed'], '553': ['open']})
    >>> result = distinguish_documents("451", ["553", "Vincent14"], ["divided"],
    ...                                max_checks=0)
    >>> result["ties"], result["checked"], result["truncated"], result["minimum"]
    (['553'], 0, True, None)
    >>> from casaubon.registry import DOCS
    >>> result = distinguish_documents("Vincent14", list(DOCS),
    ...                                ["!fusion", "divided", "changed"],
    ...                                first_only=True, max_checks=5)
    >>> result["ties"], result["minimum_sets"], result["checked"]
    ([], [['fusion', 'divided']], 5)
    """
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    verdicts = {} if include_verdicts else None
    result = _distinguish(target, _selected_documents(documents), questions, projection,
                          max_size, max_checks, verdicts=verdicts, first_only=first_only)
    if verdicts is not None:
        result["verdicts"] = verdicts
    if result["truncated"]:
        result["minimum_sets"] = []
        result["minimum"] = None
    else:
        result["minimum"] = len(result["minimum_sets"][0])
    return result


def _distinguish(target, documents, questions, projection, max_size, max_checks, *,
                 verdicts=None, first_only=False):
    if type(max_size) is not int or max_size < 0:
        raise ValueError("max_size must be a nonnegative integer.")
    coverage, distances = _separations(target, documents, questions, projection, verdicts=verdicts)
    rivals = {key for key, count in distances.items() if count}
    distance = min((distances[key] for key in rivals), default=None)
    minima, checked, truncated = _minimum_sets(coverage, rivals, max_size, max_checks,
                                               first_only=first_only)
    return {
        "target": target, "projection": projection, "questions": list(coverage),
        "ties": [key for key, count in distances.items() if not count],
        "nearest": [key for key, count in distances.items() if count == distance],
        "distance": distance, "minimum_sets": minima,
        "max_size": max_size, "max_checks": max_checks,
        "checked": checked, "truncated": truncated,
    }


def _matrix_report(result):
    docs = result["documents"]
    claim_width = max(len("Claim"), max(len(row["claim"]) for row in result["rows"]))
    widths = [max(len(key), len("SUPPORTED")) for key in docs]

    def line(claim, cells, pooled):
        columns = [cell.ljust(width) for cell, width in zip(cells, widths)]
        return "  ".join([claim.ljust(claim_width), *columns, pooled])

    yield line("Claim", docs, "POOLED")
    for row in result["rows"]:
        yield line(row["claim"], map(str.upper, row["statuses"]), row["pooled"].upper())


def _report(result):
    docs = result["documents"]
    yield f"Left = {', '.join(docs['left'])}    Right = {', '.join(docs['right'])}"
    if answer := result["query"]:
        yield f"Query  {answer['claim']}"
        for name in ("left", "right", "pooled"):
            yield f"  {name:<7} {answer[name].upper()}"

    for field, label, sides in (
        ("common", "Common", ("left", "right")),
        ("left_only", "Left only", ("left",)),
        ("right_only", "Right only", ("right",)),
        ("new", "New after pooling", ("pooled",)),
    ):
        yield f"\n{label} ({len(result[field])})"
        for claim in result[field]:
            yield f"  {claim}"
            for side in sides:
                proof = result[side][claim]
                yield f"    {side}  ←  {proof['origin']}"
                if proof["premises"]:
                    yield "      from " + " and ".join(proof["premises"])

    yield f"\nConflicts in pooled closure ({len(result['conflicts'])})"
    for pair in result["conflicts"]:
        for claim in pair:
            yield f"  {claim}  ←  {result['pooled'][claim]['origin']}"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python3 -m casaubon.compare", description=__doc__)
    parser.add_argument("left", metavar="LEFT", nargs="?", help="left document key")
    parser.add_argument("right", metavar="RIGHT", nargs="?", help="right document key")
    parser.add_argument("query", metavar="QUERY", nargs="?", help="signed formula, e.g. '!created(word)'")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--matrix", metavar="DOC", nargs="+", action="extend",
                      help="compare these document keys separately and pooled")
    mode.add_argument("--proof-diff", action="store_true",
                      help="show direct versus derived support for shared signs, limited to QUERY if given")
    parser.add_argument("--claim", action="append", help="signed matrix row (repeatable)")
    parser.add_argument("--json", action="store_true", help="print the structured comparison")
    args = parser.parse_args(argv)
    try:
        if args.matrix:
            if args.left is not None or not args.claim:
                parser.error("--matrix requires --claim and no positional arguments")
            result = matrix(args.matrix, args.claim)
            report = _matrix_report
        else:
            if args.claim or args.right is None:
                parser.error("give LEFT RIGHT [QUERY] or --matrix DOC ... --claim CLAIM")
            operation = proof_diff if args.proof_diff else compare
            result = operation(args.left, args.right, args.query)
            report = _proof_report if args.proof_diff else _report
    except ValueError as error:
        if args.matrix and isinstance(error, SortError):
            parser.error(error.diagnostic())
        parser.error(str(error))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        print("\n".join(report(result)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
