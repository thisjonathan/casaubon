"""Audit catalog links to direct signed grants in registry order."""

import argparse
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations


def _summary(rows):
    sizes = [row["count"] for row in rows]
    zero = sizes.count(0)
    one = sizes.count(1)
    return {
        "grants": len(sizes),
        "covered": len(sizes) - zero,
        "zero": zero,
        "one": one,
        "multiple": len(sizes) - zero - one,
    }


def audit(documents, passages, *, include_empty_grants=False):
    """Join validated catalog entries to registry grants without taking closure.

    Use audit(documents, passages, include_empty_grants=True)["empty_grants"]
    for document-linked excerpts listing no direct grants, in catalog order.
    These entries contribute only to the excerpt total. No links are inferred.
    """
    links = defaultdict(list)
    catalog_only = []
    empty_grants = []
    for passage in passages:
        ref = dict(id=passage.id, language=passage.language,
                   work=passage.work, locator=passage.locator)
        if passage.document is None:
            catalog_only.append(ref)
        elif include_empty_grants and not passage.grants:
            empty_grants.append(dict(document=passage.document, **ref))
        for grant in passage.grants:
            links[passage.document, grant].append(ref)

    inventory = []
    for key, doc in documents.items():
        rows = []
        for grant, locator in doc.claims.items():
            excerpts = links[key, grant]
            rows.append(dict(locator=locator, grant=grant, count=len(excerpts), excerpts=excerpts))
        inventory.append(dict(key=key, title=doc.title, case=doc.case,
                              totals=_summary(rows), grants=rows))

    totals = _summary(row for doc in inventory for row in doc["grants"])
    totals.update(documents=len(inventory), excerpts=len(passages), catalog_only=len(catalog_only))
    report = dict(totals=totals, documents=inventory, catalog_only=catalog_only)
    if include_empty_grants:
        report["empty_grants"] = empty_grants
    return report


def _signed_readings():
    from .dialogue import PHRASES
    from .language import parse_phrase

    for phrase in PHRASES:
        for text in (phrase, "!" + phrase):
            for sense, claim in parse_phrase(text).readings.items():
                yield text, sense, str(claim)


def _inferences(known, grants, assumptions):
    return {
        sign: dict(rule=known[sign].origin.partition(" · ")[0],
                   premises=[p.claim for p in known[sign].premises])
        for sign in sorted(known.keys() - grants.keys() - assumptions.keys())
    }


def _ground_counts(linked, full, total):
    from . import dialogue

    # Every linked sign also follows in full. Outside these pairs both
    # contexts therefore leave the question open.
    questions = full.keys() | {dialogue.flip(p) for p in full}
    counts = Counter((dialogue.status(linked, p), dialogue.status(full, p)) for p in questions)
    if len(questions) < total:
        counts["open", "open"] = total - len(questions)
    return [dict(linked=a, full=b, count=n) for (a, b), n in sorted(counts.items())]


