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
