"""Finite models and a self-contained browser atlas of common ground."""
from collections import defaultdict
from dataclasses import asdict
from itertools import combinations, product
import hashlib
import json
from pathlib import Path

from . import agreement, catalog, certify, dialogue, standpoints, theory
from .agreement import complex_data, ordered
from .corpus import DOCS, RULES

VIEWS = ("passage", "proof", "agreement", "topology", "lattice", "quotient", "obstruction", "history")
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"
PASSION = "suffered(word,human)"
QUESTIONS = {
    PASSION: "The Word suffered in his humanity",
    BIRTH: "Mary bore the Word in his humanity",
    TITLE: "Mary is Theotokos",
    "proceeds(spirit,father)": "The Spirit proceeds from the Father",
    "proceeds(spirit,word)": "The Spirit proceeds from the Son",
}
PROBES = (("431", "Quicumque"), ("553", "Augustine5"), ("Gregory101",))
SCHEDULES = {
    "original": PROBES,
    "exchange": (("553", "Quicumque"), ("431", "Augustine5"), ("Gregory101",)),
    "six": (("553", "Quicumque"), ("451", "Augustine5", "Gregory101"), ("431",)),
}


def lattice(generators):
    """Distributivity gives every expression as a join of nonempty meets."""
    meets = set()
    for x in generators:
        meets.update({x} | {x & y for y in meets})
    joins = set()
    for x in meets:
        joins.update({x} | {x | y for y in joins})
    return ordered(joins)


def hasse(grants, query, requirements):
    variables = frozenset.union(*requirements)
    states = lattice(p & variables for p in grants.values())
    edges = [[i, j] for i, a in enumerate(states) for j, b in enumerate(states)
             if a < b and not any(a < c < b for c in states)]
    levels = [0] * len(states)
    for i, j in edges:
        levels[j] = max(levels[j], levels[i] + 1)
    return dict(variables=sorted(variables), covers=edges, nodes=[
        dict(premises=sorted(s), proves=query in theory.closure(s), level=levels[i],
             witnesses=[k for k, p in grants.items() if p & variables == s])
        for i, s in enumerate(states)
    ])


MIND = "mind(word)"
# Ordered controls for the three individually redundant grants. Gregory's
# event grant is an independent sensitivity test, with a different closure.
WITHDRAWALS = (("553", TITLE), ("Cyril12", PASSION), ("1994", TITLE), ("Gregory101", PASSION))
FIRST_ANATHEMA = ("Cyril12", TITLE)
THIRD_ANATHEMA = ("553", PASSION)
# Local readings of Exposition IV.7 and III.6. Retain the second
# chapter's explicit suffering as well as its discussion of mind.
JOHN_IV_7 = frozenset({PASSION, "crucified(word,human)", TITLE})
JOHN_III_6 = frozenset({MIND, PASSION})
TRIANGLE = ("Gregory101", "Cyril12", "553")
PAIR_EXAMPLES = (
    ((PASSION, TITLE), (*TRIANGLE, "1994")),
    ((PASSION, MIND), (*TRIANGLE, "681")),
    *(((q, TITLE), ("681", "451", "553", "1994")) for q in (
        MIND, "count(natures,two)", "!count(natures,one)", "!count(natures,three)"
    )),
    (("crucified(word,human)", TITLE), ("Cyril12", "553", "1994", "Gregory101")),
)


def passage(grants, requirements):
    """One editorial choice at a time. No change to the registered documents."""
    cyril, gregory = grants["Cyril12"], grants["Gregory101"]
    records = []
    for raw in (cyril, cyril - {PASSION}):
        left = standpoints.Reader(raw, RULES)
        right = standpoints.Reader(raw, RULES.keys() - {"cross"})
        routes = standpoints.grounds(raw, {"cross"}, PASSION)
        records.append(dict(
            direct=sorted(raw), closure=sorted(left.closure()),
            pooled=sorted(theory.closure(raw | gregory)),
            common=sorted(theory.closure(raw & gregory)),
            editorial=standpoints.compare(left, right, PASSION),
            routes=[dict(leaves=sorted(r.grants), rules=sorted(r.accepts))
                    for r in sorted(routes, key=lambda r: (len(r.accepts), sorted(r.grants)))],
        ))

    # Split XII without duplicating either clause. In the two experiments
    # with I the same additional grant is present throughout the collection.
    split = dict(grants, Cyril12=cyril - {PASSION}, CyrilPassion={PASSION})
    combined = dict(grants, Cyril12=cyril | grants["431"])
    del combined["431"]
    units = {
        "clauses": split, "xii": grants,
        "separate": dict(grants, Cyril1={TITLE}),
        "together": dict(grants, Cyril12=cyril | {TITLE}),
        "letter": combined,
        "john4": dict(grants, John4=JOHN_IV_7),
        "chapters": dict(grants, John4=JOHN_IV_7, John3=JOHN_III_6),
        "john": dict(grants, John=JOHN_IV_7 | JOHN_III_6),
    }
    comparisons = [(PASSION, TITLE), (PASSION, MIND), (PASSION, TITLE, MIND)]
    scale = {name: dict(count=len(ds),
                        ranks=[agreement.dowker(ds, requirements, qs)["betti1"]
                               for qs in comparisons]) for name, ds in units.items()}
    return dict(records=records, scale=scale, rule=asdict(RULES["cross"]),
                failures={k: sorted(theory.intersection_failures(g)) for k, g in grants.items()})