def compare_closures(documents, passages, *, include_readings=False, hypothetical=(),
                     include_inferences=False, include_reading_gaps=False,
                     include_excerpts=False, include_ground_counts=False, question=None):
    """Compare each document with the union of its explicitly linked grants.

    >>> from casaubon import catalog, registry
    >>> rows = compare_closures(registry.DOCS, catalog.load())
    >>> rows["Arius"]["linked_grants"]
    ['beforeages(word)', 'priorabsence(word)']
    >>> rows["Arius"]["lost"]
    ['begotten(word,father)']
    >>> trial = compare_closures({"325": registry.DOCS["325"]}, catalog.load(),
    ...                          include_readings=True, hypothetical=("born(word,mary,human)",))
    >>> trial["325"]["changed"]["theotokos(mary)"]
    {'full': 'supported', 'linked': 'open'}
    >>> len(trial["325"]["readings"])
    32

    Does the excerpt on divine suffering also establish Mary's title?
    The wider mapping of Nestorius's reply grants Christotokos, while
    the excerpt supplies only the denial of divine suffering.

    >>> from casaubon import catalog, coverage, registry
    >>> replies = coverage.compare_closures(
    ...     registry.DOCS, catalog.load(), question="christotokos(mary)")
    >>> replies["Nestorius"]["question"]
    {'claim': 'christotokos(mary)', 'full': 'supported', 'linked': 'open'}

    question takes one canonical signed literal. Each row reports both
    verdicts even when they agree. Only excerpts linked to the same
    document can supply premises together. OPEN leaves the question
    undecided within that fragment and the registered rules.

    Why does identifying the child with the Word matter on both sides
    when only the full profession yields the title?

    >>> from casaubon import catalog, registry
    >>> from casaubon.coverage import compare_closures
    >>> additions = ("born(child,mary,human)", "sameperson(child,word)")
    >>> row = compare_closures({"325": registry.DOCS["325"]}, catalog.load(),
    ...                        hypothetical=additions, include_inferences=True)["325"]
    >>> row["inferences"]["linked"]["born(word,mary,human)"]
    {'rule': 'birth', 'premises': ['sameperson(child,word)', 'born(child,mary,human)']}
    >>> row["inferences"]["full"]["theotokos(mary)"]
    {'rule': 'title', 'premises': ['born(word,mary,human)', 'god(word)']}
    >>> row["changed"]["theotokos(mary)"]
    {'full': 'supported', 'linked': 'open'}

    Both sides establish the Word's human birth. Only the wider mapping
    of Profession §1 supplies god(word). With include_inferences, each
    side records the first rule and immediate signed premises selected by
    forward closure for each consequence beyond its grants and assumptions.
    A supplied sign has no entry even if a rule could also derive it.
    This trace does not enumerate alternative proofs or certify necessity.

    How much of the letter of 382 can a reader recover from its excerpts?
    The ten missing signs affect twenty questions because each can be
    asked in either direction. The remaining 852 stay open on both sides.

    >>> from casaubon import catalog, coverage, registry
    >>> letter = coverage.compare_closures(
    ...     {"382": registry.DOCS["382"]}, catalog.load(), include_ground_counts=True)["382"]
    >>> len(letter["linked_grants"]), len(letter["lost"]), len(letter["changed"])
    (0, 10, 20)
    >>> [(c["linked"], c["full"], c["count"]) for c in letter["ground_counts"]]
    [('open', 'open', 852), ('open', 'opposed', 10), ('open', 'supported', 10)]

    include_ground_counts groups all signed questions by linked and full
    verdict, in lexical order, omitting zero counts. Each document gets
    two closures under the registered rules and one comparison over both
    signs of every well-typed ground atom (currently 2 × 436), without
    truncation. The 32 signed phrase and sense rows are a separate view
    of these questions. Repeated readings add nothing to ground counts.

    An empty linked closure alone cannot tell us whether any excerpt
    names the document. With include_excerpts, linked_excerpts lists the
    sorted IDs of all entries for that exact key in the supplied catalog.
    An excerpt with several grants appears once, and one with no grants
    still appears. An empty list says nothing about uncataloged evidence.

    >>> from casaubon import catalog, registry
    >>> from casaubon.coverage import compare_closures
    >>> rows = compare_closures(registry.DOCS, catalog.load(),
    ...                         include_excerpts=True, include_readings=True)
    >>> rows["362"]["linked_excerpts"], rows["Tert25"]["linked_excerpts"]
    ([], ['tertullian-unity'])

    Which losses can a reader see by asking about "one hypostasis" or
    "three hypostases"? No excerpt links to the Alexandrian agreement.
    The two phrases expose the rival counts, but neither asks whether
    the Word and Father share an essence.

    >>> gaps = compare_closures({"362": registry.DOCS["362"]}, catalog.load(),
    ...                         include_reading_gaps=True)["362"]
    >>> len(gaps["changed_readings"])
    8
    >>> gaps["unphrased_lost"]
    ['!count(essences,two)', '!count(hypostases,two)', 'sameessence(word,father)']

    changed_readings keeps each signed phrase and sense whose verdict
    differs. unphrased_lost lists lost signs for which no registered
    reading asks the question directly in either orientation. Such a
    sign could still be a premise of a rule affecting another question.
    Both lists are available independently of the full readings list.

    As in audit, passages are validated catalog entries. Each document stands
    alone under the registered rules. linked_grants and uncovered partition
    its direct grants. linked and full include consequences of the linked
    grants and all grants respectively. An uncovered direct grant may still
    follow from linked grants. Only signs missing from the linked closure
    count as lost. An open verdict concerns only the selected fragment.

    The optional readings list keeps both signs of every registered phrase
    and sense, including synonyms and unchanged verdicts. A finite iterable
    of hypothetical canonical signed literals supplements both sides before
    closure. These assumptions are listed separately when present and never
    count as excerpt links. No other contexts or readings are searched.
    """
    from . import dialogue

    if question is not None:
        from .terms import require_canonical

        require_canonical(question)
    assumptions = dict.fromkeys(hypothetical, "hypothetical")
    if include_ground_counts:
        from .terms import GroundAtoms

        total = 2 * sum(GroundAtoms(head, limit=0).total for head in dialogue.PREDS)
    readings = tuple(_signed_readings()) if include_readings or include_reading_gaps else ()
    if include_reading_gaps:
        # _signed_readings includes both orientations of every reading.
        phrased = {claim for _, _, claim in readings}
    if include_excerpts:
        excerpt_ids = defaultdict(list)
        for passage in passages:
            if passage.document in documents:
                excerpt_ids[passage.document].append(passage.id)
    result = {}
    for doc in audit(documents, passages)["documents"]:
        grants = doc["grants"]
        full_grants = {r["grant"]: r["locator"] for r in grants}
        linked_grants = {r["grant"]: r["locator"] for r in grants if r["count"]}
        full = dialogue.close(local=assumptions | full_grants)
        linked = dialogue.close(local=assumptions | linked_grants)
        lost = full.keys() - linked.keys()
        # Linked grants are a subset, so only a lost sign or its opposite
        # can change verdict. A clash can lose both signs at once.
        questions = lost | {dialogue.flip(p) for p in lost}
        row = dict(
            linked_grants=sorted(linked_grants),
            uncovered=sorted(r["grant"] for r in grants if not r["count"]),
            full=sorted(full), linked=sorted(linked), lost=sorted(lost),
            changed={p: dict(full=dialogue.status(full, p), linked=dialogue.status(linked, p))
                     for p in sorted(questions)},
        )
        if question is not None:
            row["question"] = dict(claim=question, full=dialogue.status(full, question),
                                   linked=dialogue.status(linked, question))
        if include_ground_counts:
            row["ground_counts"] = _ground_counts(linked, full, total)
        if include_excerpts:
            row["linked_excerpts"] = sorted(excerpt_ids[doc["key"]])
        if assumptions:
            row["hypothetical"] = sorted(assumptions)
        if include_inferences:
            row["inferences"] = dict(full=_inferences(full, full_grants, assumptions),
                                     linked=_inferences(linked, linked_grants, assumptions))
        if include_readings:
            row["readings"] = [
                dict(phrase=text, sense=sense, claim=claim,
                     full=dialogue.status(full, claim), linked=dialogue.status(linked, claim))
                for text, sense, claim in readings
            ]
        if include_reading_gaps:
            row["changed_readings"] = [
                dict(phrase=text, sense=sense, claim=claim, **row["changed"][claim])
                for text, sense, claim in readings if claim in row["changed"]
            ]
            row["unphrased_lost"] = sorted(lost - phrased)
        result[doc["key"]] = row
    return result


