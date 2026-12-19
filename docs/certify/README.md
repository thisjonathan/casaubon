# Trace a session answer

Run this from the repository root to follow [case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10)
into [Sessions.agda](../../agda/Sessions.agda).

```sh
python3.12 -B - <<'PY'
from casaubon.certify import session_trace
from casaubon.dialogue import examples

source, answers = session_trace(examples())
a = next(a for a in answers if a.note == "04-ephesus/dialogue.txt line 10, C")
print(a.scope, a.name, a.query, a.verdict, a.left, a.right)
for step in a.lemmas:
    print(step.name, step.literal, step.constructor, step.grant,
          step.premises, step.excluded, step.blocked)
PY
```

The first line is `Scope-9 answer-29 theotokos(mary) supported proof-8 absent-9`.
Search within that scope for `answer-29 = proof-8 , absent-9`. Follow
`proof-8` through `rule-title` to `proof-5` and `proof-7`. The former
uses `rule-birth` and already serves the preceding question. Look up
`from-431-1`, `from-431-3` and `from-431-2` in [Councils.agda](../../agda/Councils.agda)
and compare [431, Cyril II, union and birth](../../sources/04-ephesus/case.json).
The editors leave the title out of the direct grants to expose the argument.
Granting it directly would bypass both rules for this answer.

## Reading the records

`session_trace(samples, module="Sessions")` consumes the same finite
[rows and validation rules](../certificates/README.md) as `sessions` once.
It returns the identical source string and a tuple of immutable `AnswerTrace`
records in input order. Invalid verdicts still raise a numbered `ValueError`.

* `number` is the one-based sample index. `scope` and `name` locate the
  declaration inside the chosen module. `documents` and `assumptions` are
  sorted and deduplicated. Equal grants share a scope even across speakers
  or intervening samples. Repeated questions retain separate answers.
  `query`, `verdict` and `note` preserve the row text before comment formatting.
* `left` names the obligation for the signed query and `right` for its opposite.
  A proof of a denial derives a signed claim. An absence lemma maps any
  derivation of its literal to the empty type. OPEN (`unsettled` in Agda)
  requires two absence lemmas within this fragment.
* `lemmas` contains each reachable `LemmaTrace` once in declaration order.
  Resolve its `name` within the scope. Its `literal` includes the sign.
  A direct `constructor` uses a `grant` such as `read-431` or `input-1`
  (first sorted local assumption). Applied `rule-*` constructors use
  `premises` in argument order. For absence, `constructor` is `None`.
  `excluded` lists impossible local and book constructors. Each `blocked`
  pair names a rule and the absence lemma for its first impossible premise.

The trace covers explicit proof dependencies, including reused declarations.
It omits unused search branches, alternative proofs and general type definitions.
Keep the whole Grants context when inspecting absence. A list of used grants
alone cannot reconstruct it. Names can change with sample or registry order.
Local assumptions are hypothetical unless independently established.
Forward closure and backward search share mappings and acyclic rules and can
select different witnesses. Agda checks the emitted contexts. It does not
validate the trace, transcript attribution, translations or historical readings.
See the [proof guide](../../agda/README.md) for verification.
