# Which extra grants would suffice?

Nestorius prefers to call Mary *Christotokos*, Mother of Christ.
What would it take to argue from his reply to Cyril that she could
also be called *Theotokos*, Mother of God?

The [mapping of Nestorius’s reply](../../sources/04-ephesus/case.json)
records four *grants*, claims the editor takes the reply to warrant.
One of them, `god(word)`, tells us that the Word is God. The rule
`title` also requires that Mary gave birth to the Word in his humanity.
The denial about his birth concerns his divinity alone. With his human
birth unsettled, *Theotokos* remains **OPEN** under these rules.
Neither `theotokos(mary)` nor its denial follows from the four grants.

What evidence would fill the gap? We might find a passage attributing
the human birth directly to the Word. If a passage tells us only that
Mary bore the child, we would also need grounds for identifying that
child with the Word.

The command keeps the four grants fixed and tries combinations
of these three **hypotheses**. Run it from the repository root
with Python 3.10 or newer.

```sh
python3 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)'
```

The report gives two ways to get from `Baseline OPEN` to
`Result SUPPORTED`. Both proofs cite Nestorius’s reply for `god(word)`.
They differ in how they establish the Word’s human birth.

* In the first proof, `born(word,mary,human)` is a `hypothetical local grant`.
  The rule `title` applies immediately.
* In the second, we supply the child’s human birth
  (`born(child,mary,human)`) and the identity of the child with
  the Word (`sameperson(child,word)`). The rule `birth` lets us
  attribute that birth to the Word.

Why does the report include the pair when a single grant suffices?
Each `Without` line shows what happens when we withdraw one addition
from that answer. In every case the question returns to OPEN.
Neither member of the pair can do the work of both, and the grant
that suffices on its own lies outside the pair. Both sets are
**inclusion-minimal**.

If we have evidence for the child’s birth alone, the second proof
gives us a precise question to put to the reply. Where, if anywhere,
does Nestorius identify Mary’s child with the Word? We supplied that
identity in the trial, so we cannot cite the proof as evidence that
Nestorius affirmed it. No grant is written back to a document or session.

## Inputs and results

To try the second argument alone, offer just the two premises
for `birth` alongside Nestorius’s reply. Put the claim to prove
first. Use typed formulas throughout, prefixing a denial with
`!`. The sign tells us which side to prove. For “God suffered”,
first specify who suffered and in what respect.

Repeat `--doc` for document keys, `--local` for fixed initial grants,
and `--candidate` for possible additions. All three lists default to
empty. The search checks every input even if the claim already follows.
It pools the selected grants, so run once per document to compare
witnesses independently.

This command uses both forms of the repeatable alias,
`--c FORMULA` and `--c=FORMULA`. Even with prices, `--c` and `--ca`
select `--candidate`, while `--co` selects `--cost`.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --c 'born(child,mary,human)' --c='sameperson(child,word)'
```

Does the argument about birth carry over to suffering? The first
command below compares an argument from the child’s suffering with one
from the Word’s crucifixion. The remaining examples show how to
read the report when the claim already follows, when no addition
suffices, and when the initial grants oppose the claim.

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

With Nestorius’s reply alone, the Word’s human suffering is OPEN.
The rule `passion` lets us attribute the child’s suffering to the
Word once we identify the two. If we grant that the Word was
crucified in his humanity, `cross` establishes his suffering without
that identification.

Add `--json` to the two middle commands to see which list is empty.
With Cyril’s letter (`431`), the only solution has `add: []`
because the title already follows. The same holds if both signs
follow initially. With Nestorius, the search excludes the title
itself as a candidate and the child’s birth alone falls short.
The empty `solutions` list establishes failure with the offered
candidates only because `truncated` is false.

In the last command we grant one natural will and ask for a proof
of the denial, so the denial starts OPPOSED. Exact counts exclude
one another only when they count the same thing. Two personal wills
tell us nothing here about the number of natural wills. Either two
or three natural wills suffice to rule out one, while the original
affirmation stands. The verdict is BOTH. The report lists all
clashes by unsigned atom. No unrelated claim follows from a clash.

In [the dialogue about pooled premises](../../sources/10-premises/dialogue.txt)
(case 10), A grants the child’s human birth and B grants the Word’s
divinity. Would identifying the child with the Word let either
speaker prove Mary’s title? Even with that addition, the title
follows only when we pool their grants. We can check the pooled
argument with the Python function `analyze`, which returns the
same data as `--json`.

```python
from casaubon.completions import analyze

report = analyze("theotokos(mary)", ["sameperson(child,word)"],
                 local=["born(child,mary,human)", "god(word)"], docs=(), max_checks=1)