def compare_readings(documents, passages):
    """Which answers depend on evidence beyond a document's linked excerpts?

    >>> from casaubon import catalog, coverage, registry
    >>> rows = coverage.compare_readings({"2014": registry.DOCS["2014"]}, catalog.load())
    >>> [(r["sense"], r["linked"], r["full"], r["missing"])
    ...  for r in rows if r["phrase"] == "one will"]
    [('natural', 'open', 'opposed', ['!count(naturalwills,one)']), ('personal', 'open', 'supported', ['count(personalwills,one)'])]

    Each document stands alone, including those without links. The rows
    follow document order and then registered phrase and sense order.
    Each reading appears once, even when both signs follow. Missing signs
    are conclusions present only in the full closure, claim first and
    opposite second. They need not be direct grants. OPEN concerns only
    the supplied mapping and registered rules. No further contexts or
    possible additions to the catalog are searched.
    """
    from .dialogue import flip

    rows = []
    for key, comparison in compare_closures(documents, passages, include_readings=True).items():
        lost = set(comparison["lost"])
        for reading in comparison["readings"]:
            if reading["phrase"].startswith("!"):
                continue
            claim = reading["claim"]
            missing = [sign for sign in (claim, flip(claim)) if sign in lost]
            rows.append(dict(document=key, **reading, missing=missing))
    return rows


