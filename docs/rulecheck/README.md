# Trace the rules behind one signed question

Leo and Cyril both speak of the Word’s crucifixion. Must we infer
from it that the Word suffered in the flesh?

From the repository root, compare the possible routes in [case 04](../../sources/04-ephesus/README.md#god-suffered)
with the proof each `source` command selects.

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

The loop prints the conclusion to the left of `<-` and the rule,
premises and reason to the right.
`cross` needs only the Word’s crucifixion in his humanity. The
alternative, `passion`, needs **both** the child’s suffering in his
humanity and his identity with the Word. The three `leaves` are claims
no rule supplies. Neither argument needs all three.

Both `source` commands report `SUPPORTED` with all rules available.
The sensitivity guide tests necessity by **withholding `cross` while
keeping each passage’s starting claims fixed**. The [local mappings](../../sources/04-ephesus/case.json)
show why the answers then diverge.

`Leo28` (Letter 28, V, opening paragraph) grants only crucifixion.
Without `cross`, suffering becomes `OPEN` in this fragment because
Leo’s excerpt supplies neither premise of `passion`. Reading “is said”
as mere report would also leave it open by withholding the grant
even with `cross` available.

`Cyril12` (Twelve Anathemas, 12) grants both suffering and crucifixion.
Although `cross` applies here too, the proof cites suffering directly
from the first clause. It survives the omission.

## Contract and limits

* `validate_rules`, `dependencies` and `diagnose_rules` require a
  `collections.abc.Mapping` from labels to rule records. An iterator
  of labels or any other nonmapping raises `ValueError` with
  `rules must be a mapping` before label or query checks.
* `dependencies(rules, query)` runs [whole-graph validation](../rules/README.md)
  first. Even a disconnected cycle raises `ValueError`. Supply an exact
  nonblank string. The function accepts temporary vocabulary without
  parsing or type checking. Ask separately for the opposite sign.
  A signed denial differs from a proof that no derivation exists.
* `RuleGraph.routes` groups reachable rules by conclusion, then by
  label in lexical order, preserving premise order. The finite mapping
  bounds traversal. Shared branches appear once, retaining distinct
  labels even for identical premises without expanding proof combinations.
* `layers[0]` is `leaves`. Each conclusion sits one layer above its
  deepest premise across all alternatives. Routes follow layer order,
  with literals sorted lexically within layers. A query with no producing
  rule is its own sole leaf with empty routes, even outside the graph
  or with an empty mapping as in `dependencies({}, query)`.

The graph is identical for both passages because `dependencies`
takes no grants. It computes no verdict or minimal support and emits
no certificate. See [provenance](../provenance/README.md) for enabled
proofs and [Agda coverage](../../agda/README.md#what-the-check-establishes)
for emitted contexts.

For `theotokos(mary)` (Mother of God), follow `title` back to
`born(word,mary,human)` and `god(word)`. Look up that birth as a
conclusion in turn. From the child’s human birth and his identity
with the Word, `birth` gives the Word’s human birth in layer 1.
Since the Word is God, `title` gives Mary’s title in layer 2.

## Audit all rules without changing them

From the repository root, audit the shared rules, then a copy with
`trial` added. This hypothetical rule requires the premises of both
`birth` and `title` to reach Mary’s title.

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

Each `RuleAudit` dictionary answers a separate question.

* `duplicate_bodies` maps each shared set of exact premises, sorted
  into a tuple, to its labels in lexical order. Reasons play no part.
  The 61 rules have 26 shared bodies. To identify duplicate
  implications, compare conclusions.
  In [case 13](../../sources/13-procession/README.md), `jointfather`,
  `jointnotsole` and `jointson` deliberately draw different conclusions
  from one premise. Repetition inside a rule still fails validation.
* `redundant_premises[label, premise]` shows how to recover one
  premise from the rest. In `trial`, `birth` restores `born(word,mary,human)`.
  Deriving the title alone would leave the birth unexplained.
* `alternatives[label]` gives a proof of the conclusion from the full
  set of premises. With the Word’s birth given, `title` alone replaces
  `trial`. Neither `cross` nor `passion` suffices given only the other’s
  premises.

Both derivation checks omit the tested label and start afresh.
Two identical rules can each replace the other, so deleting all
flagged rules together can lose conclusions. To replay a success,
follow the returned labels in order, checking every premise before
adding each conclusion. Shared steps appear once.

After whole-graph validation, each rule and each premise occurrence
takes at most one forward pass in prerequisite order and one backward
pass to retain relevant steps. The first enabled label in lexical
order wins at each derived literal. The audit reports one witness
per success, with no shortest-path guarantee or truncation of findings.
A missing key means failure with those assumptions and rules. It
supplies neither a signed denial nor an Agda impossibility proof.

The [431](../../sources/04-ephesus/case.json) mapping leaves Mary’s title
to inference from Cyril II on union and birth. Granting it directly would bypass
both steps without affecting the audit, which uses no document grants
and changes no proof selection or generated contexts.