assert report["baseline"]["status"] == "open"
assert report["solutions"][0]["without"] == {"sameperson(child,word)": "open"}
assert not report["truncated"]
```

Removing identity returns the pooled question to its OPEN baseline.
The field `without` records the verdict for each single deletion from
the sorted `add` list. Each trial starts afresh from `documents` and
`local`. Alongside the `target`, the report gives the normalized
`candidates` and the `eligible` candidates the search can use.
The `baseline` and each solution give a lowercase `status`, a list
of `clashes`, and `proof` lines keyed by available sign.

<details>
<summary>How proof lines appear on different terminals</summary>

The proof line citing Nestorius for the Word’s divinity begins
`god(word)  ←  Nestorius · Reply` on UTF-8 stdout and
`god(word)  <-  Nestorius * Reply` on ASCII stdout, with backslash
escapes for other non-ASCII characters.

```sh
PYTHONIOENCODING=ascii python3.12 -B -m casaubon.completions 'god(word)' --doc Nestorius
```

Baseline and solution proofs and document citations for opposed
leaves use this fallback. Latin-1 can represent the middle dot but lacks
the arrow, so the whole line uses ASCII. The priced trial below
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

The command checks the complete text before writing it. Because of
the arrow in `!sameperson(child,word)  ←  initial local grant`, this
example exits with status 2, reports the encoding problem on stderr,
and leaves stdout empty. Adding `--json` preserves the arrow through
an escape. With `PYTHONIOENCODING=utf-8` the text shows it directly.
Removing the local grant leaves the identity OPEN and the text fits ASCII.

</details>

## Why can’t these grants complete the proof?

In [the Ephesus dialogue](../../sources/04-ephesus/dialogue.txt)
(case 04), `N by title` fails with Nestorius’s reply alone. If we
offer only the child’s human birth, `--explain-blocks` shows where
the argument still stops.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(child,mary,human)' --explain-blocks
```

The baseline is OPEN, and the one trial fails. Under
`Hypothetical pool for theotokos(mary)`, two rules each lack a
premise. Why does only one claim appear under `Unreachable leaves`?

The premise missing from `title` is `born(word,mary,human)`. We
could infer it by `birth` if we knew that Mary’s child was the Word.
No rule supplies that identity, so `sameperson(child,word)` is the
*leaf* where the search stops. Adding `--candidate 'sameperson(child,word)'`
completes the pair from the opening example. The report considers
the denial `!theotokos(mary)` separately. It too is an unreachable
leaf because no rule concludes it.

We can locate a gap like this without trying subsets one by one.
Adding grants preserves every derivation. If even the full set of
eligible additions fails to establish the title, every subset must
fail too. In Python we can therefore ask for the same explanation
with a budget of zero for subset trials.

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

To compute `blocks` in Python and `--json`, the search tries all
eligible additions together for each sign. Both signs start with
the same documents, fixed local grants, and candidates. Each excludes
itself from its own `eligible` list. Fixed grants of either sign
stand, but the two lists can differ, so the answers may describe
different trials.

If `reachable` is true, `leaves` and `rules` are empty. Otherwise the
report follows every rule for the missing sign and continues through
unmet premises only. Each rule appears once in declaration order
with its `rule` key, `conclusion`, and `missing` premises. The sorted
`leaves` list collects distinct missing signs no rule produces.
Different routes may need different leaves, so the list alone
cannot tell us which ones to grant together.

Computing what follows from each pool takes at most two extra
closures in all. These fall outside `max_checks`, even at zero,
and leave `checked`, `truncated`, solutions, and cost ranking
unchanged. Reachability alone gives no minimum or price. Failure
supplies neither a signed denial nor an Agda proof of non-derivability.

## Is a missing premise opposed?

When a proof stops at a missing premise, we may have evidence
against that premise. Gregory holds that what Christ has not
assumed he has not healed. To conclude that the human intellect
went unhealed, [the healing rule](../../sources/12-gregory/README.md)
requires both this maxim (`requires(intellect)`) and the claim
that the Word did not assume a human mind (`!mind(word)`).

If we offer only the maxim, what evidence bears on the missing
claim? The option `--explain-leaves` shows whether we have grounds
for its opposite. To see what the Third Council of Constantinople
contributes, run the command with [681](../../sources/07-wills/case.json)
and again without `--doc 681`.

```sh
python3.12 -B -m casaubon.completions '!healed(intellect)' \
  --candidate 'requires(intellect)' --doc 681 --explain-leaves
```

Both runs start with the target **OPEN** and check one unsuccessful
subset. The difference appears in the verdict on `!mind(word)`.
With no documents that claim is **OPEN**. With `681` it is
**OPPOSED** because “Exposition, following the five synods” grants
`mind(word)` directly.

Does that opposition prevent us from trying the missing premise?
Add `--candidate '!mind(word)'` to the command with 681. Granting
both candidates derives `!healed(intellect)` and leaves a clash on
`mind(word)`. The opposing evidence does not establish constructive
impossibility. Gregory himself affirms that the Word assumed a human
mind. The denial belongs to the trial.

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

With Nestorius’s reply we need only one more grant to establish
Mary’s title. But we might more readily accept the two premises
of `birth` than its conclusion. To express that preference, suppose
we price the Word’s human birth at 5 and the child’s birth and
personal identity at 1 each. The source mapping supplies no prices.

```sh
python3.12 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)' --cost 'born(word,mary,human)=5'
```

