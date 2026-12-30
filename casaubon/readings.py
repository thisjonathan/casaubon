"""Compare every reading of a signed phrase in separate document fragments."""
import argparse
from collections.abc import Iterable, Mapping, Sequence
from itertools import combinations
import json
import sys

from . import catalog, dialogue
from .language import parse_phrase, reading_delta as reading_delta
from .language.comparison import _environment
from .provenance import build_graph, minimal_requirements, passage_routes
from .sensitivity import _selection
from .supports import _omissions, _subgraph
from .terms import require_canonical
from .theory import closure

_DEFAULT_CHECKS = 10_000
_PASSAGE_FIELDS = ("id", "language", "locator", "url", "excerpt", "gloss", "reading")


def _proof(tree, document, grants, passages, fields):
    node = {"claim": tree.claim, "origin": tree.origin,
            "premises": [_proof(child, document, grants, passages, fields) for child in tree.premises]}
    if passages is not None and not tree.premises and tree.claim in grants:
        node["passages"] = [
            {field: getattr(p, field) for field in fields}
            for p in catalog.search(passages, document=document, grant=tree.claim)
        ]
    return node


def _answer(known, claim, document, grants, passages, fields):
    return {
        "verdict": dialogue.status(known, claim),
        "proofs": [_proof(known[p], document, grants, passages, fields)
                   for p in (claim, dialogue.flip(claim)) if p in known],
    }


def _hypothetical(premise):
    require_canonical(premise)
    return {premise: "hypothetical local premise"}


def _local_grants(local):
    if not isinstance(local, Mapping):
        raise ValueError("Give a mapping of signed literals to local origins.")
    grants = dict(local)
    if any(not isinstance(origin, str) for origin in grants.values()):
        raise ValueError("Local origins must be strings.")
    # Both dialogue.close and build_graph validate the canonical signed keys.
    return grants


def local_reading_comparison(questions: Sequence[str], local: Mapping[str, str],
                             left: Mapping[str, str], right: Mapping[str, str]) -> list[dict]:
    """Compare every question occurrence over one closure without documents.

    >>> from casaubon.readings import local_reading_comparison
    >>> grants = {"sameperson(child,word)": "B", "suffered(child,human)": "trial"}
    >>> rows = local_reading_comparison(["God suffered", "theotokos(mary)"], grants,
    ...                                 {"suffering": "flesh"}, {"suffering": "divinity"})
    >>> [(r["left"]["verdict"], r["right"]["verdict"]) for r in rows]
    [('supported', 'open'), ('open', 'open')]

    Local grants map canonical signed formulas to origin labels. Both reading
    environments apply only to questions. Rows follow reading_delta's format
    and retain unchanged questions and repetitions at their original positions.
    An unset axis leaves a phrase ambiguous. Open concerns only these grants
    and the registered rules. This comparison returns no proof certificates.
    """
    left = _environment("left", left)
    right = _environment("right", right)
    known = dialogue.close(local=_local_grants(local))
    return _comparison_rows(questions, left=(known, left), right=(known, right))


def reading_premise_comparison(questions: Sequence[str], document: str,
                               left: Mapping[str, str], right: Mapping[str, str],
                               premise: str, *, joint: bool = False) -> list[dict]:
    """Vary a reading and a hypothetical premise separately or together on one document.

    >>> from casaubon.readings import reading_premise_comparison
    >>> rows = reading_premise_comparison(
    ...     ["God suffered", "suffered(word,human)", "healed(intellect)"],
    ...     "Gregory101", {"suffering": "flesh"}, {"suffering": "divinity"}, "!mind(word)")
    >>> columns = ("baseline", "reading_only", "premise_only")
    >>> for row in rows:
    ...     print(*(row[c]["verdict"] for c in columns))
    supported opposed supported
    supported supported supported
    open open opposed

    Baseline uses left and reading_only uses right over the same document closure.
    Adding one hypothetical canonical signed literal before closure gives
    premise_only on the left and, with joint=True, reading_and_premise on
    the right. Rows retain every occurrence in order, starting
    at 1. An unset reading gives no claim or verdict. Open means neither sign
    follows in that fragment. The answers do not include proof certificates.
    """
    if not isinstance(document, str) or document not in dialogue.DOCS:
        raise ValueError(f"Unknown document {document!r}. See python3 -m casaubon list.")
    left = _environment("left", left)
    right = _environment("right", right)
    local = _hypothetical(premise)
    known = dialogue.close((document,))
    amended = dialogue.close((document,), local=local)
    columns = {"baseline": (known, left), "reading_only": (known, right),
               "premise_only": (amended, left)}
    if joint:
        columns["reading_and_premise"] = (amended, right)
    return _comparison_rows(questions, **columns)