def intersections(documents, passages, *, include_empty_grants=False, include_edition_excerpts=False):
    """Compare direct grants by language and exact bibliography citation.

    With include_edition_excerpts, each shared edition grant maps the pair's
    citation keys to the matching excerpt IDs in catalog order.
    A repeated grant within a passage or a grant without a document raises
    ValueError before the inventory is built.
    """
    for passage in passages:
        if passage.document is None and passage.grants:
            raise ValueError(f"{passage.id}: an unlinked excerpt cannot supply grants")
        seen = set()
        for grant in passage.grants:
            if grant in seen:
                raise ValueError(f"{passage.id}: repeated grant {grant}")
            seen.add(grant)

    report = audit(documents, passages, include_empty_grants=include_empty_grants)
    report["intersections"] = _overlaps(documents, passages, report, include_edition_excerpts)
    return report


def _overlaps(documents, passages, report, include_edition_excerpts=False):
    from . import bibliography

    editions = {}
    by_id = {}
    for citation in bibliography.build(documents, passages)["editions"]:
        key = citation["key"]
        editions[key] = {k: citation[k] for k in ("work", "language", "edition", "url")}
        for excerpt in citation["excerpts"]:
            by_id[excerpt["id"]] = key
    languages = {p.language: {} for p in passages}

    def section(labels, identify, include_ids=False):
        groups = {key: dict(labels[key], covered=0) for key in sorted(labels)}
        pairs = defaultdict(list)
        # Each inventory row already represents one document and signed grant.
        for doc in report["documents"]:
            for row in doc["grants"]:
                members = defaultdict(list)
                for ref in row["excerpts"]:
                    members[identify(ref)].append(ref["id"])
                for key in members:
                    groups[key]["covered"] += 1
                for pair in combinations(sorted(members), 2):
                    shared = dict(document=doc["key"], grant=row["grant"])
                    if include_ids:
                        shared["excerpt_ids"] = {key: members[key] for key in pair}
                    pairs[pair].append(shared)
        return dict(groups=groups, pairs=[
            dict(left=a, right=b, grants=grants) for (a, b), grants in sorted(pairs.items())
        ])

    return dict(languages=section(languages, lambda ref: ref["language"]),
                editions=section(editions, lambda ref: by_id[ref["id"]], include_edition_excerpts))


def _paths(proof, rules=()):
    """Yield signed leaves with their ordered rule paths from a selected root."""
    if not proof.premises:
        yield proof.claim, rules
        return
    name = proof.origin.partition(" · ")[0]
    for child in proof.premises:
        yield from _paths(child, rules + (name,))


def _history_samples(moves):
    for move in moves:
        for sample in move.samples:
            # Only accepted, applicable by commands have a judgment.
            rule = move.text.partition("#")[0].strip().split(None, 2)[2] if move.op == "by" else None
            yield sample, rule


def history_worklist(passages, moves, *, include_empty_grants=False, include_comparisons=False):
    """Audit a finite dialogue.iter_history stream, including explicit by proofs.

    Each gap's requested_routes has the same shape as routes but records
    only displayed derivations differing from the first proof of that sign.
    Scores, alternatives and comparisons still use the ordinary samples.
    """
    return _worklist(passages, _history_samples(moves), include_empty_grants,
                     include_comparisons, requested=True)


