"""Find inclusion-minimal document sets for each sign of a typed query."""
import argparse
from collections.abc import Mapping
from heapq import merge
from itertools import combinations, groupby
import json
import sys

from . import catalog, coverage
from .corpus import DOCS, RULES
from .dialogue import flip, status, typed
from .provenance import build_graph, minimal_requirements
from .rulecheck import dependencies, validate_rules
from .sensitivity import _required_rules, _selection
from .theory import audit, closure, minimal


def single_grant_comparisons(grants, partners, rules=RULES):
    """Withdraw each direct grant in turn, holding partner grants fixed.

    partners maps keys to iterables of signed grants. The baseline maps
    every key to the intersection of separate closures (separate) and
    the closure of common grants (common). Each withdrawals entry gives
    recoverability, the focal closure loss (lost), and maps only affected
    keys to lost signs for each comparison. Sum their lengths to count
    signed incidences, or count keys to count affected partners.
    """
    validate_rules(rules)
    grants = frozenset(grants)
    partners = {key: frozenset(row) for key, row in partners.items()}
    full = closure(grants, rules)
    separate = {k: full & closure(row, rules) for k, row in partners.items()}
    shared = {k: grants & row for k, row in partners.items()}
    common = {k: closure(row, rules) for k, row in shared.items()}
    withdrawals = {}
    for grant in sorted(grants):
        lost = full - closure(grants - {grant}, rules)
        # A redundant grant can still be indispensable after intersection.
        common_losses = {}
        for key, row in shared.items():
            if grant in row:
                missing = common[key] - closure(row - {grant}, rules)
                if missing:
                    common_losses[key] = missing
        withdrawals[grant] = dict(
            recoverable=grant not in lost, lost=lost,
            separate={k: signs & lost for k, signs in separate.items()
                      if not signs.isdisjoint(lost)},
            common=common_losses,
        )
    return dict(separate=separate, common=common, withdrawals=withdrawals)


def _unguarded_routes(documents, rules):
    """Snapshot grants once and group audit witnesses in prerequisite order."""
    order = validate_rules(rules)
    grants = {key: frozenset(row) for key, row in documents.items()}
    failures = {}
    for name, test in audit(grants, rules).items():
        if not test.guards:
            failures.setdefault(rules[name].conclusion, {})[name] = test.counterexample
    return grants, {p: failures[p] for p in order if p in failures}


def _supplier_witness(label, pool, rows, rules):
    witnesses = tuple(next(d for d in pool if p in rows[d])
                      for p in rules[label].premises)
    return label, pool, witnesses


def first_supplier_failure(documents, rules=RULES):
    """Return (rule label, inclusion-minimal pool, key per premise) or None.

    Supply a mapping of keys to grants and the entire acyclic program.
    Choose the first failing head in validate_rules order. Try rule labels
    lexically, suppliers in document order and deletions in witness order.
    A shorter proof can change the final label. Signs are opaque as in audit.
    """
    grants, failures = _unguarded_routes(documents, rules)
    if not failures:
        return None
    routes = next(iter(failures.values()))
    labels = sorted(routes)
    pool = routes[labels[0]]
    rows = {key: closure(grants[key], rules) for key in pool}

    def last_step(keys):
        # All earlier heads are guarded, so each provable premise has
        # a singleton supplier. No key here can prove the head alone.
        known = frozenset().union(*(rows[key] for key in keys))
        return next((name for name in labels
                     if known.issuperset(rules[name].premises)), None)

    for key in pool:
        smaller = tuple(d for d in pool if d != key)
        if last_step(smaller) is not None:
            pool = smaller
    return _supplier_witness(last_step(pool), pool, rows, rules)


def minimum_supplier_failures(documents, rules=RULES):
    """Return all smallest pools at first_supplier_failure's head, or ().

    Emit one (label, pool, key per premise) per enabled final rule per pool.
    Pools follow document order, labels lexical order. The first supplier
    in the pool witnesses each premise. Searching covers can be exponential.
    """
    grants, failures = _unguarded_routes(documents, rules)
    if not failures:
        return ()
    head = next(iter(failures))
    return _minimum_covers(grants, rules, {head: failures[head]})


def global_minimum_supplier_failures(documents, rules=RULES):
    """Return all smallest failing pools across heads of an acyclic program.

    Use minimum_supplier_failures' tuple format, grouped by prerequisite
    order. Report every rule with individual suppliers for all premises
    and none for its head. Later pooled consequences may lack such a rule,
    but the earliest new sign in each failing pool always has one.
    Return () for additive inputs. Cover search can be exponential.
    """
    grants, failures = _unguarded_routes(documents, rules)
    return _minimum_covers(grants, rules, failures) if failures else ()