def topology(grants, known, requirements, domain):
    """Census over the full corpus, before restricting any picture to four vertices."""
    def layer(families):
        diagrams = []
        for pair, keys in PAIR_EXAMPLES:
            diagram = agreement.comparison(families, pair, keys)
            if keys[:3] == TRIANGLE:
                diagram["triangle"] = agreement.triangle_class(
                    families[pair[0]] + families[pair[1]], TRIANGLE)
            diagrams.append(diagram)
        triple = families[PASSION] + families[TITLE] + families[MIND]
        return dict(nonzero=agreement.census(families), diagrams=diagrams,
                    triple=dict(betti1=agreement.betti1(triple),
                                triangle=agreement.triangle_class(triple, TRIANGLE)))

    trials, verdicts = [], []
    # Many edits leave a given incidence relation unchanged. Keep one copy.
    duals = []
    def support_view(current, questions):
        result = agreement.dowker(current, requirements, questions)
        if result not in duals:
            duals.append(result)
        return duals.index(result)

    # Keep the first five bit positions stable for the original experiments.
    additions = (FIRST_ANATHEMA, THIRD_ANATHEMA)
    for mask in range(1 << (len(WITHDRAWALS) + len(additions))):
        current = grants.copy()
        for i, (key, q) in enumerate(WITHDRAWALS):
            if mask & (1 << i):
                current[key] = current[key] - {q}
        for i, (key, claim) in enumerate(additions, start=len(WITHDRAWALS)):
            if mask & (1 << i):
                current[key] = current[key] | {claim}
        revised = {k: theory.closure(g) for k, g in current.items()}
        changes = {k: sorted(known[k] ^ revised[k]) for k in grants if known[k] != revised[k]}
        # The council edit revisits earlier verdicts in nonadjacent trials.
        # Share only the verdict layer, since direct proofs can still differ.
        suppliers = {q: (tuple(sorted(k for k in grants if q in revised[k])),) for q in domain}
        for index, (previous, _) in enumerate(verdicts):
            if suppliers == previous:
                break
        else:
            index = len(verdicts)
            verdicts.append((suppliers, layer(suppliers)))
        families = {q: agreement.maximal(
            [k for k, g in current.items() if s <= g] for s in requirements[q]
        ) for q in domain}
        trials.append(dict(changes=changes, proofs=layer(families), verdicts=index,
                           supports=[support_view(current, qs) for qs, _ in PAIR_EXAMPLES],
                           triple_supports=support_view(current, (PASSION, TITLE, MIND))))
    return dict(pairs=len(domain)*(len(domain)-1)//2, withdrawals=WITHDRAWALS,
                addition=FIRST_ANATHEMA, council=THIRD_ANATHEMA, triangle=TRIANGLE,
                examples=[dict(claims=pair, witnesses=keys) for pair, keys in PAIR_EXAMPLES],
                trials=trials, duals=duals, verdicts=[v for _, v in verdicts])


def quotient(grants, requirements):
    """Collapse raw states by *all* available minimal supports before observation."""
    queries = list(QUESTIONS)
    supports = ordered(set().union(*(requirements[q] for q in queries)))
    variables = frozenset.union(*supports)
    states = lattice(p & variables for p in grants.values())
    pools = list(dict.fromkeys(keys for series in SCHEDULES.values() for keys in series))
    masks = [variables] + [frozenset.union(*(grants[k] for k in keys)) for keys in pools]
    schedules = {k: [0] + [pools.index(xs)+1 for xs in series] for k, series in SCHEDULES.items()}
    fibres = defaultdict(list)
    for state in states:
        fibres[tuple(i for i, s in enumerate(supports) if s <= state)].append(sorted(state))

    rows = []
    for available, inputs in sorted(fibres.items()):
        # Intersecting grants with M preserves precisely the available supports inside M.
        # No choice of representative is needed to compute the observation.
        answers = [[q for q in queries if any(supports[i] <= mask and
                    supports[i] in requirements[q] for i in available)] for mask in masks]
        rows.append(dict(available=available, inputs=inputs, answers=answers[:1+len(PROBES)],
                         additional=answers[1+len(PROBES):]))
    return dict(variables=sorted(variables), supports=list(map(sorted, supports)),
                probes=PROBES, profiles=rows, pools=pools, schedules=schedules)


