"""Finite models and a self-contained browser atlas of common ground."""
from collections import defaultdict
from dataclasses import asdict
from itertools import combinations, product
import json
from pathlib import Path

from . import catalog, certify, dialogue, theory
from .corpus import DOCS, RULES

VIEWS = ("proof", "agreement", "lattice", "quotient", "obstruction", "history")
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


def ordered(sets):
    return sorted(sets, key=lambda s: (len(s), sorted(s)))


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


def rank(columns):
    """Column rank over F₂. A set records the nonzero rows of a boundary."""
    basis = {}
    for column in columns:
        while column:
            pivot = max(column)
            if pivot not in basis:
                basis[pivot] = column
                break
            column = column ^ basis[pivot]
    return len(basis)


def complex_data(grants, requirements):
    # A simplex lies in the supplier set of some minimal proof support.
    routes = [dict(leaves=sorted(s), witnesses=[d for d, g in grants.items() if s <= g])
              for s in ordered(requirements)]
    families = {frozenset(r["witnesses"]) for r in routes if r["witnesses"]}
    facets = [sorted(f) for f in ordered(families) if not any(f < g for g in families)]
    edges = {e for f in facets for e in combinations(f, 2)}
    triangles = {t for f in facets for t in combinations(f, 3)}
    b1 = len(edges) - rank(map(set, edges)) - rank(set(combinations(t, 2)) for t in triangles)
    return dict(routes=routes, facets=facets, edges=sorted(edges), betti1=b1)


def quotient(grants, requirements):
    """Collapse raw states by *all* available minimal supports before observation."""
    queries = list(QUESTIONS)
    supports = ordered(set().union(*(requirements[q] for q in queries)))
    variables = frozenset.union(*supports)
    states = lattice(p & variables for p in grants.values())
    masks = [variables] + [frozenset.union(*(grants[k] for k in keys)) for keys in PROBES]
    fibres = defaultdict(list)
    for state in states:
        fibres[tuple(i for i, s in enumerate(supports) if s <= state)].append(sorted(state))

    rows = []
    for available, inputs in sorted(fibres.items()):
        # Intersecting grants with M preserves precisely the available supports inside M.
        # No choice of representative is needed to compute the observation.
        answers = [[q for q in queries if any(supports[i] <= mask and
                    supports[i] in requirements[q] for i in available)] for mask in masks]
        rows.append(dict(available=available, inputs=inputs, answers=answers))
    return dict(variables=sorted(variables), supports=list(map(sorted, supports)),
                probes=PROBES, profiles=rows)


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
                proof=proof(grants, domain), quotient=quotient(grants, requirements),
                agreement={q: complex_data(grants, requirements[q]) for q in sorted(domain)},
                lattice={q: hasse(grants, q, requirements[q]) for q in QUESTIONS},
                obstruction=obstruction(grants))


def serialize(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def render(data):
    template = Path(__file__).with_name("figures.html").read_text(encoding="utf-8")
    return template.replace("{{ATLAS_DATA}}", serialize(data).replace("<", r"\u003c"))


def export(args):
    data = build_data(args.view)
    content = (serialize(data) + "\n" if args.json else render(data)).encode("utf-8")
    if args.output:
        with args.output.open("xb") as out:
            out.write(content)
    else:
        import sys
        sys.stdout.buffer.write(content)