def _minimum_covers(grants, rules, failures):
    rows = {key: closure(facts, rules) for key, facts in grants.items()}
    candidates = []
    for head, routes in failures.items():
        needed = {p for name in routes for p in rules[name].premises}
        eligible = tuple(key for key, row in rows.items()
                         if head not in row and not needed.isdisjoint(row))
        candidates.append((eligible, sorted(routes)))

    # Each audit pool is already a cover. Finish the whole first successful
    # size so that neither the document order nor the first route hides ties.
    bound = min(len(pool) for routes in failures.values() for pool in routes.values())
    for size in range(1, bound + 1):
        results = []
        for eligible, labels in candidates:
            for pool in combinations(eligible, size):
                known = frozenset().union(*(rows[key] for key in pool))
                for label in labels:
                    if known.issuperset(rules[label].premises):
                        results.append(_supplier_witness(label, pool, rows, rules))
        if results:
            return tuple(results)
    raise AssertionError("audit witness did not cover its rule")


def _excerpt_index(pool):
    inventory = coverage.audit({key: DOCS[key] for key in pool}, catalog.load())
    return {(doc["key"], row["grant"]): row["excerpts"]
            for doc in inventory["documents"] for row in doc["grants"]}


def _subgraph(graph, roots):
    """Keep every enabled alternative below the roots, premises first."""
    needed = set(roots)
    for claim in reversed(graph):
        if claim in needed:
            for step in graph[claim]:
                needed.update(step.get("premises", ()))
    return {claim: graph[claim] for claim in graph if claim in needed}


def minimal_withdrawals(query, *, docs, rules=(), unit="passage", local=None,
                        max_requirements=4096, max_combinations=4096):
    """Find minimal joint evidence and rule withdrawals for each baseline sign.

    Local grants and unlisted rules stay fixed. Each family contains sorted
    (evidence, rules) pairs as in minimal_requirements. None means the sign
    was absent, () means it cannot be lost. On either budget cutoff the
    entire families field is None. Both limits are shared across signs.
    """
    return _withdrawals(query, docs, rules, unit, local, max_requirements, max_combinations)


def distinguishing_withdrawals(query, *, docs, omit, rules=(), unit="passage", local=None,
                               max_requirements=4096, max_combinations=4096):
    """Find minimal shared losses exposing one omitted (document, signed claim).

    Compare each sign separately, holding local grants and unlisted rules fixed.
    A completed family is empty for agreement throughout, or contains just
    ((), ()) for a baseline difference. Both presentations share the requirement
    budget. As in minimal_withdrawals, either cutoff leaves families=None.
    """
    return _withdrawals(query, docs, rules, unit, local, max_requirements, max_combinations,
                        accounts=((), (omit,)), single=True)


def compare_withdrawals(query, *, docs, left_omit=(), right_omit=(), rules=(), unit="passage",
                        local=None, preserve=(), absent=(), max_requirements=4096, max_combinations=4096):
    """Compare two collections of omitted (document, signed claim) grants.

    families maps left_only and right_only to signed families of minimal
    shared withdrawals. The named side alone retains a proof of that sign.
    Each signed claim in preserve must still have a proof on both sides.
    Each signed claim in absent must lack a proof on both sides.
    These constraints leave the opposite sign free unless separately listed.
    Both budgets span both accounts, signs and directions. Either cutoff
    suppresses all families. Local grants and unlisted rules stay fixed.
    """
    return _withdrawals(query, docs, rules, unit, local, max_requirements, max_combinations,
                        accounts=(left_omit, right_omit), preserve=_signed_claims(preserve),
                        absent=_signed_claims(absent))


def _signed_claims(values):
    if isinstance(values, str):
        raise ValueError("Expected a collection of signed claims.")
    try:
        claims = iter(values)
    except TypeError as error:
        raise ValueError("Expected a collection of signed claims.") from error
    return tuple(sorted({typed(p) for p in claims}))


