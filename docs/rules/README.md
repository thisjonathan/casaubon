# Checking ground rules

[The corpus](../../casaubon/corpus.py) checks the complete rule dictionary
at import, after building the exact-count rules. `RULE_ORDER` lists signed
literals with every premise before its conclusion. The interpreter and
certificate generator still read `RULES` in declaration order.

To try a change without modifying shared rules, run this from the repository
root in Python.

```python
from casaubon.corpus import RULES, Rule
from casaubon.rulecheck import validate_rules

trial = RULES.copy()
trial["reverse"] = Rule(("suffered(word,human)",), "crucified(word,human)",
                        "Test the converse of cross.")
validate_rules(trial)
```

This raises `ValueError` with a cycle through `cross` and `reverse`.
Follow each arrow from premise to conclusion. The other way to derive
`suffered(word,human)` via `passion` remains available. A successful proof
via that rule or a direct grant could leave the cycle unvisited in backward
search. The graph check considers all alternatives before any grants.

Use ASCII letters and digits for identifiers, as in the Agda emitter.
Each rule needs a nonblank reason, a conclusion and a nonempty tuple or
list of distinct premises. The checker treats literal strings as exact
keys, so `union` and `!union` are separate vertices. Sharing a premise
between rules is fine. If several rules supply the same edge, the cycle
report uses the alphabetically first label.

The [validator](../../casaubon/rulecheck.py) accepts temporary symbols
outside the vocabulary. For corpus edits, run `python3 -m casaubon check`
for the independent literal and generated-text checks. See the
[Agda guide](../../agda/README.md) for regeneration and proof coverage.
