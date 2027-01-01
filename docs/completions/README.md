# Which extra grants would suffice?

Nestorius prefers to call Mary *Christotokos*, Mother of Christ.
What would it take to argue from his reply to Cyril that she could
also be called *Theotokos*, Mother of God?

The argument turns on who was born of Mary. If Mary bore the Word
in his humanity and the Word is God, we can call her Mother of God.
The rule `title` captures this inference.

The [Nestorius mapping](../../sources/04-ephesus/case.json) gives us
four *grants*, claims we take as starting points on this reading of
the reply. Among them we find one of the two premises, that the Word
is God (`god(word)`). We also find a denial about the Word’s birth,
but it concerns his divinity and leaves his human birth unsettled.
With these grants and rules the question of *Theotokos* is **OPEN**.
Neither `theotokos(mary)` nor its denial follows.

What would count as evidence for the missing premise? A writer might
attribute the human birth directly to the Word. Or he might describe
the birth of a child and elsewhere identify that child with the Word.

The command keeps the reply’s grants fixed and offers three more as
**hypotheses**. Run it from the repository root with Python 3.10 or newer.

```sh
python3 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)'
```

The report shows `Baseline OPEN` and gives two answers marked
`Result SUPPORTED`. In both proofs, the line for `god(word)` cites
Nestorius’s reply. The proofs differ at the line for the Word’s human
birth.

* In the first proof, `born(word,mary,human)` is a `hypothetical local grant`.
  The rule `title` applies immediately.
* In the second, the rule `birth` attributes the child’s human birth
  to the Word. Here we supply two hypotheses, that Mary bore the child
  (`born(child,mary,human)`) and that the child and the Word are the
  same person (`sameperson(child,word)`).

Each `Without` line shows what happens when we withdraw one addition
from that answer. In every case the question returns to OPEN. Both
sets are therefore **inclusion-minimal**. The pair qualifies even
though a single grant suffices in the first proof. Neither set
contains the other.

If we have evidence for the child’s birth alone, the second proof
gives us a precise question to put to the reply. Where, if anywhere,
does Nestorius identify Mary’s child with the Word? We supplied that
identity in the trial, so we cannot cite the proof as evidence that
Nestorius affirmed it. No grant is written back to a document or session.

## Inputs and results

Put the claim to prove first. Use typed formulas throughout, prefixing
a denial with `!`. The sign tells us which side to prove. Resolve
phrases such as “God suffered” to a subject and respect before searching.
Repeat `--doc` for document keys, `--local` for fixed initial grants and
`--candidate` for possible additions. All three lists default to empty.
The search checks every input even if the claim already follows.
It pools the selected grants, so run once per document to compare
witnesses independently.

Try the second route alone using both forms of the repeatable alias,
`--c FORMULA` and `--c=FORMULA`. Even with prices, `--c` and `--ca`
select `--candidate`, while `--co` selects `--cost`.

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

With Nestorius the suffering question starts OPEN. Either crucifixion
alone (`cross`) or the child’s suffering with the same identity as
before (`passion`) suffices. In the last command, a personal count
cannot affect natural wills. Either alternative natural count proves
the requested denial while the original affirmation stands, hence
BOTH. The report lists all clashes by unsigned atom. No unrelated
claim follows from a clash.

Pool the speakers’ initial grants in [case 10](../../sources/10-premises/dialogue.txt)
and only identity is missing. Python returns the same data as `--json`.

```python
from casaubon.completions import analyze

report = analyze("theotokos(mary)", ["sameperson(child,word)"],
                 local=["born(child,mary,human)", "god(word)"], docs=(), max_checks=1)
assert report["baseline"]["status"] == "open"
assert report["solutions"][0]["without"] == {"sameperson(child,word)": "open"}
assert not report["truncated"]
```

Read `without` to see what happens when each addition in the sorted
`add` list is removed in turn. Here removing identity returns us to
the OPEN baseline. Each trial starts afresh from `documents` and
`local`. Alongside the `target`, the report gives normalized `candidates`
and the `eligible` search pool. The `baseline` and each solution give
lowercase `status`, `clashes` and `proof` lines keyed by available sign.