def compare_grant(omit, *, extra_grants=()):
    """Compare agreement before and after omitting (document, signed grant).

    Each measure maps every other document to a pair of signed sets
    (before, after), including empty and unchanged agreements. Conclusions
    intersect independent closures. Grounds close only the shared grants.
    Neither pools the documents. Hold extra_grants fixed in both versions
    of the edited document only. Partners and registered rules stay fixed.
    """
    (key, sign), = _omissions((omit,), DOCS)
    extra = frozenset(_signed_claims(extra_grants))
    registered = frozenset(DOCS[key].claims)
    full = registered | extra
    reduced = (registered - {sign}) | extra
    return _compare_grants(key, full, reduced)[1]


def _compare_grants(key, full, reduced, *, partner_grants=None):
    """Return local losses, agreement pairs and lost direct common grants."""
    before, after = closure(full), closure(reduced)
    conclusions, grounds, direct = {}, {}, {}
    replacements = {}
    if partner_grants is not None:
        if not isinstance(partner_grants, Mapping):
            raise ValueError("Expected a mapping of partner keys to grant sets.")
        for partner, grants in partner_grants.items():
            if partner == key or partner not in DOCS:
                raise ValueError(f"Expected a different registered partner, got {partner!r}.")
            replacements[partner] = frozenset(_signed_claims(grants))
    for partner, doc in DOCS.items():
        if partner == key:
            continue
        other = replacements[partner] if partner in replacements else frozenset(doc.claims)
        known = closure(other)
        conclusions[partner] = (before & known, after & known)
        shared = full & other
        common = closure(shared)
        if lost := shared - reduced:
            direct[partner] = lost
        grounds[partner] = (common, closure(reduced & other) if lost else common)
    return before - after, {"conclusions": conclusions, "grounds": grounds}, direct


def grant_losses(omit, *, partner_grants=None):
    """Omit one registered (document, signed grant) without pooling.

    partner_grants maps other document keys to complete replacement grant
    sets held fixed on both sides. Unlisted partners keep their grants.
    local lists lost signs in the edited document's closure. For changed
    partners only, conclusions reports lost agreement between independent
    closures, direct reports lost common premises, and grounds reports
    lost consequences of the common premises (including premises themselves).
    """
    (key, sign), = _omissions((omit,), DOCS)
    full = frozenset(DOCS[key].claims)
    local, pairs, direct = _compare_grants(key, full, full - {sign},
                                           partner_grants=partner_grants)
    return {"local": local, "direct": direct, **_losses(pairs)}


def agreement_losses(omit):
    """Keep only changed partners and their lost signs from compare_grant."""
    return _losses(compare_grant(omit))


def _losses(comparisons):
    return {
        measure: {key: before - after for key, (before, after) in pairs.items()
                  if before != after}
        for measure, pairs in comparisons.items()
    }


def trial_grant_losses(key, sign, *, grants):
    """Withdraw one direct sign from a complete trial record for key.

    The supplied grants replace the document's premises for this call only.
    An empty local loss means the remaining grants still derive the sign.
    As in agreement_losses, conclusions and grounds map changed partners
    to lost signs. All other documents retain their registered premises.
    """
    if key not in DOCS:
        raise ValueError(f"Unknown document {key!r}.")
    full = frozenset(_signed_claims(grants))
    sign = typed(sign)
    if sign not in full:
        raise ValueError("Omit a direct grant of the trial record.")
    local, pairs, _ = _compare_grants(key, full, full - {sign})
    return {"local": local, **_losses(pairs)}


def _omissions(values, pool):
    if isinstance(values, str):
        raise ValueError("Expected a collection of direct grants.")
    try:
        grants = iter(values)
    except TypeError as error:
        raise ValueError("Expected a collection of direct grants.") from error
    result = set()
    for grant in grants:
        if not isinstance(grant, tuple) or len(grant) != 2 or not all(isinstance(x, str) for x in grant):
            raise ValueError("Expected omit=(document, signed claim).")
        doc, claim = grant
        if doc not in pool or claim not in DOCS[doc].claims:
            raise ValueError("Omit a direct grant of a selected document.")
        result.add(grant)
    return tuple(sorted(result))