def proof(grants, domain):
    """Hold the 431 closure fixed, making one consequence a hypothetical premise."""
    rules = ["birth", "title"]
    nodes = list(dict.fromkeys(x for key in rules for x in
                               (*RULES[key].premises, RULES[key].conclusion)))
    variants = []
    for explicit in (False, True):
        base = grants["431"] | ({BIRTH} if explicit else set())
        panels = {}
        for key in ("full", "1994", "451"):
            shared = base if key == "full" else base & grants[key]
            known = theory.closure(shared)
            # Only the unmodified full reading is a book grant. Shared claims are
            # local assumptions so their certificates cannot import either whole book.
            docs, local = (("431",), ()) if key == "full" and not explicit else ((), sorted(shared))
            certificates = {}
            for q in nodes:
                row = (docs, local, q, dialogue.status(known, q), "Comparison of grants")
                certificates[q] = certify.sessions([row], module="Inspection")
            panels[key] = dict(direct=sorted(shared), closure=sorted(known),
                               departures=agreement.lattice_violations(grants, shared),
                               certificates=certificates)
        variants.append(dict(explicit=explicit, panels=panels))
    return dict(nodes=nodes, rules={key: asdict(RULES[key]) for key in rules},
                variants=variants, domain=sorted(domain), extra=BIRTH, target=TITLE)


def obstruction(grants):
    """Hypothetical common respect and identity criterion from docs/research/theory.md."""
    if not ({"proceeds(spirit,father)", "proceeds(spirit,word)"} <= grants["Quicumque"]
            and "count(principles,one)" in grants["Augustine5"]):
        raise ValueError("The procession example needs a new reading of the source mappings")
    families = {
        "Quicumque": [dict(contributors=2)],
        "Augustine5": [dict(principles=1)],
        "Identity criterion": [dict(contributors=n, principles=n) for n in (1, 2)],
    }
    universe = [dict(contributors=i, principles=j) for i, j in product((1, 2), repeat=2)]
    solutions = []
    for mask in range(1 << len(families)):
        active = {k: f for i, (k, f) in enumerate(families.items()) if mask & (1 << i)}
        allowed = theory.compatible([universe, *active.values()])
        solutions.append([i for i, row in enumerate(universe) if frozenset(row.items()) in allowed])
    return dict(constraints=list(families), assignments=universe, solutions=solutions,
                minimal=theory.obstruction(families))


def build_data(view="quotient"):
    if view not in VIEWS:
        raise ValueError(f"Unknown atlas view {view!r}")
    dialogue.validate()
    grants = {k: frozenset(d.claims) for k, d in DOCS.items()}
    known = {k: theory.closure(p) for k, p in grants.items()}
    domain = frozenset.union(*known.values())
    requirements = theory.supports(frozenset.union(*grants.values())).requirements
    exceptions = set().union(*(
        (known[i] & known[j]) - theory.closure(grants[i] & grants[j])
        for i, j in combinations(grants, 2)
    ))
    if exceptions != set(QUESTIONS):
        raise ValueError("The exceptional claims have changed. Review the atlas questions.")
    passages = defaultdict(list)
    for p in catalog.load():
        if p.document:
            passages[p.document].append(asdict(p))
    documents = {
        k: dict(title=d.title, mapping=f"sources/{d.case}/case.json", direct=d.claims,
                closure=sorted(known[k]), passages=passages[k],
                verdicts={q: dialogue.status(known[k], q) for q in sorted(domain)})
        for k, d in DOCS.items()
    }
    return dict(version=1, command="visualize", view=view,
                questions=[dict(claim=q, label=l) for q, l in QUESTIONS.items()],
                documents=documents, chronology=sorted((k for k in DOCS if k.isdecimal()), key=int),
                passage=passage(grants, requirements),
                proof=proof(grants, domain), quotient=quotient(grants, requirements),
                agreement={q: complex_data(grants, requirements[q]) for q in sorted(domain)},
                lattice={q: hasse(grants, q, requirements[q]) for q in QUESTIONS},
                topology=topology(grants, known, requirements, sorted(domain)),
                obstruction=obstruction(grants))


def serialize(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def render(data):
    template = Path(__file__).with_name("figures.html").read_text(encoding="utf-8")
    payload = serialize(data)
    version = hashlib.sha256((template + payload).encode("utf-8")).hexdigest()[:12]
    return template.replace("{{EDITION}}", version).replace("{{ATLAS_DATA}}", payload.replace("<", r"\u003c"))


def export(args):
    data = build_data(args.view)
    content = (serialize(data) + "\n" if args.json else render(data)).encode("utf-8")
    if args.output:
        with args.output.open("xb") as out:
            out.write(content)
    else:
        import sys
        sys.stdout.buffer.write(content)