def _comparison_rows(questions, **columns):
    if not isinstance(questions, Sequence) or isinstance(questions, (str, bytes)):
        raise ValueError("Give an ordered sequence of questions.")

    def answer(question, known, readings):
        try:
            claim = dialogue.elaborate(question, readings)
        except dialogue.Ambiguous:
            return {"claim": None, "verdict": None, "ambiguous": True}
        return {"claim": claim, "verdict": dialogue.status(known, claim), "ambiguous": False}

    rows = []
    for position, question in enumerate(questions, 1):
        if not isinstance(question, str):
            raise ValueError(f"Question {position} must be text.")
        row = {"position": position, "question": question}
        for name, (known, readings) in columns.items():
            row[name] = answer(question, known, readings)
        rows.append(row)
    return rows


def reading_trial(phrase: str, document: str, premise: str) -> dict:
    """Compare every sense before and after one hypothetical local commitment.

    >>> from casaubon.readings import reading_trial
    >>> trial = reading_trial("one hypostasis", "Tert25", "count(hypostases,one)")
    >>> for row in trial["rows"]:
    ...     print(row["claim"], row["baseline"]["verdict"], row["amended"]["verdict"])
    count(essences,one) supported supported
    count(hypostases,one) open supported

    The premise must be one canonical signed formula, independent of the
    reading. Only the amended closure uses it. direct_verdict always checks
    the document's grants alone. Each closure retains one proof per sign.
    Documentary leaves include catalog matches and take precedence if the
    premise repeats a grant. Open concerns only this fragment and its rules.
    """
    local = _hypothetical(premise)
    parsed = parse_phrase(phrase)
    if not isinstance(document, str) or document not in dialogue.DOCS:
        raise ValueError(f"Unknown document {document!r}. See python3 -m casaubon list.")
    grants = dialogue.DOCS[document].claims
    baseline = dialogue.close((document,))
    amended = dialogue.close((document,), local=local)
    passages = catalog.load()
    rows = []
    for sense, interpretation in parsed.readings.items():
        claim = str(interpretation)
        rows.append({
            "sense": sense, "claim": claim,
            "direct_verdict": dialogue.status(grants, claim),
            "baseline": _answer(baseline, claim, document, grants, passages, _PASSAGE_FIELDS),
            "amended": _answer(amended, claim, document, grants, passages, _PASSAGE_FIELDS),
        })
    return {"phrase": parsed.text, "key": parsed.key, "document": document,
            "premise": premise, "rows": rows}


def premise_comparison(document: str, premise: str, controls: Iterable[str] = ()) -> dict:
    """Compare both signs of every registered sense under one local addition.

    >>> from casaubon.readings import premise_comparison
    >>> report = premise_comparison("787", "crucified(word,human)", ["permitted(veneration,icon)"])
    >>> [(r["phrase"], r["trial"]) for r in report["rows"] if r["baseline"] != r["trial"]]
    [('god suffered', 'supported'), ('!god suffered', 'opposed')]
    >>> report["controls"][0]["trial"]
    'supported'

    The premise and each control must be canonical signed formulas. Only
    trial adds the premise to the document. Baseline uses document closure
    and direct_verdict checks the grants alone. Open is fragment-relative.
    Rows retain shared interpretations in phrase order. Controls retain
    input order and repetitions. For proofs of one phrase see reading_trial.
    """
    local = _hypothetical(premise)
    if not isinstance(document, str) or document not in dialogue.DOCS:
        raise ValueError(f"Unknown document {document!r}. See python3 -m casaubon list.")
    grants = dialogue.DOCS[document].claims
    baseline = dialogue.close((document,))
    trial = dialogue.close((document,), local=local)

    def compare(claim):
        return {"claim": claim, "direct_verdict": dialogue.status(grants, claim),
                "baseline": dialogue.status(baseline, claim), "trial": dialogue.status(trial, claim)}

    rows = []
    for phrase in dialogue.PHRASES:
        for sign in ("", "!"):
            parsed = parse_phrase(sign + phrase)
            for sense, interpretation in parsed.readings.items():
                rows.append({"phrase": parsed.text, "key": parsed.key, "sense": sense,
                             **compare(str(interpretation))})
    questions = [controls] if isinstance(controls, str) else controls
    return {"document": document, "hypothetical_premise": premise, "rows": rows,
            "controls": [compare(q) for q in questions]}