The baseline stays OPEN. After seven checks the pair ranks first at
cost 2. With `--max-checks 2` only the single grant appears, at cost 5.
Prices change only the ranking. The search still tries smaller sets
first to check each deletion, so it has yet to try the pair at that
cutoff. The price of 5 is only the best seen so far.

In Python, `optimality_proven` distinguishes a confirmed minimum
from a provisional result.

```python
from casaubon.completions import analyze

birth = "born(word,mary,human)"
pair = ["born(child,mary,human)", "sameperson(child,word)"]
report = analyze("theotokos(mary)", [birth, *pair], docs=["Nestorius"],
                 costs={birth: 5})
assert report["optimality_proven"] and report["best_cost"] == 2
assert [(s["cost"], s["add"]) for s in report["solutions"]] == [(2, pair), (5, [birth])]
```

To set prices, repeat `--cost 'FORMULA=N'` or pass a Python mapping.
Each key must name a supplied candidate with the same sign. Duplicate
assignments after normalization are errors. Prices are nonnegative
integers excluding booleans. The report’s `costs` covers even ineligible
candidates and assigns 1 to each unpriced candidate. We pay for each
distinct addition once however often we use it. Documents, initial
grants, and rule steps are free. Omit costs for the original report
and order.

Could we miss a cheaper proof by keeping only inclusion-minimal
sets? Removing a redundant grant cannot increase a nonnegative
total. We can keep removing such grants from a cheapest sufficient
set until we reach an equally cheap minimal subset. Redundant
supersets that tie because the extra grants cost zero stay omitted.
A verdict of BOTH counts as sufficient because the requested sign
follows.

The report lists every inclusion-minimal explanation found, ordered
by total cost, then size, then the sorted list of formulas. All entries
matching `best_cost` tie. If the search found no solution, `best_cost`
is null. The report sets `optimality_proven` to true only for a
completed search with a solution, including an already established
target at cost 0. Every truncated report leaves optimality unconfirmed,
even if a zero-cost answer appeared, since ties may remain.

Python keeps exact integer totals, but decimal JSON serialization
and both command formats respect the interpreter’s active digit limit.
At a limit of 4,300 digits, a price of 4,300 nines fits but adding 1
requires 4,301 digits. If any price or reported total exceeds the
limit, the command exits with status 2 and a diagnostic on stderr
before printing a report. Use the Python API for such totals.

## Search and limits

A cutoff can hide a cheaper answer. Could it also make a redundant
grant look necessary? The answer depends on the order of the trials.

1. The search first computes everything that follows from the
   documents and fixed local grants, their [closure](../../casaubon/dialogue.py).
   It works backwards through every [rule](../../casaubon/corpus.py)
   for the requested sign, stopping at established signs and
   visiting shared goals once. Only missing premises on these paths
   can be necessary. The search keeps matching candidates, excluding
   duplicates and the target itself after parsing.
2. The search tries nonempty subsets by increasing size, then
   lexicographically. Each call to `close()` adds just that subset
   to the original grants. The trace shows one derivation per
   available sign. Different proofs using the same additions share
   an answer.
3. A successful set qualifies exactly when every single deletion
   loses the requested sign. The verdict for each deletion comes
   from the baseline or a smaller trial. If any proper subset worked,
   we could remove one grant outside it and keep its proof. So every
   reported set is inclusion-minimal even at a cutoff.

For *n* eligible grants there are at most 2^*n* − 1 nonempty trials.
`--max-checks` defaults to 4096 and accepts nonnegative integers.
The baseline is free. The field `checked` counts nonempty trials,
including supersets of successful sets. If the next trial would
exceed `max_checks`, the report marks `truncated` true. With zero
budget an empty pool is still complete. Increase the limit to finish
an incomplete search.

Even an exhaustive search tells us only what the chosen grants,
candidates, and rules allow. An OPEN verdict means that neither
sign follows in this fragment. A signed denial is itself a claim.
Constructive impossibility would require a separate proof. These
Python trials emit no Agda certificates.

## Reading the example

Do Cyril and Nestorius disagree about Mary’s title? The
[local account of Ephesus](../../sources/04-ephesus/README.md)
identifies [the two letters](https://www.papalencyclicals.net/councils/ecum03.htm).
The pair we tried as hypotheses for Nestorius appears among Cyril’s
grants. In `431`, “Cyril II, union and birth” supplies the child’s
human birth, the identity of that child with the Word, and the Word’s
divinity. From these premises we infer the title by `birth` and
`title`. Granting the title directly would hide those steps in the trace.

Under `Nestorius`, “Reply on impassibility and the Marian title”
grants `god(word)`, `christotokos(mary)`, `!suffered(word,divine)`, and
`!born(word,mary,divine)`. The local mapping treats the preference
for *Christotokos* as leaving *Theotokos* undecided. On that reading
we have grounds for saying that Cyril calls Mary *Theotokos*,
but none here for saying that Nestorius denies her that title.

Reading the preference as an explicit denial of *Theotokos* would
change OPEN to OPPOSED. Both minimal completions would then yield
BOTH, since supplying the missing premises would leave the denial
in place.

This comparison uses the local mappings and notes only. The linked
edition was not consulted.
