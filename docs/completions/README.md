# Which extra grants would suffice?

Run from the repository root with Python 3.10 or newer. Start with the
[Nestorius mapping](../../sources/04-ephesus/case.json) and offer three
possible local grants.

```sh
python3 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)'
```

The baseline is **OPEN**. The reply already supplies `god(word)`. There are
two inclusion-minimal ways to get the title.

* Add `born(word,mary,human)` and apply `title`.
* Add both `born(child,mary,human)` and `sameperson(child,word)`. Apply
  `birth` and then `title`. Removing either addition leaves the query open.

The longer answer matters even though a smaller one exists. Neither set
contains the other. These are **hypotheses**. No grant is written back to a
document or session.

## Inputs and results

The positional argument is the requested signed formula. Repeat `--doc` for
individual document keys, `--local` for fixed initial grants and
`--candidate` for possible additions. Each list defaults to empty. Use typed
formulas throughout, including `!` for a denial. Resolve phrases such as
“God suffered” to a subject and respect before searching. All inputs are
checked even when the target already follows. The search pools the selected
grants before closing them. To compare witnesses separately, run once per
document.

For compatibility, `--c` remains an explicit alias for `--candidate` even
when prices are supplied. Both `--c FORMULA` and `--c=FORMULA` can be
repeated. The abbreviations `--ca` and `--co` select `--candidate` and
`--cost`, respectively. For example, the second route to the title above
can be tried on its own.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --c 'born(child,mary,human)' --c='sameperson(child,word)'
```

```sh
# Two routes through cross and passion. Add --max-checks 1 to see a partial answer.
python3 -B -m casaubon.completions 'suffered(word,human)' --doc Nestorius \
  --candidate 'crucified(word,human)' --candidate 'sameperson(child,word)' \
  --candidate 'suffered(child,human)' --json

# Already supported through birth and title. The only solution adds nothing.
python3 -B -m casaubon.completions 'theotokos(mary)' --doc 431

# No solution. The child's birth alone lacks identity. The target is excluded.
python3 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(child,mary,human)' --candidate 'theotokos(mary)'

# A denial starts OPPOSED. Either alternative natural count yields BOTH.
python3 -B -m casaubon.completions '!count(naturalwills,one)' \
  --local 'count(naturalwills,one)' --candidate 'count(naturalwills,two)' \
  --candidate 'count(naturalwills,three)' --candidate 'count(personalwills,two)'
```

The suffering query starts OPEN. Either crucifixion alone or identity plus
the child's suffering suffices. In the last command the personal count has
no effect on natural counts. A new proof of the requested sign can coexist
with a proof of its opposite. The analyzer retains both, reports all clashes
by unsigned atom and never infers unrelated claims from a clash.

The Python entry point returns the same data as `--json`.

```python
from casaubon.completions import analyze

report = analyze("theotokos(mary)", ["sameperson(child,word)"],
                 local=["born(child,mary,human)", "god(word)"], docs=(), max_checks=1)
assert report["baseline"]["status"] == "open"
assert report["solutions"][0]["without"] == {"sameperson(child,word)": "open"}
assert not report["truncated"]
```

This pools the initial commitments in [case 10](../../sources/10-premises/dialogue.txt).
Each branch starts from those same commitments. The report records the
`target`, `documents`, `local`, normalized `candidates`, and `eligible`
search pool. Both `baseline` and each solution give a lowercase `status`,
`clashes` and `proof` lines keyed by available sign. Each solution also gives
the sorted `add` list and `without` verdicts for individual deletions. A
solution with `add: []` means the baseline already proves the sign, including
when both signs hold. An empty `solutions` list on its own establishes absence
of a solution only when `truncated` is false.

In the opening example, `god(word)` comes from the reply of Nestorius.
On UTF-8 stdout its proof begins `god(word)  ←  Nestorius · Reply`. On ASCII stdout
the same line begins `god(word)  <-  Nestorius * Reply`, with backslash
escapes for any other non-ASCII characters in the proof.

```sh
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.completions 'god(word)' --doc Nestorius
```

Baseline and solution proofs use this fallback, as do document citations
in explanations of opposed leaves.
For example, Latin-1 can represent the middle dot but lacks the arrow,
so the whole line uses the ASCII spelling. The priced trial below ends
with one checked subset. Removing the hypothetical birth leaves the
title OPEN.

```sh
PYTHONIOENCODING=latin-1 python3.12 -B -m casaubon.completions 'theotokos(mary)' \
  --doc Nestorius --candidate 'born(word,mary,human)' --cost 'born(word,mary,human)=5'