def commitment_table(phrase: str, document: str, controls: Iterable[str]) -> dict:
    """Compare typed questions after committing to each reading of a signed phrase.

    >>> from casaubon.readings import commitment_table
    >>> trial = commitment_table("one nature", "553", ["count(natures,two)"])
    >>> for row in trial["rows"]:
    ...     control = row["controls"][0]
    ...     print(row["sense"], row["commitment"], control["before"], control["after"])
    union united supported supported
    fusion fusion supported supported
    number count(natures,one) supported both

    Each row starts from the same document and adds just one hypothetical
    local commitment. A leading ! denies the selected literal. The controls
    are one or more canonical signed formulas, kept in input order even
    when unchanged. Open is relative to this fragment and its rules.
    """
    parsed = parse_phrase(phrase)
    if not isinstance(document, str) or document not in dialogue.DOCS:
        raise ValueError(f"Unknown document {document!r}. See python3 -m casaubon list.")
    questions = [controls] if isinstance(controls, str) else list(controls)
    if not questions:
        raise ValueError("Give at least one typed control question.")
    baseline = dialogue.close((document,))
    before = [(q, dialogue.status(baseline, q)) for q in questions]
    rows = []
    for sense, interpretation in parsed.readings.items():
        commitment = str(interpretation)
        amended = dialogue.close((document,), local=_hypothetical(commitment))
        rows.append({
            "sense": sense, "commitment": commitment,
            "controls": [{"question": q, "before": verdict, "after": dialogue.status(amended, q)}
                         for q, verdict in before],
        })
    return {"phrase": parsed.text, "key": parsed.key, "document": document, "rows": rows}


