# Can a clash be attributed to one historical speaker?

Arius writes οὐκ ἦν, “he was not”, of the Son. The same words appear
in the creed of Nicaea. Taken in isolation they suggest agreement.
Arius says that the Son did not exist before the Father begot him.
The bishops quote that very claim in order to condemn it.

On this reading [the two passages](#which-grounds-support-each-side)
contradict each other. Neither contradicts itself. But suppose a
reader accepts the creed and [concedes for the sake of argument](#reading-the-results)
what Arius asserts. Now the reader alone can argue both sides.

Setting aside Arius’s letter would leave the reader’s concession
intact. To see [what we could withdraw](#which-grants-suffice-for-a-clash)
to remove a clash, we need to trace each claim to its source and
ask what would still follow from the premises we kept.

## Which grounds support each side?

Near the close of his letter to Eusebius of Nicomedia, Arius
[speaks for himself](../../sources/01-nicaea/README.md) after reporting
his opponent’s teaching. The catalog glosses the [opening clause of §4](../../sources/catalog.json#L18-L31)
as “And before he was begotten or created or appointed or established, he was not.”
The catalog follows the Theodoret column of [Urkunde 1](https://www.fourthcentury.com/urkunde-1/)
(GCS 44, pp. 25–26) and notes variant wording in the other Greek column.
The editor records the first alternative, absence before generation,
as a premise, or *grant*, `priorabsence(word)`. Here `word` names the Son.

That alternative appears in the [second proposition reported in the closing anathemas](../../sources/catalog.json#L65-L78)
of Nicaea, πρὶν γεννηθῆναι οὐκ ἦν, “Before he was begotten he was not”
([Urkunde 24](https://www.fourthcentury.com/urkunde-24/), Greek after Dossetti).
The words “he was not” belong to the claim. The short excerpt omits
the condemnation that tells us how the bishops received it. On the
strength of that condemnation the [editorial mapping](../../sources/01-nicaea/case.json)
records their rejection of **the whole claim** as `!priorabsence(word)`.
If we took the excerpt only as a report and withheld the denial,
Arius’s affirmation would stand unchallenged.

The proof records cite [`Arius`, Theodoret, *Church History* I.4, close of letter](https://www.newadvent.org/fathers/27021.htm)
and [`325`, Closing anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm).
These registry references differ from the catalog’s edition links.
Throughout this guide the readings come from local excerpts, glosses,
notes, and mappings. The external editions were not consulted.

## Reading the results

In the [Nicene dialogue](../../sources/01-nicaea/dialogue.txt) two
invented speakers adopt one text each. Reader takes the letter,
Defender the creed. Both can establish independently that the Father
begets the Son (`begotten(word,father)`). They part company over
prior absence. Reader can only affirm it (`SUPPORTED`) and Defender
can only deny it (`OPPOSED`).

What would it take for Defender alone to argue both sides?
The first five moves below isolate the dispute in the registered
dialogue. The `&` **pools** the speakers’ premises for one question.
We then ask Defender alone, before, during, and after the temporary
concession. The comments give the answers to the `?` moves.

```text
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)             # SUPPORTED
Defender ? priorabsence(word)           # OPPOSED
Reader&Defender ? priorabsence(word)    # BOTH
Defender ? priorabsence(word)           # OPPOSED
push
Defender + priorabsence(word)
Defender ? priorabsence(word)           # BOTH
pop
Defender ? priorabsence(word)           # OPPOSED
```

Each `BOTH` means we have a proof of the claim and a proof of its
denial. In the [pooled certificate](../../agda/Sessions.agda#L78-L91)
Arius supplies the affirmation and the creed the denial. Defender
still answers `OPPOSED` alone because pooling adds no commitment.

After `push` saves both positions, Defender makes a [local commitment](../dialogues/README.md#commands)
with `+`, conceding that the Son did not exist before his generation.
The interpreter prints `BEFORE COMMITMENT  OPPOSED` and then reports
`BOTH`. This time the proof of the affirmation cites **`Defender, turn 8`**
in the shortened transcript. The creed still supplies the denial.

At `pop` the concession disappears and the denial stands alone again.
The contradiction was internal to Defender’s temporary position.
To attribute it to the bishops we would need evidence that they too
endorsed the words they quoted.

In the pooled answer a single document sufficed for each side.
How far can we count on finding such witnesses? By the
[theorem on whole documents](../research/theory.md#one-theorem-about-all-selections),
each affirmation or denial that follows from a pool of registered
documents already follows from one of them, provided we take all
their grants and keep the rules fixed. The witnesses may differ,
so at most two documents suffice for a minimal clash on one question.
One would suffice if it supplied both signs. Even then we would
have to check whose voices the editor grouped together.
The theorem gives no such bound for arbitrary local commitments.

## Which whole documents could we drop?

Would setting aside the creed remove the clash, or could Arius
himself supply both signs? In §3 Arius places the Son
[before the ages](../../sources/catalog.json#L2-L16). If existence
before the ages ruled out absence before **generation**, §3 would
contradict §4. The rules leave the kind of priority undecided and
draw no such inference.

The distinction matters if we keep a third witness. Like Arius,
[`381`, Exposition of the 150, Son](../../sources/03-constantinople/case.json)
places the Son before the ages (`beforeages(word)`). It gives us
no further grounds for denying prior absence. Of the eight selections
from these documents, only two yield both signs. One consists of
`325` and `Arius` alone. The other includes `381` as well.

With `381` fixed, dropping either member of the opposing pair clears
every clash. Each withdrawal is a *repair* because no smaller
withdrawal would do. Dropping both would leave
prior absence `OPEN`, meaning that neither sign follows in this
fragment. Nothing here tells us which witness to prefer. The guide
to retractions asks [what survives the loss of one grant](../retractions/README.md)
when we can keep the rest of the document.

### Why does each document have to go?

What if two witnesses agree with each other and each contradicts
the reader? Suppose the reader insists that Christ has exactly one
natural will. Both [`681`, Exposition, natural volitions and action](https://www.papalencyclicals.net/councils/ecum06.htm)
and [`2014`, Cairo agreement §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
[grant two natural wills](../../sources/07-wills/case.json). Either text
alone rules out the reader’s count of one, just as the reader’s count
rules out two. Keeping even one document therefore produces a clash
on **both** counts as long as the reader holds to that assumption.

Cairo itself speaks of one **personal** will. If “one” counts the will
of the acting subject, both texts can stay. The [counterposition](../../sources/11-counterpositions/README.md)
offers a hypothetical count of one natural faculty without quoting
a historical speaker for it.

## Which grants suffice for a clash?

Where do Arius and the bishops agree? We can compare their words
and then their claims. The catalog search finds both occurrences
of οὐκ ἦν. The command `run 01` replays the full registered dialogue,
including the pooled question. To find what the two texts establish
independently, `--common` compares their conclusions. Only
`begotten(word,father)` appears on both lists.

All examples run offline from the repository root.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common 325 Arius
```

To try Defender’s concession, enter the full block under *Reading
the results* in a fresh `python3.12 -B dialogue.py` session. Start
each dialogue block with no documents, commitments, or readings.

The two repairs with `381` fixed leave opposite answers. Each `use`
replaces the shared document list, so we can compare the full pool
with each surviving pair.

```text
use 325 Arius 381
A ? priorabsence(word)   # BOTH
use Arius 381
A ? priorabsence(word)   # SUPPORTED
use 325 381
A ? priorabsence(word)   # OPPOSED
```

Dropping only `381` leaves `BOTH`. The clash over prior absence
settles nothing about Christ’s natural wills. Asked about
`count(naturalwills,two)`, the full pool answers `OPEN`.
Failure to derive a claim supplies neither a signed
denial (which needs a grant or deduction) nor a constructive proof
that no derivation exists.

### Finding conflicts and their grounds

A query search finds which selections suffice for a clash on one
[typed formula](../dialogues/README.md). The first search looks
for the documents that supply the two signs of prior absence.
The second asks how a reader’s count of one natural will could
supply a denial of two.

Each distinct, case-sensitive `--doc` key brings all its grants.
Each `--assume NAME=FORMULA` adds a separate hypothetical signed grant.
Names distinguish trials even when their formulas agree. Use unique
ASCII alphanumeric names beginning with a letter and shell quotes
around formulas containing parentheses or `!`. A query search
inherits no documents, commitments, or phrase readings. It needs
at least one document or assumption and a positive limit on checks.

```sh
python3 -m casaubon.conflicts 'priorabsence(word)' --doc 325 --doc Arius --doc 381 --max-checks 8
python3 -m casaubon.conflicts 'count(naturalwills,two)' --doc 681 --assume 'One=count(naturalwills,one)' --max-checks 4
```

The first search finds one minimal conflict in eight checks,
`doc:325, doc:Arius`. In the second, `681` alone gives `SUPPORTED`.
From the trial `One` the rule `naturalwillsOneExcludesTwo` derives
the denial. The search tries the empty selection and each member
alone before it tries the pair, so three checks miss the conflict.
The fourth finds it.

Adding `--max-pairs 1` to the first search shows which member
supplies each sign. The output lists `doc:Arius` under `query` and
`doc:325` under `opposite`. Here the proofs share no documents,
URLs, or direct grants.

```sh
python3.12 -B -m casaubon.conflicts 'priorabsence(word)' \
  --doc 325 --doc Arius --doc 381 --max-checks 8 --max-pairs 1
```

```python
from casaubon.conflicts import analyze

r = analyze("priorabsence(word)", docs=["325", "Arius", "381"],
            max_checks=8, max_pairs=1)
row, = r["conflicts"]
pair, = row["pairs"]
assert pair["query"]["members"] == ["doc:Arius"]
assert pair["opposite"]["members"] == ["doc:325"]
assert pair["shared_urls"] == [] and not row["pairs_truncated"]
```

For each side the report gives one `proof` from a minimal selection
of documents and trials. Removing any member of that selection loses
that sign. The requested sign comes first, even for a negative query.
The pooled `proofs` may take different routes. To tell how far the
two displayed proofs draw on the same evidence, we can compare
three fields, also available with `--json`.

* `shared_urls` intersects exact registry URLs. For instance,
  [431 and Cyril12](../../sources/04-ephesus/case.json) link to the same
  page even though their keys and locators differ.
* `shared_documents` intersects document keys, even when different premises
  come from the same document.
* `shared_grants` lists the common direct leaves by key and signed claim,
  including locator and URL. Repeated leaves count once. Rules and
  hypothetical assumptions supply no document links. Catalog excerpt
  URLs are separate.

Together the grounds of the two proofs must cover the entire minimal
conflict. Otherwise their union would already prove both signs with
fewer members. The search lists pairs in subset order, first by the
grounds for the query and then by those for its opposite. It reuses
earlier subset checks, caching one tree per minimal ground per sign.
Memory can grow exponentially.

In query mode `--max-pairs` sets a positive integer limit per conflict
and works with `--explain-pooling`. Omit it for the original output.
The flag `pairs_truncated` concerns only further pairs for that
conflict. For example, after six checks the three-document search
has found the Nicene conflict and its only pair, although it has
yet to test the full pool. The command
`python3.12 -B -m unittest tests.test_conflict_paths` checks closure
independently and includes synthetic examples of overlap.

### Would crucifixion alone sustain the clash?

Two proofs can draw on different clauses of a single passage.
In [Anathema 12](../../sources/catalog.json#L126-L139) Cyril asks for
confession of both suffering and crucifixion in the flesh. The
[local reading](../../sources/04-ephesus/README.md) takes each clause
to concern the Word in his human nature. Suppose a reader, `T`, denies
that the Word suffered in this respect.

With `Cyril12` and `T`, asking for four proof pairs returns just one.
Cyril answers the reader directly. Since selecting the document
brings both clauses with it, the pair tells us nothing about what
the second clause could do alone.

If an editor retains only crucifixion, the clash depends on permission
to infer suffering from it (`cross`). With permission we get `BOTH`.
Without it only the reader’s denial remains.

Cyril also offers an argument independent of both clauses and of
`cross`. In the [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L20)
under `431`, one passage identifies Mary’s child with the Word and
another says the child suffered in the flesh. Even with both passages
we need `passion` to attribute the child’s suffering to the Word.
Cyril’s denial concerns **divine** suffering. Only `T` denies human
suffering here.

Why do three ways of answering `T` give us only two minimal clashes
when we select whole passages? By the [minimal support argument](../research/theory.md#when-do-shared-permissions-force-a-clash),
in a finite pool we can trim the grounds for each sign until removing
anything else would cost us that sign. Every clash contains the union
of two such minimal supports. Keeping the union suffices because
adding premises preserves both proofs. Discarding unions that contain
smaller ones therefore leaves exactly the minimal clashes.

Here each grant belongs to one passage, identified by document and
locator. Keeping that passage keeps all its grants. At this scale
the proof through `cross` requires the same **unedited anathema** as
the direct proof, plus permission to draw the inference. Once we
replace grants by their passages and minimize again, only two
minimal ways to sustain the clash with `T` remain. One relies on
the direct grant, the other on the independent proof through `passion`.

That is why an editor must account for omissions **before** grouping
grants by passage. Every proof avoiding an omitted grant contains a
minimal support that avoids it, and every such support still works.
We can discard the routes using that grant, then group and minimize.
Starting from the two unedited passage routes would lose the proof
through `cross` just when we need it. The [trial with Gregory’s Letter 101](#can-a-reader-withhold-the-passion-claims-and-keep-marys-title)
shows how grouping can even cost us an unrelated conclusion.

For `Cyril12`, `431`, and `T`, `clash_requirements` returns both lists.
Each triple gives evidence pairs, required rule permissions, and
required trial names. Only rules in `rules` vary. Named trials can
be withdrawn independently even when their formulas agree.

```python
from casaubon.conflicts import clash_requirements

q = "suffered(word,human)"
pool = dict(docs=["Cyril12", "431"], assumptions=[("T", "!" + q)],
            rules=["cross", "passion"])
result = clash_requirements(q, **pool, max_checks=13)
assert not result["truncated"] and result["checked"] == 13
grant = result["families"]["grant"]
passage = result["families"]["passage"]
assert len(grant) == 3 and len(passage) == 2
assert ((("Cyril12", "Twelve Anathemas, 12"),), (), ("T",)) in passage
assert clash_requirements(q, **pool, max_checks=12)["families"] is None
```

To see what the omission costs, we set aside the second letter.
Of the eight ways to keep or drop the anathema, `cross`, and `T`,
two yield a clash before the edit. Keeping the anathema and `T`
suffices with or without `cross`. Once we omit the direct grant of
suffering, only the choice retaining all three yields a clash.
Omitting crucifixion as well removes the last grounds for it.

```python
from casaubon.conflicts import clash_requirements

q = "suffered(word,human)"
pool = dict(docs=["Cyril12"], assumptions=[("T", "!" + q)], rules=["cross"])
direct = ("Cyril12", q)
edited = clash_requirements(q, **pool, omissions=[direct])
assert edited["families"]["passage"] == (
    ((("Cyril12", "Twelve Anathemas, 12"),), ("cross",), ("T",)),
)
both = [direct, ("Cyril12", "crucified(word,human)")]
assert clash_requirements(q, **pool, omissions=both)["families"] == dict(grant=(), passage=())
```

Each tuple in `omissions` must name a selected document and one of its
direct signed grants. Invalid entries raise `ValueError`. Another document
or trial can still supply the same claim. A nonempty selection appears
as a sorted list of distinct pairs under `omissions`, even on truncation.
The search counts work on the full pool before filtering, so all
three versions of this example require seven checks.

Two empty families mean a complete search found no clash.
A truncated search returns `truncated=True` and `families=None`.

The positive `max_checks` budget defaults to 4096. After building the
graph, the search counts each reachable proof step for either sign,
each union of premise supports, and each pair of opposing supports.
With the second letter, ten checks precede the final three pairs.
If the next product would exceed the budget, the search stops before
starting it, so `checked` may fall short of the limit. Subset
comparisons and the move to passages here cost no extra checks.
Additional locator choices would cost extra. Time and space can grow
exponentially. These settings leave `analyze` unchanged.

### What if the reader supplies the affirmation?

To reproduce Defender’s concession in a search, we keep `325` and
replace Arius’s letter with the trial `Yes`. The verdict stays
`both`, but the proof of the affirmation now cites the assumption
`Yes`. The search records the name we give the trial. Only the
dialogue tells us which reader made the concession. Without the
creed, only the affirmation survives.

```python
from casaubon.conflicts import analyze

query = "priorabsence(word)"
trial = [("Yes", query)]
pooled = analyze(query, docs=["325"], assumptions=trial, max_checks=4, max_pairs=1)
alone = analyze(query, docs=[], assumptions=trial, max_checks=4)
assert (pooled["full_status"], pooled["checked"]) == ("both", 4)
assert (alone["full_status"], alone["checked"]) == ("supported", 2)
```

For `docs`, `analyze` and `repairs` accept an iterable of key strings
(list, tuple, set, or generator). Duplicates count once. Even one key
needs a collection such as `["325"]`. Both `"325"` and `""` raise
`ValueError` before the search. With no documents, `analyze` needs at
least one [named trial](#how-does-a-trial-preserve-a-denial).

### Searching for repairs

A query search could leave out the reader’s count of one natural
will (`One`). In repair mode all `--assume` trials stay fixed, as do
the selected `--doc` keys named by repeated `--protect` options.
There is no positional query because a repair must clear **every**
clash.

We first protect `381`, then hold `One` fixed. The last command
adds `--explain` to show what happens if we restore each withdrawn
document separately.

```sh
python3.12 -B -m casaubon.conflicts --repairs --doc 325 --doc Arius --doc 381 --protect 381 --max-checks 3
python3.12 -B -m casaubon.conflicts --repairs --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3 --json
python3.12 -B -m casaubon.conflicts --repairs --explain --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3
```

With `381` protected, three checks find both alternative repairs.
With `One` fixed, the sole repair drops both `2014` and `681`.
Restoring either alongside the same survivors gives `BOTH` for
`count(naturalwills,one)` and `count(naturalwills,two)`.

With `--explain --json` or `repairs(..., explain=True)`, `restored`
maps each dropped key to the sorted list of clashes it revives.
An empty drop gives `{}`. Even in a partial report, restoring any
one key must revive a clash or the withdrawal was larger than
necessary. Another repair may keep that key.

Python returns the same fields as JSON. With `325` protected
instead of `381`, two checks find a repair but leave the search
unfinished.

```python
from casaubon.conflicts import repairs

r = repairs(docs=["325", "Arius", "381"], protected=["325"], max_checks=2)
assert r["baseline"] == ["priorabsence(word)"] and r["truncated"]
assert r["repairs"] == [{"drop": ["Arius"], "keep": ["325", "381"]}]
```

### Can a reader withhold the passion claims and keep Mary’s title?

The editor groups Gregory’s affirmation of *Theotokos*, Mother of
God, with two judgments about Christ’s suffering under one locator.
Why might a reader want to separate them?

In [Gregory’s Letter 101, contrast of flesh and divinity](../../sources/catalog.json#L175-L190),
the catalog glosses the adjectives in terms of capacity. To say
that Christ **could** suffer in the flesh leaves open whether he
**did**. The [mapping for `Gregory101`](../../sources/12-gregory/case.json)
takes the stronger reading of the letter. It affirms that the Word
suffered in his humanity and denies that he suffered in his divinity.

To test what that grouping costs, suppose a reader goes beyond
suspending judgment and **denies** human suffering while **affirming**
divine suffering. Neither commitment comes from Gregory or Cyril.
With [`Cyril12`, Anathema 12](../../sources/catalog.json#L125-L139)
included, both witnesses clash with the reader over human suffering,
and Gregory also clashes with the reader over divine suffering.
Withdrawing whole documents costs us both witnesses. Even withdrawing
only the relevant passages takes Mary’s title with Gregory’s claims
about suffering.

If we can withdraw individual grants, two repairs let us keep the
title. Both withdraw Gregory’s two claims about the event and
Cyril’s direct affirmation of suffering. They differ over crucifixion.
If the reader accepts [`cross`](../../casaubon/corpus.py#L72-L73),
the crucifixion grant must go too, since it still implies suffering.
Withholding the inference saves that grant. Neither trial changes
the registered reading or settles which inferences the authors accepted.

The function `preserving_repairs` asks whether the **pool** still
proves each signed formula in `preserve`. For
[agreement between speakers](../research/sign-repair.md#which-agreements-survive)
each would need a surviving proof of the title. Cyril’s selected
anathema supplies none. We compare withdrawals of grants and passages
with `cross` optional, then repeat the grant search with `cross` fixed.

```python
from casaubon.conflicts import preserving_repairs

trial = dict(docs=["Cyril12", "Gregory101"], preserve=["theotokos(mary)"],
             assumptions=[("H", "!suffered(word,human)"), ("D", "suffered(word,divine)")],
             max_requirements=13, max_combinations=5)
grants = preserving_repairs(**trial, unit="grant", rules=["cross"])
passages = preserving_repairs(**trial, unit="passage", rules=["cross"])
fixed = preserving_repairs(**trial, unit="grant")
assert not any(r["truncated"] for r in (grants, passages, fixed))
assert len(grants["repairs"]) == 2 and passages["repairs"] == ()
assert fixed["repairs"] == tuple(pair for pair in grants["repairs"] if not pair[1])
for evidence, rules in grants["repairs"]:
    print(evidence, rules)
```

Each pair lists withdrawn evidence and withdrawn rule labels. Evidence
keys pair a document with a signed grant (the default) or a passage
locator. Trials and unlisted rules stay fixed. An empty family `()`
means no repair exists, while `(((), ()),)` means the unchanged pool
already meets every condition.

On the more cautious reading of Gregory’s adjectives, we omit both
claims about the event and keep the title at the same locator.
Only human suffering remains disputed. Withdrawing Cyril’s passage
now suffices, whereas withholding `cross` leaves his explicit statement
intact.

If we also shorten Cyril’s record to crucifixion, the initial clash
looks identical. But now the only proof of suffering depends on
`cross`. **Withholding the inference suffices** and the reader can
keep both passages.

```python
from casaubon.conflicts import preserving_repairs

pool = dict(docs=["Cyril12", "Gregory101"], preserve=["theotokos(mary)"],
            assumptions=[("H", "!suffered(word,human)"), ("D", "suffered(word,divine)")],
            unit="passage", rules=["cross"])
gregory = [("Gregory101", "suffered(word,human)"), ("Gregory101", "!suffered(word,divine)")]
shorter = gregory + [("Cyril12", "suffered(word,human)")]
first = preserving_repairs(**pool, omissions=gregory)
second = preserving_repairs(**pool, omissions=shorter)
assert first["baseline"] == second["baseline"] == ["suffered(word,human)"]
passage = ((("Cyril12", "Twelve Anathemas, 12"),), ())
assert first["repairs"] == (passage,)
assert second["repairs"] == (((), ("cross",)), passage)
```

Here `omissions` sets the reading **before** the search computes
`baseline` and the proofs of protected signs. At either scale the same
validation and sorting apply as in `clash_requirements`. The report
lists omissions separately from withdrawals. Keeping a passage keeps
only its remaining grants, though another witness or trial can still
supply the omitted sign.

Gregory’s unedited passage illustrates the [support argument](../research/sign-repair.md#why-can-an-apparently-redundant-grant-matter).
A repair must break every pair of opposing proofs in `baseline`
by withdrawing something from their combined grounds. Yet Gregory’s
passage must stay because it alone supplies the title. With the
reader’s trials fixed, neither side of the clash with Gregory can
lose its proof if the passage stays.

In general, the search forms the union of the grounds for each
pair of opposing proofs. From each union it excludes as candidates
for withdrawal any grant, passage, rule, or trial needed by every
proof of a protected sign. If nothing remains in a union, no repair
is possible. When a protected sign has several proofs, withdrawals
harmless in isolation may together destroy them all. The search
therefore checks that each minimal withdrawal leaves a proof of
every protected sign. A larger withdrawal can neither restore a
lost proof nor introduce a new clash.

The search has separate limits for finding the grounds of a clash
and for combining withdrawals. Both limits are nonnegative integers
and default to 4096 each. After accounting for omissions,
`requirement_checks` counts relevant proof steps, premise unions,
and opposing support pairs against `max_requirements`. Under
`max_combinations`, `combination_checks` counts each extension of a
candidate withdrawal by one member of the next distinct reduced
union. The grant example with `cross` optional uses 13 and 5 checks,
respectively.

If a product would exceed either limit, the search stops before
starting that product and returns `truncated=True` and `repairs=None`.
Subset and survival tests fall outside these counts. Time and space
can grow exponentially.

### How does a trial preserve a denial?

The [Cairo mapping for §§4–5](../../sources/07-wills/case.json) affirms
union and denies fusion. How could a trial called `union` put the
reader at odds with Cairo? In `("union", "fusion")` the first field
merely names the trial. The second affirms fusion, so the only
whole-document repair drops Cairo. Reversing the pair affirms union
and leaves Cairo’s denial intact.

`analyze`, `repairs`, and `preserving_repairs` take `assumptions` as an
iterable of ordered `(name, formula)` pairs. Each row can be a tuple,
list, or one-shot iterator. A `collections.abc.Set` row, including
`set` or `frozenset`, cannot distinguish the two roles and raises
`ValueError` before the search. In `docs={"2014"}` all keys play the
same role, so a set works.

How can the reader also endorse the denial explicitly? In the
mapping below, the value `!fusion` carries the sign. Passing
`mapping.items()` keeps each name with its signed formula.
Passing `[mapping]` raises `ValueError` because iterating a
dictionary yields only its keys.

```python
from casaubon.conflicts import repairs

mapping = {"union": "union", "fusion": "!fusion"}
r = repairs(docs=["2014"], assumptions=mapping.items(), max_checks=1)
assert r["assumptions"] == mapping and r["baseline"] == []
assert r["repairs"] == [{"drop": [], "keep": ["2014"]}] and r["checked"] == 0
```

## Limits and verification

If a query search stops early, can we trust the conflicts it has
already found? The search tries subsets in increasing size, with
sorted document keys before sorted trial names. Each subset, even
the empty one, costs one graph construction, so a complete search
of n units takes 2^n checks. Memory can grow exponentially.

By the time the search reports a conflict, it has checked every
one-member deletion at the preceding size. Adding grants preserves
existing proofs under these rules. If a proper subset proved both
signs, a one-member deletion containing it would also prove both.
Thus every reported set is inclusion-minimal even at cutoff.
Different minimal sets can have different sizes.

What remains uncertain is whether we have found them all.
INCOMPLETE leaves the full verdict unknown in the report.
An empty partial list cannot rule out a clash. Complete and partial
reports both exit successfully. Invalid input exits with code 2.

Each result gives one proof per sign, query first, preferring grants
to rules. A rule at either root makes the clash rule-mediated.
The proof leaves carry registry locators and URLs or a separate
assumption name. Use `--json` for nested proofs, deletion verdicts
under `without`, and the search fields `checked`, `max_checks`,
`truncated`, and `full_status` (null when incomplete).

`python3 -B -m unittest tests.test_conflicts` compares the
[provenance graph](../../casaubon/provenance.py) with independent
[dialogue closure](../../casaubon/dialogue.py) over every subset of
the test domains and checks each proof step against the registry
and rules. Forward closure and backward certificate search share
inputs. [Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes),
including the original Nicene judgments. Neither the search nor
Defender’s private trial adds certificates. Whether the bishops
endorsed or condemned a quotation still depends on its setting.

### Repair search limits

Can the fixed premises alone rule out every repair? Repair mode
first computes [closure](../../casaubon/dialogue.py), all the conclusions
the rules yield, for the full pool and for the fixed documents and
trials alone. Neither computation counts against the positive
budget. A clash-free `baseline` gives one empty drop
even for an empty pool. Any clash in `unavoidable` survives every
permitted withdrawal because the fixed premises already prove both
signs.

Otherwise the search tries nonempty withdrawals by size and then key,
at most 2^n − 1 for n distinct unprotected keys. In the three-document
example with `325` protected, a limit of 1 allows only the withdrawal
of `381`. Since Arius and the creed still clash, the list of repairs
is empty. The flag `truncated` is true, so the question remains
unresolved. A limit of 3 finishes the search.

A withdrawal containing a known repair counts toward `checked` but
needs no new closure. For every other candidate the search recomputes
closure from the survivors and fixed trials. Since all smaller sets
came first, no reported repair contains a successful proper subset.
The search continues after a singleton succeeds because other minimal
repairs can be larger. Time and output can grow exponentially.

To explain a repair, the search computes one extra closure for
each dropped key it restores in turn. That costs at most
`n * checked` extra closures in all and two in the wills example.
These computations leave `checked`, `max_checks`, and truncation
unchanged. Without explanations there is no extra closure or
`restored` field.

`python3.12 -B -m unittest tests.test_local_conflicts` checks the
survivors afresh, including a synthetic duplicate attribution with
repairs of different sizes. These simulations change no grants or
certificates.
