# Trace the rules behind one signed question

In Leo’s Letter 28 to Flavian (V, opening paragraph), the Son
of God “is said to have been crucified and buried”.
Cyril of Alexandria asks his readers to confess that
“the Word of God suffered in the flesh and was crucified in the
flesh” (Twelve Anathemas, 12).
If we cite each passage separately for the Word’s suffering in the
flesh, how much of the argument must we supply ourselves?

On the [reading in case 04](../../sources/04-ephesus/README.md#god-suffered),
we identify the Son of God with the Word. Leo goes on to contrast
human weakness with divinity. We use his reference to suffering
there only to identify the respect in which the Word was crucified.
In the [local mappings](../../sources/04-ephesus/case.json) our
only starting claim, or *grant*, for Leo is that the Word was
crucified in his humanity. In Cyril’s confession we take “in the flesh”
to qualify both events in that same respect, so we grant both
suffering and crucifixion.

This difference gives us a way to test the rule `cross`, which lets us infer
suffering from crucifixion. We first trace the possible arguments for
`suffered(word,human)`, the claim that the Word suffered in his humanity. We
then ask which premises each passage supplies. If a passage already gives us
the conclusion, we should be able to withhold `cross` and still establish it.

From the repository root, run the loop to see the rules, then the
two `source` commands to see one proof for each passage.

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

The loop prints the same conclusion to the left of `<-` twice.
To the right of each arrow are the rule, its premises, and the
reason for the inference. The two lines offer **alternative**
arguments. For `cross` we need only `crucified(word,human)`.
For `passion` we need **both** the identification of Mary’s child
with the Word and the child’s suffering in his humanity. All three
premises appear together in `leaves` because no rule supplies them.
Neither argument requires all three.

Both `source` commands report `SUPPORTED` with all rules available.
In the proof for `Leo28`, the line beginning `suffered(word,human)  ←  cross`
names the inference. The indented line beneath it traces the premise
`crucified(word,human)` back to Leo’s opening paragraph. For
`Cyril12`, the line beginning `suffered(word,human)  ←  Cyril12` takes us
straight to the first clause of the confession. The proof stops
there even though `cross` could also give us the same conclusion.

Seeing `cross` in Leo’s proof tells us how one argument works.
To find out whether **every** argument from Leo’s grant needs it,
the sensitivity guide makes a separate comparison. We keep each
passage’s grants fixed and withhold only `cross`. Leo’s sole grant,
crucifixion, supplies neither premise of `passion`. The answer for
`Leo28` becomes `OPEN` because neither suffering nor its denial
follows in this fragment. For `Cyril12` the direct grant survives,
so the answer remains `SUPPORTED`. We would get the same result
for Leo if we counted his reference to suffering as a separate
assertion of it.

A reader who takes Leo’s “is said” as mere report can reach
`OPEN` by a different route, even with `cross` available.
We can tell the two reasons for `OPEN` apart by asking about
crucifixion itself. Withholding the rule leaves us free to cite
Leo for it. On the report reading we have withdrawn the very
premise that would let us do so.

## Contract and limits

* `validate_rules`, `dependencies`, and `diagnose_rules` require a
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

For suffering, both rules lead straight back to leaves. For
`theotokos(mary)`, the claim that Mary is Mother of God, one
premise is itself a conclusion. In `dependencies(RULES, "theotokos(mary)").routes`,
the entry for `theotokos(mary)` gives the two premises of `title`,
`born(word,mary,human)` and `god(word)`. Looking up
`born(word,mary,human)` takes us back one more step to `birth`.

Read forwards, the chain begins with three claims in layer 0.
Mary bore the child in his humanity, the Word is God, and the
child is the Word. From the birth and the identity, `birth` gives
the Word’s human birth in layer 1. The rule `title` combines that conclusion
with `god(word)` from layer 0 to give Mary’s title in layer 2.

## Audit all rules without changing them

Suppose a single rule required all the premises of both `birth`
and `title`. It would ask us to supply the Word’s human birth
even though we could already infer it from two other premises.
The audit lets us distinguish recovering that premise from finding
another way to reach the title.

From the repository root, audit the shared rules, then a copy with
this hypothetical rule added under the label `trial`.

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
  `jointnotsole`, and `jointson` deliberately draw different conclusions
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