def reading_table(phrase: str, documents: Iterable[str], *, reading: str | None = None,
                  with_passages: bool = False, credits: bool = False,
                  direct: bool = False, premise: str | None = None,
                  local: Mapping[str, str] | None = None,
                  hypotheses: Iterable[str] | None = None,
                  omissions: Iterable[tuple[str, str]] = (),
                  without_rules: Iterable[str] = (),
                  requirements: Iterable[str] | None = None,
                  withdrawable_hypotheses: Iterable[str] = (),
                  max_checks: int = 4096) -> dict:
    """Return JSON-ready rows in registry order, with one cell per distinct key.

    A reading marks a choice without filtering the alternatives. Each document
    supplies its own grants. By default there are no local commitments.
    reading_table("one will", "681", direct=True) adds direct_verdict to
    each cell. It checks both signs against that document's grants alone.
    On the natural reading, neither sign is granted (open), but the count
    of two excludes one by inference (verdict remains opposed).

    With passages, direct leaves list matching transcriptions in catalog order.
    reading_table("one hypostasis", "Tert25", credits=True) includes passages
    with their catalog work and edition. Unlinked grants keep an empty list.

    >>> from casaubon.readings import reading_table
    >>> table = reading_table("one hypostasis", ["Tert25", "362"], direct=True,
    ...                       premise="count(hypostases,one)")
    >>> [(c["document"], c["direct_verdict"], c["verdict"])
    ...  for c in table["rows"][1]["cells"]]
    [('Tert25', 'open', 'supported'), ('362', 'open', 'both')]

    A single canonical signed premise applies to every sense in each
    document separately for this call. The result records it under premise
    only when supplied. It affects closure alone. A hypothetical leaf has
    no passage, and a repeated grant keeps its documentary origin. Only one
    proof per sign is shown. Open concerns the selected fragment and rules.

    Instead of premise, local maps canonical signed literals to proof origin
    labels. Each document receives the same hypotheses independently. They
    affect only closure, even when both signs of a claim are supplied.

    >>> trial = reading_table("two wills", ["681", "2014"], direct=True,
    ...                       local={"count(personalwills,two)": "B's trial"})
    >>> [(c["direct_verdict"], c["verdict"]) for c in trial["rows"][1]["cells"]]
    [('open', 'supported'), ('open', 'both')]

    For a trial without caller-supplied origin labels, hypotheses accepts
    a finite iterable of canonical signed literals. A string counts as one
    literal. Use only one of hypotheses, premise and local per call.

    >>> trial = reading_table("one nature", "553", direct=True,
    ...                       hypotheses=["fusion", "count(natures,one)"])
    >>> [(r["sense"], r["cells"][0]["verdict"]) for r in trial["rows"]]
    [('union', 'supported'), ('fusion', 'both'), ('number', 'both')]
    >>> trial["hypotheses"]
    ['count(natures,one)', 'fusion']

    Each document receives all hypotheses together. The table lists distinct
    inputs in sorted order even if unused. An empty iterable leaves the table
    unchanged. Local leaves say "hypothetical local premise" and carry no
    passages. A matching document grant still takes priority in that column.

    Each (document, signed claim) in omissions withholds a selected direct
    grant before local additions and inference. Only retained grants count
    toward direct verdicts and passage links. Nonempty omissions are reported
    as sorted, distinct pairs.

    without_rules withholds all listed rule names together in every column.
    A nonempty selection is reported in sorted order without duplicates.
    Direct verdicts still depend only on the retained documentary grants.

    Supply requirements=["cross"] to vary permission for cross, or [] to
    fix all remaining rules. Each cell reports minimal (evidence, rules)
    pairs for both signs at grant and passage scale, holding local inputs
    fixed. max_checks bounds provenance seeds and unions per cell across
    both signs. Truncation leaves families=None and verdicts intact.

    With requirements enabled, withdrawable_hypotheses selects a collection
    of signed literals supplied by hypotheses, premise or local. A nonempty
    selection gives (evidence, rules, hypotheses) triples at both scales.
    Unselected local premises stay fixed. A documentary omission leaves
    the corresponding hypothesis available. The same cell budget applies.

    >>> trial = ["sameperson(child,word)", "suffered(child,human)"]
    >>> table = reading_table("God suffered", ["Nestorius", "451", "431"],
    ...                       hypotheses=trial, requirements=["passion"],
    ...                       withdrawable_hypotheses=trial)
    >>> flesh = table["rows"][0]
    >>> [len(c["requirements"]["families"][flesh["claim"]]["grant"]) for c in flesh["cells"]]
    [1, 2, 4]
    """
    _validate_budget(max_checks)
    selections = () if reading is None else (reading,)
    if hypotheses is not None:
        if premise is not None or local is not None:
            raise ValueError("Give only one of hypotheses, premise or local.")
        local = {}
        for literal in ([hypotheses] if isinstance(hypotheses, str) else hypotheses):
            local.update(_hypothetical(literal))
    table = _reading_table(phrase, documents, selections, with_passages, credits, direct,
                           premise, local, omissions, without_rules, requirements, max_checks,
                           withdrawable_hypotheses)
    if hypotheses is not None and local:
        table["hypotheses"] = sorted(local)
    return table


def _restricted_proofs(origins, withheld):
    # Withdrawal can only remove steps. Visit every alternative in premise-first
    # order so a surviving proof can replace a blocked one at any depth.
    known = {}
    for claim, steps in build_graph(local=origins).items():
        for step in steps:
            if "local" in step:
                known[claim] = dialogue.Proof(claim, step["local"])
            elif step["rule"] not in withheld and all(p in known for p in step["premises"]):
                known[claim] = dialogue.Proof(
                    claim, step["rule"] + " · " + step["reason"],
                    tuple(known[p] for p in step["premises"]))
            else:
                continue
            break
    return known


def _passage_family(routes, budget):
    # Keep permissions in the inclusion test even when locators coincide.
    projected, remaining = passage_routes((evidence + rules for evidence, rules in routes), budget)
    if projected is None:
        return None, remaining
    pairs = ((tuple(sorted(x for x in route if isinstance(x, tuple))),
              tuple(sorted(x for x in route if isinstance(x, str)))) for route in projected)
    return tuple(sorted(pairs, key=lambda pair: (len(pair[0]) + len(pair[1]), pair))), remaining


