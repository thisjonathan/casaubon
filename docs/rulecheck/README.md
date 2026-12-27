# Trace the rules behind one signed question

From the repository root, run this example from [case 04](../../sources/04-ephesus/README.md#god-suffered).

```sh
python3.12 -B - <<'PY'
from casaubon.corpus import RULES
from casaubon.rulecheck import dependencies

query = "suffered(word,human)"
graph = dependencies(RULES, query)
for conclusion, choices in graph.routes.items():
    for label, premises in choices.items():
        print(conclusion, "<-", label, premises, RULES[label].reason)
assert graph.leaves == ("crucified(word,human)", "sameperson(child,word)",
                        "suffered(child,human)")
assert graph.layers == (graph.leaves, (query,))
assert dependencies(RULES, "!" + query).layers == (("!" + query,),)
PY
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
```

Read the labels for a conclusion as alternatives. Each label requires **all**
its premises in the tuple. Here `cross` requires only crucifixion, while
`passion` requires personal identity and the child's suffering. The leaves
collect the endpoints of both routes. No single route requires all three.

Compare the [local mappings](../../sources/04-ephesus/case.json).
`Leo28` (Letter 28, V, opening paragraph) grants crucifixion, enabling
`cross`. Treating “is said” as a report alone would withhold that grant
and leave the question open in this fragment. `Cyril12` (Twelve Anathemas,
12) already grants the queried suffering directly. The structural graph
stays the same in both cases. The source commands show the selected proofs.

## Contract and limits

* `validate_rules`, `dependencies` and `diagnose_rules` accept a
  `collections.abc.Mapping` from rule labels to rule records. An empty
  mapping is valid, so `dependencies({}, query)` leaves the query as its
  sole leaf. An iterator of labels cannot supply the corresponding records.
  The shared validator rejects any nonmapping with `ValueError` and the
  message `rules must be a mapping` before reading labels or checking the query.
* `dependencies(rules, query)` runs [whole-graph validation](../rules/README.md)
  first. Even a disconnected cycle raises `ValueError`. Use an exact nonblank
  string. The function accepts temporary vocabulary without parsing or type
  checking it. Ask separately for the opposite sign. A signed denial differs
  from a proof that a derivation is impossible.
* The returned `RuleGraph.routes` groups every reachable rule by conclusion,
  then by label in lexical order. Premises retain their declared order.
  Follow a premise by looking it up as another conclusion. Shared subgraphs
  occur once, and distinct labels survive even for identical premises.
* `layers[0]` is `leaves`. Each conclusion is one layer above its deepest
  premise across **all** alternatives, even when a shorter route exists.
  Literals sort lexically within each layer. Routes follow layer order.
  For `theotokos(mary)`, `birth` produces the intermediate birth in layer 1
  and `title` gives the query in layer 2. A query without a producing rule
  is its own sole leaf and has empty routes, even outside the graph.
* The traversal uses the finite rule mapping as its bound and keeps all
  reachable labels without expanding combinations of proofs. It selects
  no grants, computes no verdict or minimal support, and emits no certificate.
  See [provenance](../provenance/README.md) for enabled proofs and
  [Agda coverage](../../agda/README.md#what-the-check-establishes) for emitted contexts.

## Audit all rules without changing them

Run this from the repository root. The first audit uses the shared rules.
The second adds a hypothetical rule to a copy. It asks for both the inputs
of `birth` and the birth that those inputs already establish.

```sh
python3.12 -B - <<'PY'
from casaubon.corpus import RULES, Rule
from casaubon.rulecheck import diagnose_rules

audit = diagnose_rules(RULES)
print(audit.duplicate_bodies[("jointorigin(spirit,father,word)",)])
assert not audit.redundant_premises and not audit.alternatives

birth, title = RULES["birth"], RULES["title"]
trial = RULES.copy()
trial["trial"] = Rule((*birth.premises, *title.premises), title.conclusion,
                      "Hypothetical extra requirements for the title.")
report = diagnose_rules(trial)
assert report.redundant_premises["trial", birth.conclusion] == ("birth",)
assert report.alternatives["trial"] == ("title",)
PY
```

Read the three dictionaries in `RuleAudit` independently.

* `duplicate_bodies` maps a sorted tuple of exact premises to all labels
  sharing it, in lexical order. Premise order and reasons do not affect
  grouping. Compare conclusions to identify duplicate implications.
  The 61 corpus rules have 26 shared bodies. For example, `jointfather`,
  `jointnotsole` and `jointson` intentionally draw three different
  conclusions from the same [case 13](../../sources/13-procession/README.md)
  premise. Repeating a premise **inside** a rule still fails validation.
* `redundant_premises[label, premise]` gives a derivation of that premise
  assuming just the remaining premises. In the trial, `birth` restores
  `born(word,mary,human)`. Merely obtaining the conclusion by some other
  route would leave the missing premise unaccounted for.
* `alternatives[label]` gives a derivation of the conclusion assuming
  the entire original body. The trial therefore needs only `title`.
  In contrast, neither `cross` nor `passion` follows from the other's
  inputs alone. Use `dependencies` above to see both structural routes.

For either derivation, omit the tested label and start with the specified
hypothetical assumptions. Read the returned labels in order, checking **all**
premises before adding each conclusion. A shared step occurs once. Every
trial starts afresh. Two identical rules can each replace the other, so
deleting all flagged rules together can lose conclusions.

The audit validates the whole graph and uses no document grants. For
[431](../../sources/04-ephesus/case.json) the local mapping of Cyril II,
union and birth, deliberately leaves the title to inference. Granting it
directly would bypass the two steps in that context without changing the
audit. The audit changes no proof selection or generated contexts.

Each rule and each premise occurrence costs at most one forward pass in
validated prerequisite order and a backward pass to retain relevant steps.
The first enabled label in lexical order wins at each derived literal.
The finite graph bounds the search. There is no truncation of findings,
but each success has just one witness, with no shortest-path guarantee.
A missing key means that trial failed with those exact seeds and rules.
It gives neither a signed denial nor an Agda impossibility proof.
