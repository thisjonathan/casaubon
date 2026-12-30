"""Freeze the language, passage assignments and single-document consequences."""

import sys

# Run this fixed probe in each trusted disposable checkout. Never import a
# candidate module in the scheduler. Every value is keyed for a readable diff.
PROBE = """
import json
from itertools import product
from pathlib import Path
from casaubon import dialogue as d
from casaubon.corpus import SORTS, PREDS, RULES, SEVEN
from casaubon.language import parse_phrase

if Path(d.__file__).resolve().parent != Path.cwd() / 'casaubon':
    raise RuntimeError("wrong checkout")
data = {'defaults': SEVEN, 'atoms': [], 'rule order': list(RULES)}
for name, names in SORTS.items():
    data['sort ' + name] = names
for head, sorts in PREDS.items():
    data['predicate ' + head] = sorts
    for args in product(*(SORTS[s] for s in sorts)):
        data['atoms'].append(head + ('(' + ','.join(args) + ')' if args else ''))
for name, rule in RULES.items():
    data['rule ' + name] = [rule.premises, rule.conclusion]
for phrase in d.PHRASES:
    data['phrase ' + phrase] = [(k, str(v)) for k, v in parse_phrase(phrase).readings.items()]
for key, doc in d.DOCS.items():
    known = d.close([key])
    data['grants ' + key] = sorted(doc.claims)
    # Run the same probe on checkouts predating occurrence annotations.
    if hasattr(doc, 'occurrences'):
        rows = [[o.locator, o.literal, o.role, o.grant, o.speaker, o.grammar]
                for o in doc.occurrences]
    else:
        rows = [[loc, p, 'unspecified', True, None, None] for p, loc in doc.claims.items()]
    data['passages ' + key] = sorted(rows, key=json.dumps)
    data['closure ' + key] = sorted(known)
    # Missing entries mean OPEN on both orientations of a well-formed atom.
    for atom in data['atoms']:
        pair = [d.status(known, atom), d.status(known, '!' + atom)]
        if pair != ['open', 'open']:
            data['answers ' + key + ' ' + atom] = pair
print(json.dumps(data, ensure_ascii=True, sort_keys=True))
"""

COMMAND = [sys.executable, "-B", "-c", PROBE]


def affected(paths):
    return any(p.startswith("casaubon/") and p.endswith(".py")
               or p.startswith("sources/") and p.endswith("/case.json")
               or p == "agda/Councils.agda" for p in paths)


def delta(before, after):
    for data in (before, after):
        if not isinstance(data, dict) or not data.get("atoms") or not data.get("rule order"):
            raise ValueError("incomplete semantic inventory")
    return {key: {"before": before.get(key), "after": after.get(key)}
            for key in sorted(before.keys() | after.keys())
            if key not in before or key not in after or before[key] != after[key]}