def _requirement_graph(code, local, tokens):
    graph = build_graph((code,), local)
    # Give selected leaves private permission labels in this graph only.
    # Each still costs one seed, even alongside an identical document grant.
    for literal, token in tokens.items():
        for step in graph[literal]:
            if "local" in step:
                step["rule"] = token
    return graph


def _requirements(graph, claim, optional, withheld, omitted, max_checks, tokens):
    signs = (claim, dialogue.flip(claim))
    report = {"graph": _subgraph(graph, signs), "signs": signs}
    # Track even undisputed cuts so a forbidden route cannot absorb a legal one.
    tracked = optional.union(withheld, tokens.values())
    result = minimal_requirements(report, unit="grant", rules=tracked, max_checks=max_checks)
    if not result["truncated"]:
        for sign, family in result["families"].items():
            routes = tuple((evidence, rules) for evidence, rules in family
                           if omitted.isdisjoint(evidence) and withheld.isdisjoint(rules))
            passages, remaining = _passage_family(routes, max_checks - result["checked"])
            result["checked"] = max_checks - remaining
            if passages is None:
                return dict(truncated=True, checked=result["checked"], families=None)
            scales = {"grant": routes, "passage": passages}
            if tokens:
                # Keep the labels through passage minimization, then separate them.
                for unit, pairs in scales.items():
                    scales[unit] = tuple(
                        (evidence, tuple(r for r in labels if r in optional),
                         tuple(p for p, token in tokens.items() if token in labels))
                        for evidence, labels in pairs)
            result["families"][sign] = scales
    return result


def _reading_table(phrase, documents, selections, with_passages, credits, direct,
                   premise=None, local=None, omissions=(), without_rules=(),
                   requirements=None, max_checks=4096, withdrawable_hypotheses=()):
    if local is not None:
        if premise is not None:
            raise ValueError("Give either premise or local.")
        local = _local_grants(local)
    elif premise is not None:
        local = _hypothetical(premise)
    parsed = parse_phrase(phrase)
    key, senses = parsed.key, parsed.readings
    reading = None
    for sense in selections:
        if sense not in senses:
            raise ValueError(f"Unknown reading {sense!r} for {key}. Choose from {', '.join(senses)}.")
        reading = sense

    keys = list(dict.fromkeys([documents] if isinstance(documents, str) else documents))
    if not keys:
        raise ValueError("Give at least one document key.")
    for code in keys:
        if code not in dialogue.DOCS:
            raise ValueError(f"Unknown document {code!r}. See python3 -m casaubon list.")

    omissions = _omissions(omissions, keys)
    labels = _selection(without_rules, dialogue.RULES, "rule")
    withheld = set(labels)
    selected = _selection(withdrawable_hypotheses, local or {}, "hypothesis")
    if selected and requirements is None:
        raise ValueError("Supply requirements to vary hypotheses.")
    if requirements is not None:
        optional = set(_selection(requirements, dialogue.RULES, "rule"))
        omitted = set(omissions)
        tokens = {p: "hypothesis:" + p for p in selected}
        graphs = {code: _requirement_graph(code, local, tokens) for code in keys}
    affected = keys if withheld else {code for code, _ in omissions}
    edited = {code: {p: code + " · " + anchor
                     for p, anchor in dialogue.DOCS[code].claims.items()}
              for code in affected}
    for code, claim in omissions:
        del edited[code][claim]

    passages = catalog.load() if with_passages or credits else None
    fields = _PASSAGE_FIELDS
    if credits:
        fields += ("work", "edition")
    closures = {}
    for code in keys:
        if code in edited:
            # Retained documentary origins take precedence over repeated local claims.
            origins = {**(local or {}), **edited[code]}
            closures[code] = (_restricted_proofs(origins, withheld) if withheld
                              else dialogue.close(local=origins))
        else:
            closures[code] = dialogue.close((code,), local=local)
    rows = []
    for sense, interpretation in senses.items():
        claim = str(interpretation)
        cells = []
        for code, known in closures.items():
            grants = edited.get(code, dialogue.DOCS[code].claims)
            cell = {"document": code, **_answer(known, claim, code, grants, passages, fields)}
            if direct:
                cell["direct_verdict"] = dialogue.status(grants, claim)
            if requirements is not None:
                cell["requirements"] = _requirements(
                    graphs[code], claim, optional, withheld, omitted, max_checks, tokens)
            cells.append(cell)
        rows.append({"sense": sense, "claim": claim, "cells": cells})
    table = {
        "phrase": parsed.text, "key": key, "documents": keys,
        "status": "ambiguous" if reading is None else "resolved",
        "reading": reading, "rows": rows,
    }
    if premise is not None:
        table["premise"] = premise
    if omissions:
        table["omissions"] = list(omissions)
    if labels:
        table["without_rules"] = labels
    if requirements is not None:
        table["requirements"] = {"rules": sorted(optional),
                                 "fixed_premises": sorted(set(local or {}).difference(selected)),
                                 "max_checks": max_checks}
        if selected:
            table["requirements"]["withdrawable_hypotheses"] = selected
    return table


