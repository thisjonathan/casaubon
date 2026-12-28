# Can a clash be attributed to one historical speaker?

Arius’s letter and the creed of Nicaea both contain οὐκ ἦν. Did the
Son once lack existence? A reader who took every occurrence of “he was
not” as an assertion would find agreement where the council records
a condemnation. Yet taking the condemnation seriously raises a second
difficulty. If the evidence yields **both** an affirmation and a denial,
who has contradicted himself?

**Neither witness does so in these passages as read here.** The two
proofs belong together only when we pool the evidence. A reader can
also incur a contradiction alone, but to do so in this example the
reader must take on a further commitment.

[The two passages](#which-grounds-support-each-side) · [The readers’ trial](#reading-the-results) · [Reproduction](#which-grants-suffice-for-a-clash)

## Which grounds support each side?

Near the close of his letter to Eusebius of Nicomedia, Arius has
turned from [reporting his opponent’s teaching](../../sources/01-nicaea/README.md)
to stating his own position. In the [opening clause of §4](../../sources/catalog.json#L18-L31)
the catalog glosses a series of alternatives as “And before he was
begotten or created or appointed or established, he was not.” The
[Urkunde 1 entry](https://www.fourthcentury.com/urkunde-1/) uses the
Theodoret column (GCS 44, pp. 25–26). The catalog notes variant wording
in the other Greek column. Isolating the first alternative gives the
claim that before his generation the Son did not exist. This is what
`priorabsence(word)` affirms.

In the [second proposition reported in the closing anathemas](../../sources/catalog.json#L65-L78),
πρὶν γεννηθῆναι οὐκ ἦν, the catalog gives “Before he was begotten he
was not” ([Urkunde 24](https://www.fourthcentury.com/urkunde-24/),
Greek after Dossetti). The excerpt stops short of telling us what
the council does with those words. The [editorial mapping](../../sources/01-nicaea/case.json)
takes the condemnation to warrant `!priorabsence(word)`. If the excerpt
licensed only a report of someone else’s words, withholding that grant
would leave just the affirmation.

The proof records cite [`Arius`, Theodoret, *Church History* I.4, close of letter](https://www.newadvent.org/fathers/27021.htm)
and [`325`, Closing anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm).
These registry references differ from the catalog’s edition links.
Only local excerpts, glosses, notes and mappings were consulted.

## Reading the results

The [Nicene dialogue](../../sources/01-nicaea/dialogue.txt) gives the
letter to Reader and the creed to Defender. Both are invented readers.
Asking what they **share** retains only conclusions each can establish
independently. They agree that the Father begets the Son
(`begotten(word,father)`). Neither sign of prior absence survives that
comparison.

Pooling instead makes both sets of premises available for one question.
The first five moves below reduce the dialogue to the dispute over
prior absence. The rest test what would happen if Defender personally
conceded the very proposition the council condemns.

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

The joint question leaves Defender’s answer unchanged. In the
[pooled certificate](../../agda/Sessions.agda#L78-L91), one proof uses
the letter and the other the creed. Defender’s private `BOTH` needs no letter.
Defender still has the creed, but now supplies the affirmation by a
[local commitment](../dialogues/README.md#commands). The interpreter
shows the earlier opposition before recording that commitment and
immediately reports the resulting clash. Discharging the supposition
removes the affirmation. Attributing it to the council would turn a
reader’s experiment into a historical claim.

The joint answer illustrates the [theorem on whole documents](../research/theory.md#one-theorem-about-all-selections).
For the registered collection, each sign provable in a pool already
follows from some document in it. The witness can differ between signs.
Consequently a minimal clash on one question needs at most two whole
documents, one supplying each sign. A single document would suffice
if its own closure contained both. Even then historical attribution
would require checking whose voices the mapping combined. The theorem
does not extend this guarantee to arbitrary local commitments.

## Which whole documents could we drop?

Arius also places the Son [before the ages](../../sources/catalog.json#L2-L16)
in §3. If existence before the ages excluded any prior absence, the
letter alone would yield the very clash we have just located between
witnesses. The rules leave the kind of priority undecided. Thus adding
[`381`, Exposition of the 150, Son](../../sources/03-constantinople/case.json),
which also grants `beforeages(word)`, supplies no second route to denial.

Of the eight subsets of these three documents, only the pair
`325`, `Arius` and the full set yield both signs. Keeping `381` fixed,
we can therefore clear every clash by dropping either member of the
pair. Dropping both would leave prior absence `OPEN` within this fragment,
but either deletion already suffices. These hypothetical repairs give
no reason to prefer one witness. [Retractions](../retractions/README.md)
ask what happens if we withdraw individual grants instead.

### Why does each document have to go?

The answer changes when two witnesses agree against a fixed assumption.
Both [`681`, Exposition, natural volitions and action](https://www.papalencyclicals.net/councils/ecum06.htm)
and [`2014`, Cairo agreement §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
[grant two natural wills](../../sources/07-wills/case.json). Suppose a
reader insists on exactly one natural will. Each exact count excludes
the other, so restoring either document alone revives clashes on **both**
counts. As long as the trial stands, both documents must go.

Cairo itself speaks of one **personal** will. Taking “one” in that sense
leaves both documents in place without a clash. The [counterposition](../../sources/11-counterpositions/README.md)
tests a hypothetical count of natural faculties. It supplies no quotation.

## Which grants suffice for a clash?

The examples run offline from the repository root. The catalog retrieves
the two Greek occurrences, while the dialogue and comparison show the
difference between pooling and agreement. Each dialogue block here
starts in a fresh `python3.12 -B dialogue.py` session with no documents,
commitments or readings.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common 325 Arius
```

For a check on the repairs, `use` replaces the shared documents for
each successive question.

```text
use 325 Arius 381
A ? priorabsence(word)   # BOTH
use Arius 381
A ? priorabsence(word)   # SUPPORTED
use 325 381
A ? priorabsence(word)   # OPPOSED
```

Omitting `381` from the first two-line trial preserves `BOTH`.
Changing the question to `count(naturalwills,two)` in the full pool
gives `OPEN`. Neither sign follows even in the presence of the other
clash. A signed denial requires a grant or deduction. Failure to derive
a claim supplies neither that denial nor a constructive proof of
impossibility.

### Finding conflicts and their grounds

A query search takes one [typed formula](../dialogues/README.md),
at least one document or hypothetical assumption and a positive work limit.

```sh
python3 -m casaubon.conflicts 'priorabsence(word)' --doc 325 --doc Arius --doc 381 --max-checks 8
python3 -m casaubon.conflicts 'count(naturalwills,two)' --doc 681 --assume 'One=count(naturalwills,one)' --max-checks 4
```

Each distinct, case-sensitive `--doc` key contributes all its mapped
grants as one unit. Repeated `--assume NAME=FORMULA` options supply
separate hypothetical signed grants. Names must be unique ASCII
alphanumeric strings beginning with a letter. Two names for the same
formula remain alternatives. They label trials, never historical speakers.
The search imports no background books, local commitments or phrase
readings. Shell quotes protect parentheses and `!`.

The first search finds one minimal conflict, `doc:325, doc:Arius`,
in eight checks. The second takes four checks. Here `681` supports
two directly and the trial supplies one, from which
`naturalwillsOneExcludesTwo` derives the denial of two. Removing the
trial leaves `SUPPORTED`. A limit of three checks misses the pair.

For the first search, one pair suffices to show the separate grounds.
The two proofs share no documents, URLs or direct grants.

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

Each side gives an inclusion-minimal set of whole documents and hypothetical
trials, plus one `proof` built from that set alone. A signed negative query
comes first when requested. The original `proofs` still describe the pooled
conflict and may select different routes. Compare the paired trees at three
levels, also available with `--json`.

* `shared_urls` intersects exact registry URLs. For instance,
  [431 and Cyril12](../../sources/04-ephesus/case.json) link to the same
  page even though their keys and locators differ.
* `shared_documents` intersects document keys, even when different premises
  come from the same document.
* `shared_grants` lists the common direct leaves by key and signed claim,
  including locator and URL. Repeated leaves count once. Rules and
  hypothetical assumptions supply no document links. These comparisons
  concern the displayed proofs only. Catalog excerpt URLs are separate.

Every smaller subset has already been checked. A ground qualifies when it
derives its sign and every single deletion loses that sign. Any two opposing
grounds inside a minimal conflict must cover it together, since their union
already derives both signs. Pairs follow subset order, query side first,
then opposite side within each query ground.

Use a positive integer for `--max-pairs` in query mode only. Omit it for
the original output. It works with `--explain-pooling`. The search caches
one tree per minimal ground per sign without additional graph checks.
Memory can grow exponentially. Each conflict filters these grounds and
emits at most the requested number of pairs. `pairs_truncated` flags further
pairs for that conflict independently of the subset limit. At six checks
in the three-document query the conflict and its only pair are already known, while
the full context remains unchecked. Run
`python3.12 -B -m unittest tests.test_conflict_paths` for independent closure
checks and synthetic overlap examples.

### Would crucifixion alone sustain the clash?

In [Anathema 12](../../sources/catalog.json#L126-L139) Cyril asks for
confession of both suffering and crucifixion in the flesh. The
[local reading](../../sources/04-ephesus/README.md) takes each clause
to concern the Word in his human nature. Suppose a reader, labelled
`T`, denies precisely that the Word suffered in this respect. With
`Cyril12` and `T`, even a request for four proof pairs returns just one.
The direct assertion answers the reader, and both clauses belong to
the same document. The displayed proof leaves us unable to tell what
would happen if an editor retained only the crucifixion clause.

The answer then depends on permission to infer suffering from
crucifixion (`cross`). With permission the pool still yields `BOTH`.
Without it only the reader's denial remains. If the editor instead
retains or drops the **unedited passage**, keeping the crucifixion always
keeps the explicit assertion too. The inference remains valid when
permitted, but it disappears from the minimal requirements for a clash.

The distinction survives a second source of evidence. In the
[mapping of Cyril's second letter](../../sources/04-ephesus/case.json#L4-L20)
under `431`, identifying Mary's child with the Word and affirming the
child's human suffering require two different passages. Even at passage
scale, those premises need `passion` to carry the attribution to the
Word. The letter's denial concerns **divine** suffering. Only the trial
denies human suffering here. Pooling the grants asks what one can
derive from them together, while comparing the witnesses would require
checking each separately.

This is an instance of the [minimal support argument](../research/theory.md#when-do-shared-permissions-force-a-clash).
In a finite pool, any selection proving both signs contains a minimal
support for each, hence their union. Conversely, retaining that union
preserves both proofs by monotonicity. Removing supersets therefore
gives exactly the minimal clashes. When grants travel together, replacing
each by its document and locator preserves containment in every allowed
selection of passages. Minimizing again removes the redundant route
through `cross` while preserving the independent one through `passion`.

An editor who withholds a grant changes what keeping the passage means.
Every proof that avoids the omission contains a minimal support that
also avoids it. Conversely, every surviving support still suffices when
its grants and permissions are retained. We can therefore discard the
grant routes that use the omission, then replace the remaining grants
by their locators and minimize again. Starting with the unedited passage
requirements would lose the very route through `cross` that the shorter
reading needs.

The scale of withdrawal can even decide whether an unrelated conclusion
survives, as the [trial with Gregory’s Letter 101](#can-a-reader-withhold-the-passion-claims-and-keep-marys-title)
illustrates.

The Python function `clash_requirements` returns both scales for one
pool. Each triple lists evidence pairs, required rule permissions and
required trial names. All named trials can be withdrawn independently,
even when their formulas agree. Only the rules listed in `rules` vary.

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
graph, the search charges one check per reachable proof step below
either sign, one per union in each premise product and one per pair
of opposite supports. When the second letter joins the anathema,
ten checks precede the final three pairs.
An unaffordable product stops the search before that product starts,
so `checked` can fall short of the limit. Truncation gives
`truncated=True` and `families=None`. Two empty families mean a completed
search found no clash. Projection and subset comparisons cost no extra
checks. The budget counts candidates, and time and space can still grow
exponentially. The options and output of `analyze` are unchanged.

### What if the reader supplies the affirmation?

In Python, replacing Arius’s letter with a named trial gives the same
pooled verdict. The affirmative proof now ends at the reader’s assumption.
With no documents selected, that assumption stands alone.

```python
from casaubon.conflicts import analyze

query = "priorabsence(word)"
trial = [("Yes", query)]
pooled = analyze(query, docs=["325"], assumptions=trial, max_checks=4, max_pairs=1)
alone = analyze(query, docs=[], assumptions=trial, max_checks=4)
assert (pooled["full_status"], pooled["checked"]) == ("both", 4)
assert (alone["full_status"], alone["checked"]) == ("supported", 2)
```

Both `analyze` and `repairs` accept an iterable of document key strings
for `docs`, including a list, tuple, set or generator. Repeated keys count
once. A single key needs a collection such as `["325"]`. Both `"325"` and
`""` raise `ValueError` before the search begins. An empty collection
in `analyze` requires at least one trial. Each trial pairs a name with a
signed formula string, as in the [dictionary example](#how-does-a-trial-preserve-a-denial)
below.

### Searching for repairs

Repair mode omits the positional query and tests **all** clashes.
Repeated `--protect` options keep selected `--doc` keys fixed. All
`--assume` trials stay fixed too.

```sh
python3.12 -B -m casaubon.conflicts --repairs --doc 325 --doc Arius --doc 381 --protect 381 --max-checks 3
python3.12 -B -m casaubon.conflicts --repairs --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3 --json
python3.12 -B -m casaubon.conflicts --repairs --explain --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3
```

The first search protects `381` and finishes in three checks. The
second returns the sole repair dropping both `2014` and `681`.
The third restores each dropped key separately to the same survivors,
keeping protected documents and trials in place. Both restorations
give `BOTH` for `count(naturalwills,one)` and `count(naturalwills,two)`.

With `--explain --json` or Python's `repairs(..., explain=True)`, each repair gains
a `restored` mapping from dropped keys to sorted lists of all claims with
both signs. An empty drop gives `{}`. A restoration undoes one deletion,
so a clash must return by inclusion minimality, even in a truncated report.
This explains necessity within that repair. Other repairs may keep the key.

The Python API returns the same fields as JSON. With `325` protected
instead of `381`, the first two candidates give a partial result.

```python
from casaubon.conflicts import repairs

r = repairs(docs=["325", "Arius", "381"], protected=["325"], max_checks=2)
assert r["baseline"] == ["priorabsence(word)"] and r["truncated"]
assert r["repairs"] == [{"drop": ["Arius"], "keep": ["325", "381"]}]
```

### Can a reader withhold the passion claims and keep Mary’s title?

In [Gregory’s Letter 101, contrast of flesh and divinity](../../sources/catalog.json#L175-L190),
the catalog glosses the adjectives in terms of capacity. The
[mapping for `Gregory101`](../../sources/12-gregory/case.json) goes further.
It affirms that the Word suffered in the human respect and denies that
he suffered in the divine respect. A reader who takes the adjectives
alone as evidence might suspend both judgments. Why should that cost
the reader Gregory’s affirmation of *Theotokos*? The three grants
share a single locator in the mapping.

To make the cost visible, suppose a reader **denies** that the Word
suffered in the flesh and **affirms** that he suffered in his divinity.
These hypothetical commitments go beyond suspending judgment. Neither
is attributed here to Gregory or Cyril. With
[`Cyril12`, Anathema 12](../../sources/catalog.json#L125-L139)
in the pool, dropping whole documents to clear both clashes removes
both witnesses. Even dropping just the relevant passages loses the
only grant of the title, since it goes with Gregory’s passion claims.

At the level of individual grants the title survives. Both repairs
withdraw Gregory’s two event claims and Cyril’s direct affirmation of
suffering. They differ over Cyril’s second clause. As long as the
reader accepts [`cross`](../../casaubon/corpus.py#L72-L73), crucifixion
in the flesh still entails suffering in the flesh, so the crucifixion
grant must go too. Withholding that inference lets the reader keep
the grant. Neither choice alters the registered reading or establishes
which inferences the authors accepted. The external editions were
not consulted.

The Python function `preserving_repairs` tests whether the **pool**
can still prove each signed formula in `preserve`. Cyril’s selected
anathema alone supplies no proof of the title. Establishing
[agreement between speakers](../research/sign-repair.md#which-agreements-survive)
would require a surviving proof in each speaker’s separate account.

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

What if the editor records only what Gregory’s adjectives establish
about capacity? Omitting the two event grants leaves Mary’s title at
the same locator. Now the reader can clear the sole remaining clash
over human suffering by withdrawing Cyril’s passage alone. Withholding
`cross` would accomplish nothing while Cyril still affirms suffering
directly. If the editor also shortens Cyril’s record to crucifixion,
the clash looks exactly the same, yet **withholding the inference now
suffices**. The reader can keep both passages.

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

At either scale, `omissions` sets the editorial reading **before** the
search computes `baseline` and the proofs of protected signs. Each tuple
must pair a selected document with one of its direct signed grants.
Invalid entries raise `ValueError`. A nonempty list of distinct omissions
appears in sorted order in the report, separate from withdrawals.
Keeping a passage retains only its remaining grants. A matching trial
or another witness can still supply the omitted sign.

The [support argument](../research/sign-repair.md#why-can-an-apparently-redundant-grant-matter)
applies at either scale. Withdrawals cannot introduce a new proof, so
only clashes in `baseline` need attention. For each clash, every union
of an affirmative support and a negative support must lose at least
one member. If a passage, grant, rule or trial occurs in every proof
of a protected sign, withdrawing it would defeat that goal. The search
therefore removes such choices from each union before counting combinations.
An empty union now proves that no repair exists. For example, Gregory’s
passage supplies the only proof of the title in the unedited pair above.
The passage must stay even though its claims clash with the trials.

When several proofs remain, individual withdrawals can be harmless yet
jointly destroy them all. The search therefore checks that each minimal
withdrawal leaves at least one proof of every protected sign intact.
A larger withdrawal cannot restore a lost proof.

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
union and denies fusion. A reader who accepts both grants can keep
Cairo. A trial affirming `fusion` instead would clash with the text.

`analyze`, `repairs` and `preserving_repairs` take `assumptions` as an
iterable of ordered `(name, formula)` pairs. The first field labels the trial and the
second supplies its hypothetical grant.
For example, `("union", "fusion")` affirms fusion under the name
`union`, so the only whole-document repair drops Cairo. Reversing the pair affirms
union and leaves Cairo’s denial of fusion unchallenged.

A tuple, list or one-shot iterator can supply the two fields in order.
All three reject a row implementing `collections.abc.Set`, including
`set` and `frozenset`, with `ValueError` before the search begins. Set
membership alone cannot say which field supplies the grant. A set of
document keys such as `docs={"2014"}` remains valid because every key
plays the same role.

For a dictionary, `mapping.items()` keeps each name with its signed
formula. Passing `[mapping]` raises
`ValueError` because iterating the dictionary alone yields only its keys.

```python
from casaubon.conflicts import repairs

mapping = {"union": "union", "fusion": "!fusion"}
r = repairs(docs=["2014"], assumptions=mapping.items(), max_checks=1)
assert r["assumptions"] == mapping and r["baseline"] == []
assert r["repairs"] == [{"drop": [], "keep": ["2014"]}] and r["checked"] == 0
```

## Limits and verification

Subsets run in increasing size, with document keys sorted first and trial
names sorted second. Each costs one graph construction, including the empty
set. A complete search of n units takes 2^n checks. Memory can also grow
exponentially.
INCOMPLETE leaves the full verdict unknown. An empty partial list cannot
rule out a conflict. Both complete and partial reports exit successfully.
Invalid input exits with code 2.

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

Run `python3 -B -m unittest tests.test_conflicts` to compare the
[provenance graph](../../casaubon/provenance.py) search against independent
[dialogue closure](../../casaubon/dialogue.py) over every subset of the test
domains. The tests check every proof step against the shared registry and rules.
The search and the private trial add no Agda certificates.
[Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes),
including the judgments of the original Nicene dialogue. The historical
readings remain open to review.

### Repair search limits

* Explanations cost one additional closure per dropped key per reported
  repair, at most `n * checked` for n unprotected keys. The example adds
  two closures. They leave `checked`, `max_checks` and truncation unchanged.
  Without the option there is no extra closure or `restored` field.
* Two initial closures are outside the positive budget. A clash-free
  `baseline` gives one empty drop, even for an empty pool. If the protected
  documents and fixed assumptions alone clash, `unavoidable` lists those
  claims. Every allowed survivor pool contains their proofs. No repair
  exists, even if other clashes could be removed.
* Otherwise count nonempty drop sets by size and then key. At limit 1
  in the example with `325` protected, only dropping 381 was tried. An empty list with
  `truncated` true leaves the search unresolved. Limit 3 finishes it.
  The bound is 2^n − 1 candidates for n distinct unprotected keys.
  Time and output can grow exponentially.
* Supersets of a known repair count toward `checked` but need no closure.
  For each other candidate, recompute pooled [closure](../../casaubon/dialogue.py)
  from the kept documents and fixed trials. Every smaller subset has
  already been considered, so no reported drop contains a successful
  proper subset. This is inclusion minimality. Search continues past
  the minimum size, even when a singleton succeeds.

Run `python3.12 -B -m unittest tests.test_local_conflicts` for fresh survivor
checks, including a synthetic duplicate attribution that produces repairs
of different sizes. These simulations change no grants or certificates.