def worklist(passages, samples, *, include_empty_grants=False, include_comparisons=False):
    """Extend the registry audit with gaps ranked by usage in Session.samples.

    Both modes raise ValueError with the one-based sample number and saved
    source for a set or frozenset of documents, an unknown document, an
    invalid signed query or a verdict inconsistent with closure.

    Judgment 22 selects the creed for shared essence. The letter also
    grants it, so the verdict survives restricting either witness alone.

    >>> from casaubon import catalog, dialogue
    >>> report = worklist(catalog.load(), dialogue.examples(), include_comparisons=True)
    >>> [(r["document"], r["full"], r["linked"]) for r in report["comparisons"]
    ...  if r["sample"] == 22]
    [('381', 'supported', 'supported'), ('382', 'supported', 'supported')]

    Within each sample, only the first occurrence of each document counts.
    The optional comparisons follow sample order and then document order.
    Each trial restricts one document to all its explicitly linked grants,
    retaining the other documents, local commitments and resolved query.
    Both verdicts test both signs under the registered rules. A change
    concerns the document's gaps together. It cannot identify which gap
    was decisive. OPEN concerns only that context. No further contexts
    are searched, and the ranking and text report stay fixed.
    """
    return _worklist(passages, ((sample, None) for sample in samples), include_empty_grants,
                     include_comparisons, requested=False)


def _routes(paths):
    return [dict(root=root, rules=list(rules), uses=list(uses.values()))
            for (root, rules), uses in paths.items()]


def _checked_sample(sample, number):
    from . import dialogue, registry

    try:
        docs, local, query, verdict, source = sample
    except (TypeError, ValueError) as error:
        raise ValueError(f"sample {number}: expected five fields") from error
    try:
        if isinstance(docs, (set, frozenset)):
            raise ValueError("documents must be ordered to select the first witness")
        docs = tuple(docs)
        for key in docs:
            if not isinstance(key, str) or key not in registry.DOCS:
                raise ValueError(f"unknown document {key!r}")
        docs = tuple(dict.fromkeys(docs))  # Match the dialogue's witness order.
        commitments = dict.fromkeys(local, "local")
        known = dialogue.close(docs, commitments)
    except (TypeError, ValueError) as error:
        raise ValueError(f"sample {number}: {error} (source {source!r})") from error
    try:
        full = dialogue.status(known, query)
    except ValueError as error:
        raise ValueError(
            f"sample {number}: invalid query {query!r}: {error} (source {source!r})"
        ) from error
    if verdict != full:
        raise ValueError(
            f"sample {number}: {query!r} supplied {verdict!r}, derived {full!r} (source {source!r})"
        )
    return docs, commitments, query, full, source, known