```

With `--json`, if stdout cannot encode the report, the command escapes
all non-ASCII characters using JSON escapes such as `\u2190` for the arrow.
Decoding restores the original Unicode proof strings returned by
`analyze()`, whether or not the trial includes prices.

When a fixed local grant directly opposes a missing premise,
`--explain-leaves` keeps its proof line verbatim. In this example the
hypothetical denial opposes the identity needed for `birth`. The title
itself remains OPEN in this fragment.

```sh
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.completions 'theotokos(mary)' \
  --local '!sameperson(child,word)' --explain-leaves
```

The command checks the complete text before writing it. ASCII cannot
represent the arrow in `!sameperson(child,word)  ←  initial local grant`,
so this example exits with status 2, reports the encoding problem on
stderr and leaves stdout empty. Adding `--json` preserves the arrow
through an escape. With `PYTHONIOENCODING=utf-8` the text shows it directly.
Removing the local grant leaves the identity OPEN and the text fits ASCII.

## Why can’t these grants complete the proof?

Try the blocked `title` step in [case 04](../../sources/04-ephesus/dialogue.txt)
with the child's human birth as the only hypothetical addition.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(child,mary,human)' --explain-blocks
```

The baseline is OPEN. Even with the child's birth, `birth` lacks
`sameperson(child,word)`. Thus `title` still lacks `born(word,mary,human)`.
The reply already grants `god(word)`. The denial `!theotokos(mary)` is
itself an unreachable leaf because no rule concludes it. Add
`--candidate 'sameperson(child,word)'` to reach the title. The denial
remains unreachable in this fragment.

```python
from casaubon.completions import analyze

title = "theotokos(mary)"
report = analyze(title, ["born(child,mary,human)"], docs=["Nestorius"],
                 max_checks=0, explain_blocks=True)
assert report["truncated"] and report["checked"] == 0
assert not report["blocks"][title]["reachable"]
assert report["blocks"][title]["leaves"] == ["sameperson(child,word)"]
assert report["blocks"]["!" + title]["leaves"] == ["!" + title]
```

The optional `blocks` field in Python and `--json` treats each sign as a
separate completion question with the same documents, locals and candidate
list. Each excludes itself as an addition and computes its own `eligible`
list. A fixed grant of either sign always stands. The two answers need
not describe a single trial.

For each sign, grant all its eligible candidates together. Adding grants
preserves derivations, so if this fails, every subset fails. When
`reachable` is true, `leaves` and `rules` are empty. Otherwise follow
every rule for the missing sign and recursively follow only its unmet
premises. Each rule appears once in declaration order with its `rule`
key, `conclusion` and `missing` premises. Sorted `leaves` are distinct
missing signs without a producing rule. Alternative routes may need
different leaves. The list is no prescription to grant them all.

This check uses at most two extra closures outside `max_checks`, even
at zero. It leaves `checked`, `truncated`, solutions and cost ranking
unchanged. Reachability alone gives no minimum or price. Failure supplies
neither a signed denial nor an Agda proof of non-derivability.

## Is a missing premise opposed?

For compatibility, every prefix from `--e` through `--explain-` still selects
`--explain-blocks` in both text and JSON. Try replacing `--explain-leaves`
below with `--explain` to list the missing premises without their verdicts
or opposite proofs.

```sh
python3.12 -B -m casaubon.completions '!healed(intellect)' \
  --candidate 'requires(intellect)' --doc 681 --explain-leaves
```

Run again without `--doc 681`. Both runs start with the target **OPEN**
and check one unsuccessful subset. The hypothetical maxim still needs
`!mind(word)` to apply [the healing rule](../../sources/12-gregory/README.md).
Without documents this leaf is **OPEN** in the selected fragment. With
[681](../../sources/07-wills/case.json) it is **OPPOSED**. The proof shows
the direct grant `mind(word)` from “Exposition, following the five synods”.

Opposing evidence neither prevents a hypothetical contradictory grant
nor establishes constructive impossibility. Add `--candidate '!mind(word)'`
to the command with 681. Granting both candidates derives `!healed(intellect)`
and leaves a clash on `mind(word)`. The denial is a trial assumption.

`--explain-leaves` includes `--explain-blocks`. In Python, pass
`explain_leaves=True` to `analyze`. Each Python or JSON block gains a
`leaf_evidence` mapping keyed by the missing signed formulas. Each entry
has `status` (`open` or `opposed`) and `opposite_proof` (one derivation as
lines, empty for `open`). Reachable signs have an empty mapping. Evidence
uses that sign’s full hypothetical pool, even at zero budget, without
additional closures or subset checks beyond the block explanation.

## Which explanation costs least?

