# Generating certificates from Python

Use [sessions](../../casaubon/certify.py) to check a finite sequence of
judgments and return Agda source. This example uses the direct grant of
concord in [681](../../sources/07-wills/case.json).

```python
from casaubon.certify import sessions

rows = [
    (["681"], [], "concord", "supported", "A asks about agreement"),
    (["681", "681"], [], "!concord", "opposed", "B asks about its denial"),
]
source = sessions(rows, module="Trial")
```

The module name defaults to `Sessions`. Start with an uppercase ASCII letter
and use only ASCII letters and digits after it. The generator reserves
`Base` and `Councils` in every letter case before reading any samples.
On case-insensitive filesystems, names like `BASE` and `CoUnCiLs` collide
with required imports. `Base2` and `CouncilsTrial` are valid. Save custom
output in a fresh file whose stem matches the module name.

Each row supplies five ordered fields. Iterators work for the sequence of
rows, an individual row and either grant collection. Strings and bytes
cannot stand in for collections, even when empty. Use `["681"]` for a
single document.

| Field | Expected input |
| --- | --- |
| Documents | Registered, case-sensitive string keys from the [source index](../../sources/README.md) |
| Assumptions | Canonical signed literal strings granted locally |
| Query | One canonical signed literal string, such as `!count(naturalwills,one)` |
| Verdict | Exactly `supported`, `opposed`, `open` or `both`, relative to the query's sign |
| Note | UTF-8 encodable text. Whitespace collapses into a single line comment. |

All text fields and the module name require strings or actual string
subclasses. Pass the string itself instead of a weak reference proxy.
The generator extracts plain text from string-backed Enum members and
other string subclasses before validation, deduplication and formatting.
Document and assumption order and repetitions do not matter. Equal pairs
of grant sets share one scope and its proof lemmas. Each answer retains
its one-based input number and note.

Resolve phrases first in the [dialogue language](../dialogues/README.md).
The certificate parser independently checks spelling, arity and argument
sorts. It rejects whitespace, aliases and empty parentheses. Invalid rows
raise `ValueError` with the sample number. A mismatch reports the supplied
verdict and the result of backward search on both signs.

Forward closure and backward search use the same [ground rules](../../casaubon/corpus.py)
and document mappings. Keep rule dependencies acyclic. A denial is a
signed claim. Excluding a derivation requires a separate proof. An open
answer excludes both signs only within the emitted grants and rules.
Agda checks those contexts. The [proof guide](../../agda/README.md)
explains the limits of this check and how to regenerate both modules together.