def _worklist(passages, records, include_empty_grants, include_comparisons, *, requested):
    from . import dialogue, registry

    report = audit(registry.DOCS, passages, include_empty_grants=include_empty_grants)
    gaps = {(doc["key"], row["grant"]): {} for doc in report["documents"]
            for row in doc["grants"] if not row["count"]}
    if include_comparisons:
        linked = {doc["key"]: {r["grant"]: r["locator"] for r in doc["grants"] if r["count"]}
                  for doc in report["documents"]}
        report["comparisons"] = []
    alternatives = defaultdict(dict)
    requests = defaultdict(dict)
    for number, (sample, rule_name) in enumerate(records, 1):
        docs, commitments, query, full, source, known = _checked_sample(sample, number)
        if include_comparisons:
            for key in docs:
                others = tuple(k for k in docs if k != key)
                restricted = dialogue.close(others, commitments | linked[key])
                report["comparisons"].append(dict(
                    sample=number, source=source, document=key, query=query,
                    full=full, linked=dialogue.status(restricted, query),
                ))
        use = dict(sample=number, source=source, query=query, verdict=full)
        if rule_name is not None:
            # Session.turn forces only the root. Its premises use the same
            # first proofs as close, even if the root was already granted.
            rule = dialogue.RULES[rule_name]
            displayed = dialogue.Proof(query, rule_name + " · " + rule.reason,
                                       tuple(known[p] for p in rule.premises))
            if displayed != known[query]:
                for grant, rules in _paths(displayed):
                    key = next((k for k in docs if grant in registry.DOCS[k].claims), None)
                    if (key, grant) in gaps:
                        requests[key, grant].setdefault((query, rules), {})[number] = use
        for root in (query, dialogue.flip(query)):
            if root not in known:
                continue
            for grant, rules in _paths(known[root]):
                # close seeds the first granting book before any local claims.
                witnesses = (k for k in docs if grant in registry.DOCS[k].claims)
                key = next(witnesses, None)
                routes = gaps.get((key, grant))
                if routes is not None:
                    routes.setdefault((root, rules), {})[number] = use
                # Even a covered first witness can hide an uncovered one.
                for other in witnesses:
                    if (other, grant) in gaps:
                        alternatives[other, grant][number] = dict(use, selected_document=key)

    rows = []
    for (key, grant), paths in gaps.items():
        judgments = {n for uses in paths.values() for n in uses}
        routes = _routes(paths)
        rows.append(dict(document=key, grant=grant, locator=registry.DOCS[key].claims[grant],
                         judgments=len(judgments), proof_routes=len(routes), routes=routes,
                         alternative_witnesses=list(alternatives[key, grant].values())))
        if requested:
            rows[-1]["requested_routes"] = _routes(requests[key, grant])
    rows.sort(key=lambda r: (-r["judgments"], -r["proof_routes"]))
    report["worklist"] = rows
    report["policy"] = (
        "Unlinked grants by descending judgment count, then distinct proof routes, "
        "then registry order. Proof-selection bias applies. Forward closure keeps "
        "one proof per sign. Document and rule order can hide other witnesses. "
        "Alternative direct witnesses for selected leaves do not affect ranking. "
        "Local commitments are hypothetical. Counts do not establish necessity."
    )
    return report


def _route_lines(routes, prefix=""):
    for route in routes:
        steps = " → ".join(route["rules"]) or "direct"
        yield f"  {prefix}{route['root']} · {steps}"
        for use in route["uses"]:
            yield (f"    #{use['sample']} {use['source']} · "
                   f"{use['verdict'].upper()} {use['query']}")


def _priorities(report):
    yield "Transcription worklist · " + _fraction(report["totals"])
    yield report["policy"]
    for rank, row in enumerate(report["worklist"], 1):
        yield (f"\n{rank}. [{row['document']}] {row['locator']} · {row['grant']} · "
               f"judgments {row['judgments']} · distinct routes {row['proof_routes']}")
        if not row["routes"]:
            yield "  No selected proof uses this grant."
        yield from _route_lines(row["routes"])
        yield from _route_lines(row.get("requested_routes", ()), "Requested route · ")
        if row["alternative_witnesses"]:
            yield f"  Alternative direct witnesses ({len(row['alternative_witnesses'])})"
            for ref in row["alternative_witnesses"]:
                yield (f"    #{ref['sample']} {ref['source']} · selected [{ref['selected_document']}]"
                       f" · {ref['verdict'].upper()} {ref['query']}")
    yield "\nCoverage inventory"


def _fraction(totals):
    return ("{covered}/{grants} direct grants covered · {zero} without excerpts, "
            "{one} with one, {multiple} with multiple").format(**totals)


def _closure_lines(rows):
    yield "\nSigned closure by document · linked excerpts → full mapping"
    yield "Lost signs follow only from the full mapping. OPEN is relative to each fragment."
    for key, row in rows.items():
        yield (f"\n[{key}] linked grants {len(row['linked_grants'])} · "
               f"linked signs {len(row['linked'])} · full signs {len(row['full'])} · "
               f"lost {len(row['lost'])}")
        for sign in row["lost"]:
            yield f"  Lost · {sign}"
        yield f"  Changed signed readings · {len(row['changed_readings'])}"
        for cell in row["changed_readings"]:
            yield (f"    {cell['phrase']} ({cell['sense']}) · {cell['claim']} · "
                   f"{cell['linked'].upper()} → {cell['full'].upper()}")