Compare the two title commands above. Cyril’s letter (`431`) already
proves the title, so the only solution has `add: []`. This also holds
when both signs follow initially. With Nestorius, the search excludes
the title itself and the child’s birth alone falls short. An empty
`solutions` list establishes failure with the offered candidates only
when `truncated` is false.

<details>
<summary>How proof lines appear on different terminals</summary>

The proof of the reply’s contribution begins
`god(word)  ←  Nestorius · Reply` on UTF-8 stdout and
`god(word)  <-  Nestorius * Reply` on ASCII stdout, with backslash
escapes for other non-ASCII characters.

```sh
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.completions 'god(word)' --doc Nestorius
```

Baseline and solution proofs and document citations for opposed
leaves use this fallback. Latin-1 can represent the middle dot but lacks
the arrow, so the whole line uses ASCII. The priced trial
checks one subset. Removing the hypothetical birth leaves the title OPEN.

```sh
PYTHONIOENCODING=latin-1 python3.12 -B -m casaubon.completions 'theotokos(mary)' \
  --doc Nestorius --candidate 'born(word,mary,human)' --cost 'born(word,mary,human)=5'
```

If stdout cannot encode a `--json` report, all non-ASCII characters
are escaped, including `\u2190` for the arrow. Decoding recovers the
Unicode proofs from `analyze()` with or without prices.

For a directly opposing fixed local grant, `--explain-leaves` keeps
the proof line verbatim. Here the denial opposes the identity needed
for `birth`, leaving the title OPEN.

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

</details>

## Why can’t these grants complete the proof?

In [case 04](../../sources/04-ephesus/dialogue.txt), the speaker who
uses Nestorius’s reply cannot apply `title`. Suppose we offer only
the child’s human birth. To ask which premise is still missing, add
`--explain-blocks` to the search.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(child,mary,human)' --explain-blocks
```

The baseline is OPEN, and the one trial fails. Under
`Hypothetical pool for theotokos(mary)`, the report names two missing
premises. Why does it list only one under `Unreachable leaves`?

Working back from `title`, we have `god(word)` from the reply and
still need `born(word,mary,human)`. We can go back one step further.
The rule `birth` would give us that premise if we could identify
Mary’s child with the Word. No rule supplies `sameperson(child,word)`,
so the search stops there. This is what makes the identity a *leaf*.
Adding `--candidate 'sameperson(child,word)'` completes the pair
from the opening example. The report treats the denial
`!theotokos(mary)` separately. It too is an unreachable leaf because
no rule concludes it.

In Python we can ask for the same explanation even if we set the
budget for trying subsets to zero.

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

How can the report identify the gap after zero subset checks?
For each sign, `blocks` in Python and `--json` tries all eligible
additions together. Adding grants preserves every derivation, so
if the whole pool fails, every subset fails. Both signs start with
the same documents, fixed locals and candidates. Each excludes
itself from its own `eligible` list. Fixed grants of either sign
stand, and the answers may describe different trials.

If `reachable` is true, `leaves` and `rules` are empty. Otherwise the
report follows every rule for the missing sign and continues through
unmet premises only. Each rule appears once in declaration order
with its `rule` key, `conclusion` and `missing` premises. The sorted
`leaves` list collects distinct missing signs no rule produces.
Different routes may need different leaves, so the list alone
cannot tell us which ones to grant together.

This check uses at most two extra closures outside `max_checks`, even
at zero. It leaves `checked`, `truncated`, solutions and cost ranking
unchanged. Reachability alone gives no minimum or price. Failure supplies
neither a signed denial nor an Agda proof of non-derivability.

## Is a missing premise opposed?

Gregory holds that what Christ has not assumed he has not healed.
What further premise would let us conclude that the human intellect
went unhealed?

```sh
python3.12 -B -m casaubon.completions '!healed(intellect)' \
  --candidate 'requires(intellect)' --doc 681 --explain-leaves