def _validate_budget(max_checks):
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")


def _omission_differences(columns, pairs, omitted, paired):
    """Re-evaluate the original pairs with at most one rule withheld."""
    rules = {name: rule for name, rule in dialogue.RULES.items() if name != omitted}
    differences = [set() for _ in pairs]
    for i, grants in enumerate(columns):
        known = closure(grants, rules)
        for diff, (left, right) in zip(differences, pairs):
            if (dialogue.status(known, left) != dialogue.status(known, right)
                    or paired and dialogue.status(grants, left) != dialogue.status(grants, right)):
                diff.add(i)
    return differences


def reading_cost(phrase: str, documents: Iterable[str] | None = None, *,
                 max_checks: int = _DEFAULT_CHECKS, all_minima: bool = False,
                 paired: bool = False, survive_loss: bool = False,
                 survive_rules: Iterable[str] = (),
                 survive_omissions: Iterable[tuple[str, str]] = ()) -> dict:
    """Find a smallest subset preserving every available verdict distinction.

    reading_cost("one nature", ["553", "681"]) needs both documents.
    With paired=True, each vector entry records direct_verdict and verdict
    together, so 553 alone suffices. Each pair occupies one document column.
    With survive_loss=True, every distinction needs two different keys.
    With survive_rules=["cross"], require the same baseline distinctions
    also without cross. Each distinct label adds one independent trial per
    document outside the subset budget. With survive_omissions, repeat all
    settings after withholding the listed (document, signed claim) grants
    together. Rows and ties describe the unedited baseline.
    If even the full table fails, feasible is False and both bounds are None.
    Omit documents for the full registry. The budget counts subsets, including
    the empty set. On truncation the full vectors and their ties remain exact.
    With all_minima=True, collect every success at the first winning size in
    minima. If truncated, this list can be incomplete even with a known minimum.
    """
    _validate_budget(max_checks)
    labels = _selection(survive_rules, dialogue.RULES, "rule")
    table = reading_table(phrase, dialogue.DOCS if documents is None else documents,
                          direct=paired)
    keys = table["documents"]
    omissions = _omissions(survive_omissions, keys)
    rows = []
    groups = {}
    for row in table["rows"]:
        if paired:
            observations = tuple((cell["direct_verdict"], cell["verdict"])
                                 for cell in row["cells"])
            vector = [{"direct_verdict": direct, "verdict": closure}
                      for direct, closure in observations]
        else:
            observations = tuple(cell["verdict"] for cell in row["cells"])
            vector = list(observations)
        rows.append({"sense": row["sense"], "claim": row["claim"], "vector": vector})
        groups.setdefault(observations, []).append(row["sense"])

    report = {
        "phrase": table["phrase"], "key": table["key"], "documents": keys, "rows": rows,
        "indistinguishable": [group for group in groups.values() if len(group) > 1],
        "max_checks": max_checks, "checked": 0, "truncated": False, "minimum": None,
        "lower_bound": 0, "upper_bound": len(keys),
    }
    if all_minima:
        report["minima"] = []
    # A baseline tie may split in a trial, so keep every originally unequal
    # pair of readings, even when two pairs have the same baseline witnesses.
    pairs = []
    differences = []
    for left, right in combinations(rows, 2):
        diff = {i for i, (a, b) in enumerate(zip(left["vector"], right["vector"])) if a != b}
        if diff:
            pairs.append((left["claim"], right["claim"]))
            differences.append(diff)
    if labels:
        report["survive_rules"] = labels
        columns = [dialogue.DOCS[key].claims for key in keys]
        for label in labels:
            differences.extend(_omission_differences(columns, pairs, label, paired))
    if omissions:
        report["survive_omissions"] = list(omissions)
        edited = {key: set(dialogue.DOCS[key].claims) for key in keys}
        for key, claim in omissions:
            edited[key].remove(claim)
        for label in [None, *labels]:
            differences.extend(_omission_differences(edited.values(), pairs, label, paired))
    required = 2 if survive_loss else 1
    if survive_loss:
        report["survive_loss"] = True
    if survive_loss or labels or omissions:
        report["feasible"] = all(len(diff) >= required for diff in differences)
        if not report["feasible"]:
            report.update(lower_bound=None, upper_bound=None)
            return report
    for size in range(len(keys) + 1):
        report["lower_bound"] = size
        for indices in combinations(range(len(keys)), size):
            if report["checked"] == max_checks:
                report["truncated"] = True
                return report
            report["checked"] += 1
            if all(len(diff.intersection(indices)) >= required for diff in differences):
                subset = [keys[i] for i in indices]
                if report["minimum"] is None:
                    report["minimum"] = subset
                    report["upper_bound"] = size
                if not all_minima:
                    return report
                report["minima"].append(subset)
        if report["minimum"] is not None:
            return report
    raise AssertionError("The full set must preserve every distinction.")


