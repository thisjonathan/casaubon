# Can a clash be attributed to one historical speaker?

Arius writes οὐκ ἦν, “he was not”, of the Son. The same words appear
in the creed of Nicaea. Taken in isolation they suggest agreement,
yet the bishops quote the very claim they condemn.

Does either text both affirm and deny that the Son did not exist
before the Father begot him? **Neither does, on this reading.**
We can make a case for both sides by putting the letter and the
creed together. But suppose a reader accepts the creed and then,
for the sake of argument, concedes Arius’s point. The clash now
arises within one reader’s commitments. By tracing the affirmation
back to its source in each case, we can see who made it and what
we could withdraw to resolve the clash.

[The two passages](#which-grounds-support-each-side) · [The readers’ trial](#reading-the-results) · [Reproduction](#which-grants-suffice-for-a-clash)

## Which grounds support each side?

Near the close of his letter to Eusebius of Nicomedia, Arius has
turned from [reporting his opponent’s teaching](../../sources/01-nicaea/README.md)
to stating his own position. In the [opening clause of §4](../../sources/catalog.json#L18-L31)
the catalog glosses a series of alternatives as “And before he was
begotten or created or appointed or established, he was not.” The
[Urkunde 1 entry](https://www.fourthcentury.com/urkunde-1/) uses the
Theodoret column (GCS 44, pp. 25–26). The catalog notes variant wording
in the other Greek column. Taking the first alternative, the editor
records a premise, or *grant*, as `priorabsence(word)`. Here `word`
names the Son and the claim is that he did not exist before the
Father begot him.

In the [second proposition reported in the closing anathemas](../../sources/catalog.json#L65-L78),
πρὶν γεννηθῆναι οὐκ ἦν, the catalog gives “Before he was begotten he
was not” ([Urkunde 24](https://www.fourthcentury.com/urkunde-24/),
Greek after Dossetti). The words “he was not” already belong to
the claim Arius affirms. The extra sign in `!priorabsence(word)`
records the bishops’ rejection of **that whole claim**. The
[editorial mapping](../../sources/01-nicaea/case.json) relies on the
condemnation that frames the quotation, which the excerpt omits.
If we took the excerpt only as a report and withheld the denial,
Arius’s affirmation would stand unchallenged.

The proof records cite [`Arius`, Theodoret, *Church History* I.4, close of letter](https://www.newadvent.org/fathers/27021.htm)
and [`325`, Closing anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm).
These registry references differ from the catalog’s edition links.
Throughout this guide the readings come from local excerpts, glosses,
notes, and mappings. The external editions were not consulted.

## Reading the results

In the [Nicene dialogue](../../sources/01-nicaea/dialogue.txt) two
invented speakers each adopt one text. Reader takes the letter,
Defender the creed. To find what they **share**, we ask what each
can establish independently. Both say that the Father begets the
Son (`begotten(word,father)`). On whether the Son once lacked
existence, Reader can only affirm (`SUPPORTED`) and Defender can
only deny (`OPPOSED`). Neither answer is shared.

What happens if we allow a reader to draw on both texts at once?
The first five moves below isolate the dispute over prior absence
in the registered dialogue. The `&` **pools** the two readers’
premises for one question. We then extend the dialogue to see
what Defender can establish alone. The comments give the answers
to the `?` moves.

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

The joint answer `BOTH` means that we have a proof of the claim
and a proof of its denial. In the [pooled certificate](../../agda/Sessions.agda#L78-L91)
the affirmation comes from Arius and the denial from the creed.
Asked again alone, Defender still answers `OPPOSED`. Pooling has
given Defender no new commitment.

What would it take to change that answer? After `push` saves the
two readers’ positions, Defender makes a [local commitment](../dialogues/README.md#commands)
with `+`, conceding that the Son did not exist before his generation.
The interpreter prints `BEFORE COMMITMENT  OPPOSED` and then reports
`BOTH` as soon as it records the concession. The next question
confirms that **Defender alone** can now argue both sides.

The denial still comes from the creed. In this shortened transcript,
the proof of the affirmation cites `Defender, turn 8` where the
joint answer cited Arius. At `pop` the concession disappears and
the denial stands alone again. To attribute the contradiction to
the bishops we would need evidence that they too endorsed the words
they quoted.

Could the first clash have required a third text? By the
[theorem on whole documents](../research/theory.md#one-theorem-about-all-selections),
each affirmation or denial that follows from a pool of registered
documents already follows from one of them. The witnesses may differ,
so at most two documents suffice for a minimal clash on one question.
One would suffice if its own conclusions included both signs. Even
then we would have to check whose voices the editor grouped together.
The theorem gives no such bound for arbitrary local commitments.

## Which whole documents could we drop?

There is a reason to look for both signs in the letter itself.
In §3 Arius places the Son [before the ages](../../sources/catalog.json#L2-L16).
If that excluded absence before **generation**, §3 would contradict
§4. The rules leave the meaning of priority undecided. Adding
[`381`, Exposition of the 150, Son](../../sources/03-constantinople/case.json)
therefore gives us another witness to `beforeages(word)` without
giving us another denial of prior absence.

Of the eight selections from these three documents, only the pair
`325`, `Arius` and the full set yield both signs. With `381` fixed,
dropping either member of the pair clears every clash. We call
each choice a *repair* because no smaller withdrawal would work.
Dropping both would leave prior absence `OPEN`, meaning that neither
sign follows in this fragment. Nothing here tells us which witness
to prefer. The guide to [retractions](../retractions/README.md)
asks what we lose by withdrawing individual grants instead.

### Why does each document have to go?

Suppose the reader insists that Christ has exactly one natural
will. Both [`681`, Exposition, natural volitions and action](https://www.papalencyclicals.net/councils/ecum06.htm)
and [`2014`, Cairo agreement §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
[grant two natural wills](../../sources/07-wills/case.json). Either text
alone rules out the reader’s count of one, just as the reader’s count
rules out two. Keeping even one document therefore produces a clash
on **both** counts as long as the reader holds to that assumption.

Cairo itself speaks of one **personal** will. If “one” counts the will
of the acting subject, both texts can stay. The [counterposition](../../sources/11-counterpositions/README.md)
offers a hypothetical count of natural faculties without quoting
a historical speaker for it.

## Which grants suffice for a clash?

From the repository root, the catalog search finds both Greek
occurrences. `run 01` replays the full registered dialogue, including
the pooled question. To try Defender’s concession, enter the full
block under *Reading the results* in a fresh `python3.12 -B dialogue.py`
session. Start each dialogue block with no documents, commitments,
or readings. All examples run offline.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common 325 Arius
```

The last command, `--common`, returns only `begotten(word,father)`.
It keeps what each text proves separately. In the next dialogue
we return to the pool of three documents. Each `use` replaces the
shared document list. The two repairs clear the same clash but
leave opposite answers.

```text
use 325 Arius 381
A ? priorabsence(word)   # BOTH
use Arius 381
A ? priorabsence(word)   # SUPPORTED
use 325 381
A ? priorabsence(word)   # OPPOSED
```

Dropping only `381` leaves `BOTH`. Asking the full pool about
`count(naturalwills,two)` gives `OPEN` despite the clash over prior
absence. Failure to derive a claim supplies neither a signed denial
(which needs a grant or deduction) nor a constructive proof that
no derivation exists.

### Finding conflicts and their grounds

A query search finds which selections suffice for a clash on one
[typed formula](../dialogues/README.md). It needs at least one document
or assumption and a positive limit on checks.

```sh
python3 -m casaubon.conflicts 'priorabsence(word)' --doc 325 --doc Arius --doc 381 --max-checks 8
python3 -m casaubon.conflicts 'count(naturalwills,two)' --doc 681 --assume 'One=count(naturalwills,one)' --max-checks 4
```

The first search finds one minimal conflict in eight checks,
`doc:325, doc:Arius`. In the second, `681` grants two directly, but the
denial comes by inference. The trial `One` supplies one natural will
and `naturalwillsOneExcludesTwo` rules out two. Without the trial
the answer is `SUPPORTED`. Three checks miss the pair, which comes
fourth.

Each distinct, case-sensitive `--doc` key brings all its grants.
Each `--assume NAME=FORMULA` adds a separate hypothetical signed grant.
Names label trials, including alternatives with identical formulas.
Use unique ASCII alphanumeric names beginning with a letter and shell
quotes around formulas containing parentheses or `!`. The search
inherits no documents, commitments, or phrase readings.

Adding `--max-pairs 1` to the first search shows which member of
the pair supplies each sign. The output lists `doc:Arius` under
`query` and `doc:325` under `opposite`. Here the proofs share no
documents, URLs, or direct grants.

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
of documents and trials. Removing any member loses that sign. The
requested sign comes first, even for a negative query. The pooled
`proofs` may take different routes. Three fields, also available with
`--json`, compare only the displayed pair.

* `shared_urls` intersects exact registry URLs. For instance,
  [431 and Cyril12](../../sources/04-ephesus/case.json) link to the same
  page even though their keys and locators differ.
* `shared_documents` intersects document keys, even when different premises
  come from the same document.
* `shared_grants` lists the common direct leaves by key and signed claim,
  including locator and URL. Repeated leaves count once. Rules and
  hypothetical assumptions supply no document links. Catalog excerpt
  URLs are separate.

Together the two grounds must cover the entire minimal conflict.
Otherwise their union would already prove both signs with fewer
members. Pairs follow subset order, first by query ground and then
by opposing ground. The search reuses earlier subset checks, caching
one tree per minimal ground per sign. Memory can grow exponentially.

In query mode `--max-pairs` takes a positive integer per conflict and
works with `--explain-pooling`. Omit it for the original output.
`pairs_truncated` concerns only further pairs for that conflict.
At six checks the three-document search already knows the conflict
and its only pair, although it has yet to test the full pool.
`python3.12 -B -m unittest tests.test_conflict_paths` checks closure
independently and includes synthetic examples of overlap.

### Would crucifixion alone sustain the clash?

In [Anathema 12](../../sources/catalog.json#L126-L139) Cyril asks for
confession of both suffering and crucifixion in the flesh. The
[local reading](../../sources/04-ephesus/README.md) takes each clause
to concern the Word in his human nature. Suppose a reader, `T`, denies
that the Word suffered in this respect. With `Cyril12` and `T`, asking
for four proof pairs returns just one. Cyril answers the reader
directly. Since both clauses belong to one document, the pair tells
us nothing about what the second clause could do alone.

If an editor retains only crucifixion, the clash depends on permission
to infer suffering from it (`cross`). With permission we get `BOTH`.
Without it only the reader’s denial remains. If we keep or drop the
**unedited passage** as a whole, keeping crucifixion always keeps the
direct affirmation too. We can still use `cross` when permitted, but
we never need it.

In the [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L20)
under `431`, one passage identifies Mary’s child with the Word and
another says the child suffered in the flesh. Even with both passages
we need `passion` to attribute the child’s suffering to the Word.
Cyril’s denial concerns **divine** suffering. Only `T` denies human
suffering here.

The [minimal support argument](../research/theory.md#when-do-shared-permissions-force-a-clash)
explains why three ways of sustaining this clash become two. In a
finite pool we can trim the grounds for each sign until nothing
more can go. Every clash contains the union of two such supports,
and keeping that union suffices because adding premises preserves
both proofs. Discarding unions that contain smaller ones therefore
leaves exactly the minimal clashes.

Here each grant belongs to one passage, identified by document and
locator. Keeping that passage keeps all its grants. Replacing grants
by their passages and minimizing again leaves the direct proof from the
anathema and the independent proof through `passion`. The route
through `cross` requires the same anathema **plus** a permission.

That is why an editor must account for omissions **before** grouping
grants by passage. Every proof avoiding an omitted grant contains a
minimal support that avoids it, and every such support still works.
We can discard the routes using that grant, then group and minimize.
Starting from the two unedited passage routes would lose the proof
through `cross` just when we need it. The [trial with Gregory’s Letter 101](#can-a-reader-withhold-the-passion-claims-and-keep-marys-title)
shows how grouping can even cost us an unrelated conclusion.

`clash_requirements` returns both lists for one pool. Each triple
gives evidence pairs, required rule permissions and required trial
names. Only rules in `rules` vary. Named trials can be withdrawn
independently even when their formulas agree.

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

Isolating Cyril’s anathema from the letter makes the cost of the edit
visible. Of the eight ways to keep or drop the passage, `cross` and
`T`, two yield a clash before the edit. Only the choice retaining all
three does so afterwards.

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
The search charges for the full pool before filtering, so all three
versions of this example require seven checks.

The positive `max_checks` budget defaults to 4096. After building the
graph, the search counts each reachable proof step for either sign,
each union of premise supports and each pair of opposing supports.
With the second letter, ten checks precede the final three pairs.
If the next product would exceed the budget, the search stops before
starting it, so `checked` may fall short of the limit. Truncation gives
`truncated=True` and `families=None`. Two empty families mean a complete
search found no clash.

Subset comparisons and the move to passages here cost no extra checks.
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
(list, tuple, set or generator). Duplicates count once. Even one key
needs a collection such as `["325"]`. Both `"325"` and `""` raise
`ValueError` before the search. With no documents, `analyze` needs at
least one [named trial](#how-does-a-trial-preserve-a-denial).

### Searching for repairs

In a query search we could drop `One`. In repair mode all `--assume`
trials stay fixed, as do the selected `--doc` keys named by repeated
`--protect` options. There is no positional query because a repair
must clear **every** clash.

```sh
python3.12 -B -m casaubon.conflicts --repairs --doc 325 --doc Arius --doc 381 --protect 381 --max-checks 3
python3.12 -B -m casaubon.conflicts --repairs --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3 --json
python3.12 -B -m casaubon.conflicts --repairs --explain --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3
```

With `381` protected, three checks find the two alternatives above.
With `One` fixed, the sole repair drops both `2014` and `681`.
`--explain` puts each back separately alongside the same survivors.
Either restoration gives `BOTH` for `count(naturalwills,one)` and
`count(naturalwills,two)`.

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

In [Gregory’s Letter 101, contrast of flesh and divinity](../../sources/catalog.json#L175-L190),
the catalog glosses the adjectives in terms of capacity. To say
that Christ **could** suffer in the flesh leaves open whether he
**did**. The [mapping for `Gregory101`](../../sources/12-gregory/case.json)
takes the stronger reading of the letter. It affirms that the Word
suffered in his humanity and denies that he suffered in his divinity.
A reader who suspends both judgments risks losing something else.
The editor groups both with Gregory’s affirmation of *Theotokos*,
Mother of God, under one locator.

To test what that grouping costs, let the reader go further and
**deny** human suffering while **affirming** divine suffering.
Neither commitment comes from Gregory or Cyril. Add
[`Cyril12`, Anathema 12](../../sources/catalog.json#L125-L139)
and both witnesses clash with the reader. Withdrawing whole
documents costs us both. Even withdrawing only the relevant
passages takes Mary’s title with Gregory’s claims about suffering.

Individual grants let us keep the title. Both repairs withdraw
Gregory’s two claims about the event and Cyril’s direct affirmation
of suffering. They differ over crucifixion. If the reader accepts
[`cross`](../../casaubon/corpus.py#L72-L73), the crucifixion grant
must go too, since it still implies suffering. Withholding the
inference saves that grant. Neither trial changes the registered
reading or settles which inferences the authors accepted.

`preserving_repairs` asks whether the **pool** still proves each
signed formula in `preserve`. For [agreement between speakers](../research/sign-repair.md#which-agreements-survive)
each would need a surviving proof of the title. Cyril’s selected
anathema supplies none.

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

On the more cautious reading of Gregory’s adjectives, the editor
omits both event grants and keeps the title at the same locator.
Only human suffering remains disputed. Withdrawing Cyril’s passage
now suffices, whereas withholding `cross` leaves his explicit statement
intact. Shorten Cyril’s record to crucifixion too and the initial
clash looks identical. Now **withholding the inference suffices**
and the reader can keep both passages.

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
We must break every pair of opposing proofs in `baseline` by
withdrawing something from their combined grounds. Yet Gregory’s
passage must stay because it alone supplies the title. With the
reader’s trials fixed, that leaves no way to break the clash.

In general the search excludes from each union any grant, passage,
rule or trial needed by every proof of a protected sign. An empty
union then rules out repair. When several proofs remain, withdrawals
harmless in isolation may together destroy them all. The search
therefore checks that each minimal withdrawal leaves a proof of
every protected sign. A larger withdrawal can neither restore a
lost proof nor introduce a new clash.

Both limits are nonnegative integers and default to 4096 each. After
editing the graph, `requirement_checks` counts relevant proof steps,
premise unions and opposing support pairs against `max_requirements`.
Under `max_combinations`, `combination_checks` counts
extensions of candidate withdrawals by one member of the next distinct
reduced union. The grant example uses 13 and 5 respectively. Products that
would exceed a limit stop the search before that product, returning
`truncated=True` and `repairs=None`. Subset and survival tests are
outside these counts. Time and space can grow exponentially.

### How does a trial preserve a denial?

The [Cairo mapping for §§4–5](../../sources/07-wills/case.json) affirms
union and denies fusion. A trial called `union` can still contradict
Cairo. In `("union", "fusion")` the first field names the trial and
the second affirms fusion, so the only whole-document repair drops
Cairo. Reversing the pair affirms union and leaves the denial intact.

`analyze`, `repairs` and `preserving_repairs` take `assumptions` as an
iterable of ordered `(name, formula)` pairs. Each row can be a tuple,
list or one-shot iterator. A `collections.abc.Set` row, including
`set` or `frozenset`, cannot distinguish the two roles and raises
`ValueError` before the search. In `docs={"2014"}` all keys play the
same role, so a set works.

To preserve both of Cairo’s judgments, `mapping.items()` keeps the
sign with the formula. Passing `[mapping]` raises `ValueError`
because iterating a dictionary yields only its keys.

```python
from casaubon.conflicts import repairs

mapping = {"union": "union", "fusion": "!fusion"}
r = repairs(docs=["2014"], assumptions=mapping.items(), max_checks=1)
assert r["assumptions"] == mapping and r["baseline"] == []
assert r["repairs"] == [{"drop": [], "keep": ["2014"]}] and r["checked"] == 0
```

## Limits and verification

Query mode tries subsets in increasing size, with sorted document
keys before sorted trial names. Each subset, even the empty one,
costs one graph construction, so n units take 2^n checks. Memory
can grow exponentially. INCOMPLETE leaves the full verdict unknown.
An empty partial list cannot rule out a clash. Complete and partial
reports both exit successfully. Invalid input exits with code 2.

Each result gives one proof per sign, query first, preferring grants to rules.
A rule at either root makes the clash rule-mediated. Use `--json` for nested
proofs, deletion verdicts under `without`, and the search fields `checked`,
`max_checks`, `truncated` and `full_status` (null when incomplete).
The proof leaves carry registry locators and URLs or a separate assumption name.

Every one-member deletion was checked in the preceding size layer. Adding
grants preserves existing proofs under these rules. If a proper subset proved
both signs, a one-member deletion containing it would also prove both.
Thus every reported set is inclusion-minimal even at cutoff. Different minimal
sets can have different sizes.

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

Repair mode first computes [closure](../../casaubon/dialogue.py),
all the conclusions the rules yield, for the full pool and for the
fixed documents and trials alone. Neither counts against the positive
budget. A clash-free `baseline` gives one empty drop even for an empty
pool. Any clash in `unavoidable` survives every permitted withdrawal
because the fixed premises already prove both signs.

Otherwise the search tries nonempty withdrawals by size and then key,
at most 2^n − 1 for n distinct unprotected keys. With `325` protected,
limit 1 tries only dropping 381. The empty list with `truncated` true
leaves the question unresolved. Limit 3 finishes the search.

A withdrawal containing a known repair counts toward `checked` but
needs no new closure. For every other candidate the search recomputes
closure from the survivors and fixed trials. Since all smaller sets
came first, no reported repair contains a successful proper subset.
The search continues after a singleton succeeds because other minimal
repairs can be larger. Time and output can grow exponentially.

Explanations add one closure per dropped key per reported repair,
at most `n * checked` and two in the wills example. They leave
`checked`, `max_checks` and truncation unchanged. Without explanations
there is no extra closure or `restored` field.

`python3.12 -B -m unittest tests.test_local_conflicts` checks the
survivors afresh, including a synthetic duplicate attribution with
repairs of different sizes. These simulations change no grants or
certificates.