```

Run again without `--doc 681`. Both runs start with the target **OPEN**
and check one unsuccessful subset. Given the maxim,
[the healing rule](../../sources/12-gregory/README.md) still needs
`!mind(word)`, the claim that the Word did not assume a human mind.
With no documents that claim is **OPEN**. With
[681](../../sources/07-wills/case.json) it is **OPPOSED** because
“Exposition, following the five synods” grants `mind(word)` directly.

Add `--candidate '!mind(word)'` to the command with 681. Granting
both candidates derives `!healed(intellect)` and leaves a clash on
`mind(word)`. Gregory himself affirms that the Word assumed a human
mind. The denial belongs to the trial. Opposing evidence neither
prevents us from trying it nor establishes constructive impossibility.

For the gaps alone, replace `--explain-leaves` with `--explain`.
Every prefix from `--e` through `--explain-` selects `--explain-blocks`
in text and JSON, omitting leaf verdicts and opposite proofs.

`--explain-leaves` includes `--explain-blocks`. In Python, pass
`explain_leaves=True` to `analyze`. Each Python or JSON block gains a
`leaf_evidence` mapping keyed by the missing signed formulas. Each entry
has `status` (`open` or `opposed`) and `opposite_proof` (one derivation as
lines, empty for `open`). Reachable signs have an empty mapping. Evidence
uses that sign’s full hypothetical pool, even at zero budget, without
additional closures or subset checks beyond the block explanation.

## Which explanation costs least?

Suppose we price the Word’s human birth at 5 and the child’s birth
and personal identity at 1 each. These prices express the reader’s
preferences. The source mapping supplies none.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)' --cost 'born(word,mary,human)=5'
```

The baseline stays OPEN. After seven checks the pair ranks first at cost 2.
With `--max-checks 2` only the single grant appears, at cost 5.
That price is the best seen so far. Prices change only the ranking,
so the search still tries smaller sets first to check each deletion.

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
normalization are errors. Prices are nonnegative integers
excluding booleans. The report’s `costs` covers even ineligible
candidates, defaulting to 1 per unpriced candidate. Each distinct
addition costs its price once however often used. Documents, initial
grants and rule steps are free. Omit costs for the original report
and order.

All inclusion-minimal explanations found remain visible, ordered by total
cost, then size, then the sorted list of formulas. All entries matching
`best_cost` tie. Removing redundant grants cannot increase a nonnegative
total, so a cheapest sufficient set has an equally cheap minimal subset.
Redundant zero-cost supersets stay omitted. BOTH counts as sufficient.

`best_cost` is null when no solution was found. `optimality_proven` is true
only for a completed search with a solution, including an already established
target at cost 0. Every truncated report leaves optimality unconfirmed,
even if a zero-cost answer appeared, since ties may remain.

Python keeps exact integer totals, but decimal JSON serialization
and both command formats respect the interpreter’s active digit limit.
At a limit of 4,300 digits, a price of 4,300 nines fits but adding 1
requires 4,301 digits. If any price or reported total exceeds the
limit, the command exits with status 2 and a diagnostic on stderr
before printing a report. Use the Python API for such totals.

## Search and limits

1. Compute everything that follows from the documents and fixed locals,
   their [closure](../../casaubon/dialogue.py). Work backwards through
   every [rule](../../casaubon/corpus.py) for the requested sign, stopping
   at established signs and visiting shared goals once. Only missing
   premises on these paths can be necessary. Keep matching candidates,
   excluding duplicates and the target itself after parsing.
2. Try nonempty subsets by increasing size, then lexicographically.
   Each call to `close()` adds just that subset to the original grants.
   The trace shows one derivation per available sign. Different proofs
   using the same additions share an answer.
3. Keep a successful set exactly when every single deletion loses the
   requested sign. Each deletion was checked earlier, at baseline or
   in a smaller trial. If any smaller subset worked, we could remove
   one grant outside it and keep its proof. Every reported set is therefore
   inclusion-minimal even at a cutoff.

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
In `431`, “Cyril II, union and birth” supplies the child’s human birth,
the Word’s divinity and the identity that connects them. Granting
the title directly would hide those steps in the trace.

Under `Nestorius`, “Reply on impassibility and the Marian title”
grants `god(word)`, `christotokos(mary)`, `!suffered(word,divine)` and
`!born(word,mary,divine)`. That last denial concerns a divine birth,
whereas both trials concern a human birth. Reading the preference
for *Christotokos* as an explicit denial of *Theotokos* would change
OPEN to OPPOSED and both successful trials to BOTH. The local mapping
leaves that denial out.

This comparison uses the local mappings and notes only. The linked
edition was not consulted.