For a hypothetical trial, price the Word's human birth at 5 and leave the
child's birth and personal identity at 1 each. These numbers express your
preferences for the trial. The source mapping supplies no prices.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)' --cost 'born(word,mary,human)=5'
```

The baseline stays OPEN. After seven checks the pair ranks first at cost 2.
The single grant costs 5. Add `--max-checks 2` to see only the single grant.
Its cost is the best seen so far and optimality is unproven. The search still
checks smaller sets first so every deletion verdict remains available.
Costs change only the ranking of the answers.

```python
from casaubon.completions import analyze

birth = "born(word,mary,human)"
pair = ["born(child,mary,human)", "sameperson(child,word)"]
report = analyze("theotokos(mary)", [birth, *pair], docs=["Nestorius"],
                 costs={birth: 5})
assert report["optimality_proven"] and report["best_cost"] == 2
assert [(s["cost"], s["add"]) for s in report["solutions"]] == [(2, pair), (5, [birth])]
```

Repeat `--cost 'FORMULA=N'` or pass a Python mapping. Each key must name
a supplied candidate with the same sign. Duplicate assignments after
normalization are errors. Use nonnegative integers, excluding booleans.
Unpriced candidates cost 1. The report's `costs` includes all candidates,
even ineligible ones. Each distinct addition costs its price once, including
when two rules use it. Documents, initial grants and rule steps are free.
Omit costs entirely to keep the original report and order.

All inclusion-minimal explanations found remain visible, ordered by total
cost, then size, then the sorted list of formulas. All entries matching
`best_cost` tie. Removing redundant grants cannot increase a nonnegative
total, so a cheapest sufficient set has an equally cheap minimal subset.
Redundant zero-cost supersets stay omitted. BOTH counts as sufficient.

`best_cost` is null when no solution was found. `optimality_proven` is true
only for a completed search with a solution, including an already established
target at cost 0. Every truncated report leaves optimality unconfirmed,
even if a zero-cost answer appeared, since ties may remain.

The Python API keeps exact integer totals. Both text and JSON commands
respect the interpreter's active decimal digit limit. If any price or
reported total exceeds it, the command exits with status 2 and writes a
diagnostic to stderr before printing any report. For example, at a limit
of 4,300 digits, a price of 4,300 nines fits but adding 1 requires 4,301
digits. Use the API for such totals. Serializing them to decimal JSON
is subject to the same limit.

## Search and limits

1. Compute [closure](../../casaubon/dialogue.py) on the documents and fixed
   locals. Follow every [rule](../../casaubon/corpus.py) backwards from the
   requested sign, stopping at already established signs. Visit each shared
   subgoal once. Only missing premises on these paths can be necessary in a
   new proof. Intersect them with the caller's candidates, removing duplicates
   and the requested sign itself after parsing. Existing grants stay in force.
2. Try nonempty subsets by increasing size, then lexicographically. Each
   trial calls `close()` with just those additions and the original context.
   The proof trace shows one derivation per available sign. The search finds
   sets of grants, so multiple derivations using the same set share an answer.
3. Keep a successful set exactly when every one-grant deletion failed to
   prove the sign. Each deletion already has a closure verdict from a smaller
   trial or the baseline. Adding grants never removes a derivation. If any
   proper subset worked, some one-grant deletion containing it would work too.
   This makes each reported set minimal even at a cutoff.

For *n* eligible grants there are at most 2^*n* − 1 nonempty trials.
`--max-checks` defaults to 4096 and accepts nonnegative integers. The baseline
is free. `checked` counts nonempty trials, including supersets. If the next
trial would exceed `max_checks`, the report marks `truncated` true. With zero
budget an empty pool is still complete. Increase the limit to finish an
incomplete search. OPEN and exhausted searches concern only the chosen
fragment. A signed denial is a claim. Constructive impossibility would
require a separate proof. These Python trials emit no Agda certificates.

## Reading the example

The [local account of Ephesus](../../sources/04-ephesus/README.md) identifies
[the two letters](https://www.papalencyclicals.net/councils/ecum03.htm).
Under `Nestorius`, “Reply on impassibility and the Marian title” grants
`god(word)`, `christotokos(mary)`, `!suffered(word,divine)` and
`!born(word,mary,divine)`. Treating preference for Christotokos as an
explicit denial of Theotokos would change OPEN to OPPOSED and both
successful trials to BOTH. The mapping leaves that denial out. Under
`431`, “Cyril II, union and birth” supplies identity, deity and the child's
human birth. Granting the title directly would hide those steps in the trace.
These readings use local mappings only. The linked edition was not consulted.