def _lines(proof, indent="    "):
    yield f"{indent}{proof['claim']}  ←  {proof['origin']}"
    if proof.get("passages") == []:
        yield f"{indent}  No linked transcription for this grant"
    for p in proof.get("passages", ()):
        yield f"{indent}  [{p['id']} · {p['language']}] {p['locator']}"
        if "work" in p:
            yield f"{indent}    Work · {p['work']}"
            yield f"{indent}    Edition · {p['edition']}"
        yield f"{indent}    {p['excerpt']}"
        yield f"{indent}    Gloss · {p['gloss']}"
        yield f"{indent}    Editorial reading · {p['reading']}"
        yield f"{indent}    {p['url']}"
    for child in proof["premises"]:
        yield from _lines(child, indent + "  ")


def _verdict_text(cell):
    verdict = cell["verdict"].upper()
    if "direct_verdict" in cell:
        return f"direct {cell['direct_verdict'].upper()}  closure {verdict}"
    return verdict


def _report(table):
    yield f"{table['status'].upper()}  {table['phrase']}"
    if "premise" in table:
        yield f"Hypothetical premise  {table['premise']}"
    width = max(map(len, table["documents"]))
    for row in table["rows"]:
        mark = " (selected)" if row["sense"] == table["reading"] else ""
        yield f"\nread {table['key']} {row['sense']}{mark}  →  {row['claim']}"
        for cell in row["cells"]:
            yield f"  {cell['document']:<{width}}  {_verdict_text(cell)}"
            for proof in cell["proofs"]:
                yield from _lines(proof)


def _cost_report(result):
    yield f"Reading cost  {result['phrase']}"
    if result.get("survive_loss"):
        yield "Preserve distinctions after losing any one document"
    for row in result["rows"]:
        yield f"  {row['sense']}  →  {row['claim']}"
        labels = (entry.upper() if isinstance(entry, str) else _verdict_text(entry)
                  for entry in row["vector"])
        yield "    " + "  ".join(f"{key} {label}" for key, label in zip(result["documents"], labels))
    for group in result["indistinguishable"]:
        yield "Tied verdicts  " + ", ".join(group)
    yield f"Subsets checked  {result['checked']} of {result['max_checks']} allowed"
    if result.get("feasible") is False:
        yield "INFEASIBLE  Only one document distinguishes at least one pair of readings"
        return
    if result["minimum"] is None:
        yield (f"TRUNCATED  Minimum unknown, size bounds "
               f"[{result['lower_bound']}, {result['upper_bound']}]")
        return
    if "minima" in result:
        yield f"Minimum size  {result['lower_bound']}"
        if result["truncated"]:
            yield "TRUNCATED  Enumeration incomplete"
    for subset in result.get("minima", [result["minimum"]]):
        yield "Minimum  " + (", ".join(subset) or "(empty set)")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key!r}.")
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError(f"Invalid JSON number {value}.")