def _withdrawals(query, docs, rules, unit, local, max_requirements, max_combinations,
                 *, accounts=None, single=False, preserve=(), absent=()):
    for name, limit in (("max_requirements", max_requirements),
                        ("max_combinations", max_combinations)):
        if type(limit) is not int or limit < 0:
            raise ValueError(f"{name} must be a nonnegative integer.")
    query = typed(query)
    signs = (query, flip(query))
    pool = _selection(docs, DOCS, "document")
    labels = _selection(rules, RULES, "rule")
    report = dict(query=query, documents=pool, rules=labels, unit=unit,
                  max_requirements=max_requirements, requirement_checks=0,
                  max_combinations=max_combinations, combination_checks=0,
                  truncated=True, families=None)
    records = ((),)
    if accounts is not None:
        left, right = (_omissions(values, pool) for values in accounts)
        records = (left, right)
        if single:
            report["omit"] = right[0]
        else:
            report.update(left_omit=left, right_omit=right)

    if preserve:
        report["preserve"] = preserve
    if absent:
        report["absent"] = absent
    roots = tuple(dict.fromkeys(signs + preserve + absent))
    graph = _subgraph(build_graph(pool, local=local), roots)
    # Filter direct steps before minimization. A different proof from the
    # same passage may otherwise have been absorbed. Empty alternatives
    # propagate through premise products, leaving local steps intact.
    exclusions = [frozenset((d, p) for d, p in record if p in graph) for record in records]
    results = {}
    for excluded in exclusions:
        if excluded in results:
            continue
        filtered = graph
        if excluded:
            filtered = {p: [step for step in steps if (step.get("document"), p) not in excluded]
                        for p, steps in graph.items()}
        remaining = max_requirements - report["requirement_checks"]
        result = minimal_requirements(dict(graph=filtered, signs=roots), unit=unit,
                                      rules=labels, max_checks=remaining)
        report["requirement_checks"] += result["checked"]
        if result["truncated"]:
            return report
        results[excluded] = result["families"]

    if accounts is None:
        directions = [(None, results[exclusions[0]], None)]
    else:
        first, second = (results[key] for key in exclusions)
        directions = [("left_only", second, first)]
        if not single:
            directions.append(("right_only", first, second))

    protected = tuple(account[p] for account in results.values() for p in preserve)
    forbidden = tuple(route for account in results.values() for p in absent for route in account[p])
    unavailable = any(not proofs for proofs in protected)
    families = {}
    for direction, losing, winning in directions:
        signed = {}
        for sign in signs:
            routes = losing[sign]
            if winning is None and not routes:
                signed[sign] = None
            elif unavailable or (winning is not None and _implies(winning[sign], routes)):
                signed[sign] = ()
            else:
                survivors = () if winning is None else (winning[sign],) + protected
                # Restoring inputs can revive a forbidden proof. Hit all such
                # routes together with the losing side's before testing survivors.
                if forbidden:
                    routes = dict.fromkeys(routes + forbidden)
                if (protected or forbidden) and _forces_route(survivors, routes):
                    signed[sign] = ()
                else:
                    signed[sign] = _cut_family(routes, survivors, report)
                if signed[sign] is None:
                    return report
        if direction is None or single:
            families = signed
        else:
            families[direction] = signed
    report.update(truncated=False, families=families)
    return report


def _implies(winning, losing):
    """Does every way of keeping the winning sign also keep the losing sign?"""
    if winning == losing or not winning:
        return True
    # Evidence pairs and rule labels are disjoint. Any cut hitting a
    # contained losing requirement also hits the winning requirement.
    targets = [frozenset(e + r) for e, r in losing]
    for evidence, permissions in winning:
        kept = frozenset(evidence + permissions)
        if not any(target <= kept for target in targets):
            return False
    return True


def _forces_route(survivors, routes):
    """Do the nonempty survivor families jointly force a route we must cut?"""
    mandatory = set()
    for proofs in survivors:
        alternatives = iter(proofs)
        evidence, permissions = next(alternatives)
        common = set(evidence + permissions)
        for evidence, permissions in alternatives:
            common.intersection_update(evidence + permissions)
            if not common:
                break
        mandatory.update(common)
    return any(mandatory.issuperset(e + r) for e, r in routes)


def _cut_family(routes, survivors, report):
    cuts = {frozenset()}
    for evidence, permissions in routes:
        # Hit every route. Evidence pairs and rule strings are disjoint.
        # An empty requirement defeats every candidate withdrawal.
        choices = evidence + permissions
        cost = len(cuts) * len(choices)
        if report["combination_checks"] + cost > report["max_combinations"]:
            return None
        report["combination_checks"] += cost
        cuts = minimal(cut | {key} for cut in cuts for key in choices)
    # Restoring inputs outside a minimal cut preserves every required proof.
    for proofs in survivors:
        cuts = [cut for cut in cuts if any(cut.isdisjoint(e + r) for e, r in proofs)]
    pairs = ((tuple(sorted(x for x in cut if isinstance(x, tuple))),
              tuple(sorted(x for x in cut if isinstance(x, str)))) for cut in cuts)
    return tuple(sorted(pairs, key=lambda pair: (len(pair[0]) + len(pair[1]), pair)))