def format_text(report):
    totals = report["totals"]
    lines = list(_priorities(report)) if "worklist" in report else []
    lines.extend(["Overall · " + _fraction(totals),
                  "{documents} documents · {excerpts} catalog excerpts".format(**totals)])
    for axis, section in report.get("intersections", {}).items():
        lines.append(f"\n{axis.title()} · direct grants covered")
        for key, group in section["groups"].items():
            label = f"  {key} · {group['covered']}/{totals['grants']}"
            if axis == "editions":
                label += " · {work} ({language}) · {edition} · {url}".format(**group)
            lines.append(label)
        lines.append("  Shared direct grants (unlisted pairs share none)")
        for pair in section["pairs"]:
            lines.append(f"  {pair['left']} ∩ {pair['right']} · {len(pair['grants'])}")
            for grant in pair["grants"]:
                lines.append("    [{document}] {grant}".format(**grant))
                for key, ids in grant.get("excerpt_ids", {}).items():
                    lines.append(f"      {key} · {', '.join(ids)}")
    for doc in report["documents"]:
        lines.extend(["", f"[{doc['key']}] {doc['title']} · {doc['case']}",
                      "  " + _fraction(doc["totals"])])
        for row in doc["grants"]:
            refs = ", ".join(f"{p['id']} ({p['language']})" for p in row["excerpts"])
            lines.append(f"  {row['locator']} · {row['grant']} · {row['count']}  {refs}".rstrip())

    lines.extend(["", "Catalog only · {catalog_only}/{excerpts} excerpts".format(**totals)])
    for p in report["catalog_only"]:
        lines.append(f"  {p['id']} ({p['language']}) · {p['work']} · {p['locator']}")
    if "empty_grants" in report:
        lines.extend(["", f"Document-linked excerpts without grants · {len(report['empty_grants'])}"])
        for p in report["empty_grants"]:
            lines.append("  [{document}] {id} ({language}) · {work} · {locator}".format(**p))
    if "closures" in report:
        lines.extend(_closure_lines(report["closures"]))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__, epilog="Example: python3.12 -B -m casaubon.coverage --empty-grants --json "
                                    "or python3.12 -B -m casaubon.coverage --closures --json")
    parser.add_argument("--json", action="store_true", help="emit the inventory as JSON")
    parser.add_argument("--closures", action="store_true",
                        help="compare the union of linked grants with each full mapping "
                             "under registered rules, showing lost signs and changed "
                             "registered readings for each document separately")
    parser.add_argument("--worklist", action="store_true",
                        help="rank uncovered grants by replay judgments and proof routes")
    parser.add_argument("--intersections", action="store_true",
                        help="show direct grant overlaps by language and edition citation")
    parser.add_argument("--edition-excerpts", action="store_true",
                        help="include --intersections and list matching excerpt IDs by citation "
                             "for each shared edition grant")
    # --e uniquely selected --empty-grants before --edition-excerpts existed.
    parser.add_argument("--empty-grants", "--e", action="store_true",
                        help="list document-linked excerpts with no direct grant links "
                             "in catalog order, without changing coverage")
    args = parser.parse_args(argv)
    try:
        from . import catalog, registry
        passages = catalog.load()
        if args.worklist:
            from . import dialogue
            report = worklist(passages, dialogue.examples(), include_empty_grants=args.empty_grants)
        else:
            report = audit(registry.DOCS, passages, include_empty_grants=args.empty_grants)
        if args.intersections or args.edition_excerpts:
            report["intersections"] = _overlaps(registry.DOCS, passages, report,
                                                args.edition_excerpts)
        if args.closures:
            report["closures"] = compare_closures(registry.DOCS, passages, include_reading_gaps=True)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    output = json.dumps(report, ensure_ascii=False, indent=2) if args.json else format_text(report)
    sys.stdout.buffer.write((output + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