def _batch(document):
    if sys.stdin is None:
        raise ValueError("Cannot read --batch request because stdin is unavailable.")
    try:
        request = json.load(sys.stdin, object_pairs_hook=_unique_object,
                            parse_constant=_invalid_constant)
    except OSError as error:
        raise ValueError(f"Cannot read --batch request from stdin: {error}") from error
    except (ValueError, RecursionError) as error:
        raise ValueError(f"Invalid --batch JSON on stdin: {error}") from error
    if not isinstance(request, dict) or request.keys() != {"questions", "left", "right"}:
        raise ValueError("Give one JSON object with exactly questions, left and right.")
    return reading_delta(document=document, **request)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="python3 -m casaubon.readings", description=__doc__,
        epilog="Examples: %(prog)s 'one hypostasis' Tert25 --credits and "
               "%(prog)s 'one will' 681 2014 --direct")
    parser.add_argument("phrase", nargs="?", help="quoted phrase, e.g. 'one will' or '!God suffered'")
    parser.add_argument("documents", metavar="DOCUMENT", nargs="*",
                        help="case-sensitive keys (omit with --cost for all documents)")
    parser.add_argument("--batch", metavar="DOCUMENT", action="append",
                        help="compare questions, left and right from one JSON object on stdin "
                             "and print changed answers as JSON")
    parser.add_argument("--reading", metavar="SENSE", action="append",
                        help="mark a sense without hiding the others. If repeated, all senses "
                             "must be valid and the last is selected")
    parser.add_argument("--direct", action="store_true",
                        help="compare each document's direct signed grants with its closure "
                             "(unavailable with --cost)")
    parser.add_argument("--with-passages", action="store_true",
                        help="show catalog excerpts and editorial readings for direct grants")
    # Keep the former unambiguous abbreviation when adding --cost.
    parser.add_argument("--credits", "--c", action="store_true",
                        help="include passages with work and edition for linked direct grants")
    parser.add_argument("--cost", action="store_true",
                        help="find the fewest documents preserving all verdict distinctions")
    parser.add_argument("--paired", action="store_true",
                        help="with --cost, compare direct and closure verdicts as a pair")
    parser.add_argument("--survive-loss", action="store_true",
                        help="with --cost, preserve each distinction after losing any one document")
    parser.add_argument("--all-minima", action="store_true",
                        help="with --cost, list every smallest set within the check budget")
    parser.add_argument("--max-checks", type=int, action="append", metavar="N",
                        help=f"limit --cost to N subset checks (default {_DEFAULT_CHECKS}). "
                             "Each N must be nonnegative. The last value applies")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_intermixed_args(argv)
    if args.batch:
        if (len(args.batch) != 1 or args.phrase is not None or args.documents or args.reading
                or args.direct or args.with_passages or args.credits or args.json
                or args.cost or args.paired or args.survive_loss or args.all_minima or args.max_checks):
            parser.error("Use --batch DOCUMENT once, without a phrase or table or cost options.")
        try:
            rows = _batch(args.batch[0])
        except ValueError as error:
            parser.error(str(error))
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    if args.phrase is None:
        parser.error("Give a phrase or use --batch DOCUMENT.")
    if args.cost and args.direct:
        parser.error("--cost cannot be combined with --direct")
    if args.cost and (args.reading is not None or args.with_passages or args.credits):
        parser.error("--cost cannot be combined with --reading, --with-passages or --credits")
    if not args.cost and args.max_checks is not None:
        parser.error("--max-checks requires --cost")
    if not args.cost and args.all_minima:
        parser.error("--all-minima requires --cost")
    if not args.cost and args.paired:
        parser.error("--paired requires --cost")
    if not args.cost and args.survive_loss:
        parser.error("--survive-loss requires --cost")
    try:
        if args.cost:
            limit = _DEFAULT_CHECKS
            for budget in args.max_checks or ():
                _validate_budget(budget)
                limit = budget
            result = reading_cost(args.phrase, args.documents or None, max_checks=limit,
                                  all_minima=args.all_minima, paired=args.paired,
                                  survive_loss=args.survive_loss)
        else:
            result = _reading_table(args.phrase, args.documents, args.reading or (),
                                    args.with_passages, args.credits, args.direct)
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("\n".join(_cost_report(result) if args.cost else _report(result)))


if __name__ == "__main__":
    if sys.stdin is not None:
        sys.stdin.reconfigure(encoding="utf-8", errors="strict")
    sys.stdout.reconfigure(encoding="utf-8")
    main()