def _routes(graph, root, links=None):
    routes = _subgraph(graph, (root,))
    if links is not None:
        for claim, steps in routes.items():
            routes[claim] = [
                dict(step, excerpts=links[step["document"], claim]) if "document" in step else step
                for step in steps
            ]
    return routes


def _covers_heads(suppliers, omitted=None):
    """Each rule needs one premise whose every supplier also proves its head."""
    for name, rule in RULES.items():
        if name == omitted:
            continue
        heads = suppliers.get(rule.conclusion, set())
        if not any(suppliers.get(p, set()) <= heads for p in rule.premises):
            return False
    return True


def _remaining_suppliers(trials, sign):
    """A larger minimum can use only partial suppliers of this sign."""
    groups = [index.get(sign, set()) for index in trials.values()]
    if not all(groups):
        return []
    return sorted(set.union(*groups) - set.intersection(*groups))


def _passage_survivors(graph, withdrawals):
    """Keep claims proved without any indispensable passage in every trial."""
    survivors = set(graph)
    for omitted in [None, *withdrawals]:
        required = {}
        for claim, steps in graph.items():
            routes = []
            for step in steps:
                if "document" in step:
                    routes.append({(step["document"], step["locator"])})
                elif step["rule"] != omitted and all(p in required for p in step["premises"]):
                    # A loss defeating any premise defeats this last step.
                    routes.append(set().union(*(required[p] for p in step["premises"])))
            if routes:
                # Only a loss defeating every alternative defeats the claim.
                required[claim] = set.intersection(*routes)
        survivors.intersection_update(p for p, passages in required.items() if not passages)
    return survivors


def _trial_unions(routes, withdrawals, report):
    """Intersect upward-closed trial families, or return None at the limit."""
    losses = sorted({key for evidence, _ in routes for key in evidence})
    current = {frozenset()}
    for omitted in [None, *withdrawals]:
        for lost in [None, *losses]:
            # Project only after filtering. A larger document set may
            # supply a premise lost by a smaller one in this trial.
            choices = minimal(frozenset(doc for doc, _ in evidence)
                              for evidence, rules in routes
                              if lost not in evidence and omitted not in rules)
            if not choices:
                return frozenset()
            cost = len(current) * len(choices)
            if report["union_checks"] + cost > report["max_unions"]:
                return None
            report["union_checks"] += cost
            current = minimal(a | b for a in current for b in choices)
    return current


def _from_requirements(report, pool, withdrawals, links, max_requirements, max_unions, *, unit):
    """Build the full graph once and reuse it if the pool is itself minimal."""
    supports = report["supports"]
    pool = tuple(pool)
    graph = build_graph(pool)
    result = minimal_requirements(dict(graph=_subgraph(graph, supports), signs=supports),
                                  rules=withdrawals, unit=unit, max_checks=max_requirements)
    if unit == "passage":
        report["passage_requirements"] = True
    report.update(checked=1, truncated=True,
                  max_requirements=max_requirements, requirement_checks=result["checked"],
                  max_unions=max_unions, union_checks=0)
    if result["truncated"]:
        return report

    targets = {}
    for sign, routes in result["families"].items():
        minima = _trial_unions(routes, withdrawals, report)
        if minima is None:
            return report
        for members in minima:
            targets.setdefault(tuple(sorted(members)), []).append(sign)

    for subset in sorted(targets, key=lambda keys: (len(keys), keys)):
        if subset == pool:
            evidence = graph
        else:
            if report["checked"] == report["max_checks"]:
                return report
            evidence = build_graph(subset)
            report["checked"] += 1
        for sign in targets[subset]:
            supports[sign].append(dict(documents=list(subset), graph=_routes(evidence, sign, links)))
    report["truncated"] = False
    report["full_status"] = status({sign for sign, rows in supports.items() if rows}, report["query"])
    return report


def analyze(query, *, docs, max_checks, excerpts=False, relevant_only=False,
            supplier_inclusion=False, survive_rules=(), trial_inclusion=False,
            survive_passage_loss=False, passage_requirements=False, survive_grant_loss=False,
            max_requirements=4096, max_unions=4096):
    """Return JSON-ready supports, optionally linking direct grants to catalog excerpts.

    All switches require booleans. With relevant_only, search
    documents granting either sign or any of their recursive premises.
    With supplier_inclusion, try to certify completeness before checking pairs.
    Nonempty survive_rules disables that shortcut and requires each sign
    to survive every named rule's individual omission. With trial_inclusion,
    audit each such trial separately to bound larger minima. With
    survive_passage_loss, also require survival of any one (document, locator)
    loss at baseline and in each omission trial. Alternatively, survive_grant_loss
    tests one (document, signed claim) loss under the same rule settings.
    Both loss modes disable the supplier shortcuts. The certified
    field records completion by the selected audit. Graphs retain all
    baseline proofs. The full verdict uses only the surviving signs.
    Grant loss always uses the full graph under separate seed/product and
    trial union limits. For passage loss, passage_requirements selects this method.
    Each graph build costs one check, including the full graph in this mode.
    """
    if type(max_checks) is not int or max_checks < 1:
        raise ValueError("Give a positive integer for --max-checks.")
    if type(relevant_only) is not bool:
        raise ValueError("relevant_only must be a boolean.")
    if type(excerpts) is not bool:
        raise ValueError("excerpts must be a boolean.")
    if type(supplier_inclusion) is not bool:
        raise ValueError("supplier_inclusion must be a boolean.")
    if type(trial_inclusion) is not bool:
        raise ValueError("trial_inclusion must be a boolean.")
    if type(survive_passage_loss) is not bool:
        raise ValueError("survive_passage_loss must be a boolean.")
    if type(survive_grant_loss) is not bool:
        raise ValueError("survive_grant_loss must be a boolean.")
    if survive_grant_loss and survive_passage_loss:
        raise ValueError("Choose only one of survive_grant_loss and survive_passage_loss.")
    if type(passage_requirements) is not bool:
        raise ValueError("passage_requirements must be a boolean.")
    for name, limit in (("max_requirements", max_requirements), ("max_unions", max_unions)):
        if type(limit) is not int or limit < 0:
            raise ValueError(f"{name} must be a nonnegative integer.")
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
    if survive_passage_loss:
        report["survive_passage_loss"] = True
    if survive_grant_loss:
        report["survive_grant_loss"] = True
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
    trials = candidates = None
    if supplier_inclusion or (trial_inclusion and withdrawals):
        report["certified"] = False
        # Index only if we can visit every singleton and have pairs to skip.
        if (not survive_passage_loss and not survive_grant_loss and (not withdrawals or trial_inclusion)
                and 2 <= len(pool) < max_checks):
            trials = {key: {} for key in withdrawals or [None]}
    if survive_grant_loss or (survive_passage_loss and passage_requirements):
        return _from_requirements(report, pool, withdrawals, links, max_requirements, max_unions,
                                  unit="grant" if survive_grant_loss else "passage")
    for size in range(len(pool) + 1):
        # Test before charging for the first pair, even at the exact limit.
        if size == 2 and trials is not None:
            if all(_covers_heads(index, key) for key, index in trials.items()):
                candidates = [_remaining_suppliers(trials, sign) for sign in supports]
            trials = None
        if candidates is None:
            subsets = combinations(pool, size)
        else:
            # Every member needs a distinct trial where it alone supplies
            # the sign. Merge the two sorted streams to build shared sets once.
            if size > len(withdrawals):
                break
            streams = (combinations(keys, size) for keys in candidates)
            subsets = (subset for subset, _ in groupby(merge(*streams)))
        for subset in subsets:
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            graph = build_graph(subset)
            report["checked"] += 1
            required = None
            if size == 0 and graph:
                trials = None
            if size == 1 and trials is not None:
                if withdrawals:
                    required = _required_rules(graph)
                for key, index in trials.items():
                    for claim in graph:
                        if required is None or key not in required[claim]:
                            index.setdefault(claim, set()).add(subset[0])
            members = frozenset(subset)
            survivors = None
            for sign, rows in supports.items():
                # Every successful proper subset contains a minimum
                # already visited for this same sign.
                if sign not in graph or any(s <= members for s in minima[sign]):
                    continue
                if survive_passage_loss:
                    if survivors is None:
                        survivors = _passage_survivors(graph, withdrawals)
                    if sign not in survivors:
                        continue
                elif withdrawals:
                    if required is None:
                        required = _required_rules(graph)
                    if not required[sign].isdisjoint(withdrawals):
                        continue
                minima[sign].append(members)
                rows.append(dict(documents=list(subset), graph=_routes(graph, sign, links)))
    if candidates is not None:
        report["certified"] = True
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
