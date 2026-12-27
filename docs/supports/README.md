# On what grounds do Cyril and Leo say that the Word suffered in the flesh?

In Leo’s letter the Son of God “is said to have been crucified and
buried.” If *is said* merely reports what others say, what grounds
have we for attributing suffering to the Word on Leo’s authority?
Cyril’s twelfth anathema makes suffering itself part of the confession
he requires. The difference matters even though **each passage on its
own supports the same judgment** under the readings adopted here.

In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
the qualification σαρκὶ occurs twice, once with παθόντα and again with
ἐσταυρωμένον. The local Greek record glosses the object of the confession as “The Word of God having suffered
in flesh and been crucified in flesh.” Taking the content of the
confession as given and reading both occurrences as specifying the
human respect, the editor grants `Cyril12` two claims about the Word.

The [Latin text](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
of Leo’s *Letter 28 to Flavian*, V, opening paragraph, appears in the
catalog as “Et rursum Filius Dei crucifixus dicitur ac sepultus”.
The local gloss reads “And again the Son of God is said to have been
crucified and buried.” The [case notes](../../sources/04-ephesus/README.md#god-suffered)
take *dicitur* to authorize the attribution to the Son, whom the editor
identifies with the Word. Where Cyril repeats the qualification, Leo’s
reader depends on the surrounding contrast with divinity to locate the
crucifixion in the flesh. On this reading the contrast supplies the
respect without adding a separate assertion of suffering.

| Passage | Direct grants in the [mapping](../../sources/04-ephesus/case.json) | Did the Word suffer in the flesh? |
| --- | --- | --- |
| [cyril-cross](../../sources/catalog.json#L125-L140) · [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12 | `suffered(word,human)` and `crucified(word,human)` | SUPPORTED directly and by `cross` |
| [leo-cross](../../sources/catalog.json#L141-L155) · [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph | `crucified(word,human)` | SUPPORTED only by `cross` |

The two witnesses thus share a ground as well as a conclusion. The
[rule `cross`](../../casaubon/corpus.py#L70-L73) takes crucifixion in
the flesh to entail suffering in that same respect. Cyril could lose
his direct grant of suffering and still reach the conclusion exactly
as Leo does. Conversely, [withholding the rule](../sensitivity/README.md)
would leave Cyril’s direct testimony intact but make the question
`OPEN` for Leo alone. Neither sign would follow in that fragment.

Reading *dicitur* as mere report would have a different consequence.
Leo’s only grant would disappear, so even with the rule in force we
would lose Leo as an independent witness. The two documents pooled
would still yield `SUPPORTED` through Cyril, but a comparison of what
each establishes separately would no longer include suffering. Counting
Leo’s language of suffering as a direct assertion instead would give
him a second proof without adding another document.

These alternatives concern the editorial readings. Only local catalog
records, mappings and notes were consulted. The linked editions and
translations are references. Leo’s letter is a later comparison with
Cyril, separate from the proceedings at Ephesus.

## Which documents suffice for each sign?

Cyril’s [second letter](../studies/04-ephesus.md) offers a third way to
reach the judgment. In [`431`](https://www.papalencyclicals.net/councils/ecum03.htm),
“Cyril II, suffering” grants the human
suffering of Mary’s child, `suffered(child,human)`. “Cyril II, union
and birth” identifies that child with the Word, `sameperson(child,word)`.
Together they allow the rule `passion` to change the name of the sufferer
while preserving the human respect. Neither premise needs a claim about
crucifixion.

A **minimal support** is a set of documents that establishes a sign and
would cease to do so if any member were removed. Across all eight subsets
of `431`, `Cyril12` and `Leo28`, the empty set establishes neither sign.
Each document alone establishes `suffered(word,human)`, and even the
three together yield no denial. So there are three minimal supports,
although the anathema alone offers two proofs.

This is an instance of the [theorem on pooling whole documents](../research/theory.md#one-theorem-about-all-selections).
In this collection every sign derivable from a pool already follows
from some member. Even the two premises of `passion` come together
in the only document that supplies the child’s suffering. The theorem
explains why no larger minimal set is needed. It cannot tell us which
proof would survive a change in the reading of *dicitur*.

## When do two letters suffice where neither alone will do?

Suppose a reader accepts the recorded premises but questions one of
the two inferences. Can we choose the documents before we learn which
inference the reader disputes? **The twelfth anathema still suffices on its own.** Its
direct confession survives even if the reader rejects both inferences.

Cyril’s second letter and Leo’s letter together give a different answer.
Without `cross`, Cyril’s identification of the sufferer carries the
argument by `passion`. Without `passion`, Leo’s attribution of crucifixion
suffices by `cross`. Each letter is indispensable to the pair because
each answers the objection that defeats the other. Withhold both rules
at once and the pair leaves the question `OPEN` in this fragment.
Reading *dicitur* as mere report would remove Leo’s contribution and
leave the anathema as the only minimal support among these three
documents that survives either objection.

The [argument about permissions](../studies/04-ephesus.md) explains
why the proofs can differ. The pooling theorem fixes the rules, whereas
here **the pool must stay fixed while the rules vary**. More generally,
for finitely many trials on a finite collection, take one minimal support
for the same sign in each trial and form their union. Every such union
succeeds throughout, since adding documents preserves a proof under
each fixed set of rules. Conversely, any pool that succeeds throughout
contains a minimal support for each trial and hence contains one such
union. Keeping the inclusion-minimal unions therefore gives exactly
the answers. Here choosing the anathema twice yields the singleton,
while choosing the other witness in each trial yields the pair.

## How many witnesses can be indispensable?

Across the whole collection Leo has a counterpart. The [mapping of
Constantinople II](../../sources/06-one-nature/case.json) credits `553`
with crucifixion in the flesh at Anathema 10. Like Leo, the council
can therefore complement Cyril’s second letter when `passion` is
withheld. By contrast, the [mapping of Gregory’s Letter 101](../../sources/12-gregory/case.json)
at “Ep. CI, attribution of the passion and the Marian title” grants
suffering directly. Gregory therefore stands alongside the twelfth
anathema, although his mapping gives no second route through
crucifixion. This result depends on the editor’s reading of the wider
argument. The [catalog excerpt](../../sources/catalog.json#L175-L190)
speaks of capacity. [Withholding the attribution of an event](../studies/12-gregory.md#who-suffered)
would remove Gregory from both lists of suppliers.

Could a different argument require three witnesses? The
[all-selections theorem](../research/theory.md#one-theorem-about-all-selections)
applies separately in each trial once its remaining rules pass the
supplier test. For a given sign, a pool then succeeds exactly when it
meets every trial’s set of individual suppliers. In a minimal such
pool each document must be the **only** supplier in the pool for some
trial, since otherwise we could remove it. Two documents cannot be
the sole supplier for the same trial. Thus the number of distinct
trials bounds the size of every minimum.

Without `cross`, the suppliers are `431`, `Cyril12` and `Gregory101`.
Without `passion`, they are `553`, `Cyril12`, `Gregory101` and `Leo28`.
The two witnesses common to both lists already suffice alone. Of the
three possible pairs among the remaining witnesses, only the two
containing `431` cover both trials. Putting Leo beside the council
duplicates the very inference that the first objection removes.
Neither trial has a supplier of the denial.

## What if the passage itself is lost?

Returning to the three documents on suffering, how much protection
do Cyril’s two proofs afford? Both clauses belong to the same passage,
“Twelve Anathemas, 12”. Withdrawing it removes the direct
assertion of suffering along with the crucifixion from which `cross`
could recover it. The two proofs therefore count as one source of
evidence for this question. In `431`, by contrast, the two premises of
`passion` come from different passages. Losing either breaks the argument.
Since each of the three documents can lose its proof but no single
passage loss affects two documents, **every pair suffices**.

If a reader can also withhold one inference, all three documents become
indispensable. When the anathema is lost, only Leo can answer a reader
who withholds `passion`, and only the second letter can answer one who
withholds `cross`. When the anathema survives, its direct assertion
settles the question even if another passage and one inference are lost.
The two letters alone fail if Leo’s passage and the use of `passion`
are lost together. Reading *dicitur* as mere report would defeat even
the full pool in the trial that removes the anathema and `passion`.

This is another instance of the minimal-union argument. Fix the lost
passage and the disputed rule for each trial, allowing either or both
to remain available. A passage outside a chosen pool has no effect,
so the same trials apply to every subset. Adding documents still
preserves each surviving proof. The earlier bound of two witnesses
counted only the two rule trials, whereas each can now be combined
with different losses of evidence.

## What if an editor keeps only one of Cyril’s two claims?

An editor who records only crucifixion in the twelfth anathema can
still infer suffering by `cross`. An editor who records only suffering
needs no inference at all. So if the passage remains available and
the editor may withdraw any one direct grant, **the anathema alone
suffices**. The two letters together also suffice because a change to
one leaves the other intact. These are the same two minimal supports
we found when a reader could dispute either rule. Yet Leo’s letter
can answer an objection to `passion` only while the reader accepts
`cross` and the editor retains Leo’s attribution of crucifixion.

That difference decides the result when we allow both kinds of
objection in a single trial. If the editor withdraws the anathema’s
direct grant of suffering and the reader rejects `cross`, only the
second letter can supply the conclusion. Conversely, if the editor
withdraws Leo’s attribution and the reader rejects `passion`, only
the anathema suffices. Together **Cyril’s two texts form the unique
minimal pair**. Whenever the anathema loses its direct assertion, it
can still supply crucifixion. Either `cross` is available to complete
that proof or the second letter can supply both premises of `passion`.

Losing the whole anathema would make Leo indispensable again in
the trial without `passion`. Reading
*dicitur* as mere report would defeat that last argument while leaving
Cyril’s pair sufficient under individual grant withdrawal.

## What would it take to lose every proof?

Suppose we read Leo’s *dicitur* as mere report, withhold the inference
`passion` and omit Cyril’s direct assertion of suffering from our account
of Anathema 12. The Word’s suffering still follows. Cyril’s own
crucifixion clause supplies exactly what we declined to take from Leo.
If instead the whole anathema drops out, that last proof disappears too.
Neither sign then follows in these fragments. Losing support gives us
no evidence for a denial.

There are **six minimal withdrawals at either scale** in the original
pool of `431`, `Cyril12` and `Leo28`. The count conceals a difference.
At passage scale we must lose the anathema. We can then block Leo’s
argument in two ways, by losing his passage or withholding `cross`.
Each combines with three ways of blocking the second letter, since we
can lose either of its two premises or withhold `passion`. Each of the
six combinations therefore costs three withdrawals.

At grant scale we must give up Cyril’s direct assertion of suffering.
Withholding `cross` still blocks both crucifixion arguments in one move.
Keeping it requires withdrawing **both** attributions of crucifixion.
The same three choices for the second letter now give three minima
of size three and three of size four. Restoring any one member of a
minimum restores a proof.

This applies the [antichain argument](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
to losses. A sign established at baseline disappears exactly when the
withdrawals meet every minimal proof requirement. An untouched requirement
still suffices, and every proof contains a minimal requirement. Choosing
one loss from each requirement and taking their union therefore generates
all minimal withdrawals after removing supersets. We can discard supersets
at each step because further unions preserve inclusion. The argument
depends on having all the alternatives, including any proof that draws
its premises from different documents.

## When would a reader notice the shorter confession?

The six ways of losing every proof answer only half the editorial
question. Suppose one account of Anathema 12 records both clauses
and another keeps only crucifixion. What could a reader withdraw
from **both** accounts and still establish suffering from the fuller
account alone?

With the rules fixed, no loss of whole passages can do this. As long
as the anathema survives, its crucifixion clause suffices by `cross`.
Once it goes, the two accounts have exactly the same evidence left.
An editor who can withdraw individual grants has more freedom. Both
Cyril’s and Leo’s crucifixion grants must go, leaving Cyril’s direct
affirmation of suffering intact. To block the remaining argument in
`431`, the editor can withhold either the identity of the child with
the Word or the child’s suffering. These are the **two minimal ways**
to distinguish the accounts with the rules fixed.

If the reader can also withhold inferences, even whole passages suffice
as units of evidence. Withholding `cross` leaves the anathema in place
while disabling both arguments from crucifixion. The reader can then
withhold `passion` or withdraw either “Cyril II, union and birth” or
“Cyril II, suffering”. Each pair leaves the fuller account `SUPPORTED`
and the shorter one `OPEN`. Withdrawing the anathema as well makes
both answers `OPEN`. A further loss can erase the very difference
that the first two exposed.

### Can the denial of divine suffering survive the comparison?

One of those three pairs costs the reader a qualification central to
Cyril’s argument. In [Cyril’s second letter, §2](../../sources/04-ephesus/README.md),
the child suffers, yet the Word does not suffer in the divine respect.
The [mapping for `431`](../../sources/04-ephesus/case.json#L16-L19)
places both claims in “Cyril II, suffering”. Withdrawing that passage
along with `cross` exposes the difference between the two readings of
Anathema 12 at the price of the only explicit denial of divine suffering
in this pool. Leo’s contrast with divinity could supply a second denial
on a stronger reading. Here it serves only to locate the crucifixion
in the human respect.

If both accounts must still establish the denial, **two passage pairs**
remain. With `cross` withheld, the reader can still question the inference
`passion` or withdraw the passage identifying the child with the Word.
At the level of individual grants, all **six** minimal withdrawals survive.
Either withholding `cross` or removing both crucifixion grants blocks one
route. Each choice combines with three ways of blocking the other route,
since the reader can now withdraw the child’s suffering alone as well as
withhold `passion` or the identity premise. The difference between the
scales turns on what the editor can separate within the letter.

### What if the editors shorten different witnesses?

In [Letter 101, the contrast of flesh and divinity](../../sources/catalog.json#L175),
Gregory’s adjective describes a capacity. Does the letter warrant
attributing an event as well? The left account withholds that stronger
grant from `Gregory101` but keeps both of [Cyril’s participles](../../sources/catalog.json#L125)
in `Cyril12`, Anathema 12. The right accepts Gregory’s attribution and
records only crucifixion from Cyril. Each account pools the two witnesses
and establishes suffering. Yet either account can lose its proof first.

Withdrawing the anathema leaves **only the right** with a proof,
since Cyril’s direct testimony and his crucifixion clause disappear
together. Withdrawing Gregory’s passion passage leaves both accounts
able to infer suffering from Cyril. For **only the left** to succeed,
the reader must also withhold `cross`. If individual grants can go,
the asymmetry disappears. In either direction the reader can remove
the other account’s direct testimony and then withdraw either Cyril’s
crucifixion grant or permission to use `cross`. Neither account supplies
a denial of suffering in the human respect. Here the loss of the last
proof leaves the question `OPEN` within the selected fragment.

Both comparisons follow from the [rule cut criterion](../sensitivity/README.md)
applied to evidence and permissions together. For either sign, a minimal
withdrawal leaving only the left with a proof is **a minimal cut of the
right disjoint from some left proof requirement**. Indeed, any such
distinction contains a minimal right cut, possibly empty if the right
lacked a proof at baseline. Restoring everything outside the cut preserves
the surviving left proof. Conversely, every proper subset of such a cut
restores a right proof. Exchanging the accounts proves the other direction.
The shorter confession above is the special case where every proof in
one account is available in the other, so only the fuller account can
succeed alone.

The same argument covers **any collection of signed claims required
in both accounts**. For each claim on each side, at least one proof must
avoid the cut. The proofs can differ between accounts. If a larger
withdrawal meets these conditions, restoring inputs down to a minimal
cut preserves every one of those proofs by monotonicity. Thus filtering
the minimal cuts is complete. This is the downward closure under withdrawal
corresponding to [upward closure under addition](../research/theory.md#constructing-the-classes-without-a-table-of-partners).

### Can the inference outlast the testimony?

Suppose two editors divide [Anathema 12](../../sources/catalog.json#L125-L140)
between them. The left records only suffering in the flesh, the right
only crucifixion in the flesh. Both establish suffering while the reader
accepts `cross`. At passage scale the right needs everything the left
needs **and** permission to infer suffering. Withholding that permission
leaves only the left with a proof. No withdrawal can leave only the right,
since losing the passage would take the premise of the inference with it.

The [two derivations in Agda](../../agda/GrantSupports.agda#L187-L203)
share a document leaf. What happens if the editor can withdraw the grants
separately? The reader can now retract the direct attribution of suffering
without disturbing the argument from crucifixion. In the other direction,
withdrawing the crucifixion grant works just as well as withholding
`cross`. The [registered reading](../../sources/04-ephesus/case.json#L51-L60)
still grants both clauses. The difference lies in what can be lost together.

This is the directional form of the [minimal support criterion](../research/theory.md#constructing-the-classes-without-a-table-of-partners).
For a given sign, **the right can never succeed alone exactly when each
minimal right requirement contains some minimal left requirement**, counting
both evidence and permissions. Keeping any right proof then keeps a left
proof. Conversely, if a right requirement contains no left one, retaining
just those optional inputs alongside the fixed premises witnesses a
right-only proof. This converse assumes independent withdrawals. Requiring
other signs to survive or disappear can rule out that witness, but cannot
make an impossible direction possible.

### When must the other account fall silent?

The [opening clause of §4 in Arius’s letter](../../sources/catalog.json#L18-L31)
and the [second proposition quoted at Nicaea](../../sources/catalog.json#L65-L78)
both speak of the Son’s nonexistence before generation. Whose assertion
is it? The reading of `Arius` isolates the first alternative in his list.
The short excerpt from `325` omits the frame in which the council condemns
the proposition. Treating the quotation as an affirmation would let the
council supply the very claim we are trying to isolate in the letter.

With the condemnation recorded as a denial, omitting Arius’s affirmation
on the right already distinguishes the accounts. The left has evidence
for both signs and the right has only the denial. For the left to give
unopposed support and the right to fall silent, **the closing anathemas
must go**. Withdrawing that passage alone changes `BOTH` and `OPPOSED`
to `SUPPORTED` and `OPEN`. The latter records what the remaining
fragment leaves undecided.

Filtering the old minima would miss this answer. The only old minimum
is the empty withdrawal, and restoring the anathemas would restore the
denial. For a left-only result, a single cut must meet **every proof
of the selected sign on the right and every proof of each forbidden
sign on either side**. Any successful withdrawal contains a minimal
such cut. Restoring everything
outside it preserves the distinguishing proof and every required proof
on both sides, while the cut still blocks all the specified routes.
Conversely, removing any member of that cut revives at least one blocked
proof. This is the same minimal-cut argument applied to a larger family.

Whether such a cut leaves a witness standing depends on what can be
withdrawn separately. In `Cyril12` alone, suppose the shorter account
omits suffering and neither account may establish crucifixion. Withholding
`cross` would leave the crucifixion clause intact. Losing the whole
anathema would also cost the fuller account its testimony to suffering.
Only at grant scale can the editor withdraw crucifixion alone and leave
the first clause to speak for itself.

### When does keeping two claims settle the comparison?

Suppose the editors now allow crucifixion to remain in both accounts
and add Cyril’s second letter to each. They agree to retain the identity
of Mary’s child with the Word and the denial of suffering in the divine
nature. Can withdrawing whole passages or withholding `cross` still
expose the difference over Anathema 12?

In [the mapping of the letter](../../sources/04-ephesus/case.json#L4-L23),
retaining the identity commits both editors to keeping “Cyril II, union
and birth”. The denial commits them to §2, “Cyril II, suffering”, which
also attributes human suffering to the child. Together the passages supply both
premises of `passion`. As long as that rule stays fixed, even the
shorter account must conclude that the Word suffered in the flesh.

The result depends on who may speak for the denial. If both editors
also admit [Nestorius’s reply](../../sources/04-ephesus/README.md),
they can keep the denial while withdrawing Cyril’s suffering passage.
They must also withhold `cross`, since the shorter account still
records crucifixion. Those two losses suffice to leave only the fuller
account with a proof. Nestorius supplies no new attribution of human
suffering. His testimony changes which of Cyril’s passages the editors
can afford to lose.

The minimal-cut criterion gives a sufficient test for impossibility.
Each required sign has a family of proofs in each account where it
must survive. This includes the sign that distinguishes the winning
account. Within each family, the evidence and rule labels common to
every alternative are mandatory. Every admissible choice of surviving
proofs therefore retains the union of these intersections.
If that union contains a whole losing or forbidden proof requirement,
no admissible withdrawal can hit it. The converse fails. Two alternative
proofs could each depend on a different forbidden grant, leaving neither
grant in their intersection. The bounded search still has to decide
whether a cut can spare all the required signs.

## Can Chalcedon supply what Cyril’s letter has lost?

Suppose “Cyril II, union and birth” drops out of `431`.
We still have the child’s suffering.
The [final confession at Chalcedon](../../sources/05-chalcedon/case.json)
(`451`, “Definition, final confession”) supplies the identity of the
child with the Word. As long as the reader accepts `passion`, the two
fragments together recover the attribution that neither can now make
alone. Before the loss, `431` sufficed by itself. Reducing the proofs
to minimal sets of documents at that point would discard the very
argument we need after the loss.

Across the collection, suppose we again allow at most one passage loss
and one rule omission from `cross` and `passion` in each trial.
**Chalcedon appears in none of the five minimal sets** that survive
every such trial. It can replace the identification,
but it cannot replace the suffering clause. If that clause is lost
and the reader withholds `cross`, only a direct assertion will do.
The twelfth anathema and Gregory’s letter together give us two such
assertions, so one always remains. With just one of the two, we must
allow for the loss of its passage. We then need `431` when the reader
withholds `cross` and either `553` or `Leo28` when the reader withholds
`passion`. These choices give the other four minima. Reading Leo’s
*dicitur* as mere report would remove the two triples that rely on
his letter while leaving the pair intact.

The [minimal passage and rule requirements](../provenance/README.md#which-of-the-four-proofs-can-decide-the-verdict)
let us apply the same minimal-union argument even when witnesses divide
the premises. A proof survives a trial precisely when its requirements
avoid the withdrawals. Whenever a proof survives, any alternative
requiring a subset of its passages and permissions survives too.
The minimal alternatives therefore suffice. **Only after filtering
for the trial can we project the survivors to their document keys.**
A pool succeeds exactly when it contains one of the resulting sets. Combining
trials by union allows the proof to change while the pool stays fixed.
After each combination we can discard supersets, since adjoining the
same further witnesses preserves inclusion.

The argument works for either way of grouping the direct evidence.
At the level of grants, the two claims from Anathema 12 have distinct
keys. At the level of passages they share one. In either case the
withdrawal removes every use of the selected key. A proof whose
requirements form a subset of another’s survives whenever the other does.

## Reproducing the comparison

### Test individual withdrawals in Python

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=["431", "Cyril12", "Leo28"], max_checks=8,
            survive_rules=["cross", "passion"])
assert [s["documents"] for s in r["supports"][q]] == [["Cyril12"], ["431", "Leo28"]]
assert r["supports"]["!" + q] == []
assert r["full_status"] == "supported"
```

The Python keyword accepts an iterable of registered rule keys. A bare
string or an unknown key raises `ValueError`. An empty iterable gives
the ordinary report. Otherwise `survive_rules` lists the distinct keys
in sorted order. Each trial withholds just one key and restores all
others. The graphs retain all original proofs, so the pair shows both
arguments. A sign survives precisely when none of the selected rules
occurs in every proof of that sign. The [sensitivity calculation](../../casaubon/sensitivity.py)
checks this once per candidate graph, including rules used in premises.

On completion, `full_status` counts each sign only if the requested
pool proves it in every trial. For Leo alone the ordinary verdict is
`SUPPORTED`, but the withdrawal of `cross` leaves neither sign with
support across all trials, giving `OPEN` under this criterion.
Each subset still costs one graph build. With withdrawals,
`supplier_inclusion=True` alone leaves `certified` false because the
ordinary singleton shortcut would miss the pair. Four checks in the
example find only the anathema and leave
`full_status` null with `truncated` true. Eight exhaust the search.

### Combine a passage loss with an individual rule withdrawal

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
docs = ["431", "Cyril12", "Leo28"]
options = dict(docs=docs, max_checks=8, survive_passage_loss=True)
alone = analyze(q, **options)
joint = analyze(q, survive_rules=["cross", "passion"], **options)
assert [r["documents"] for r in alone["supports"][q]] == [
    ["431", "Cyril12"], ["431", "Leo28"], ["Cyril12", "Leo28"]
]
assert [r["documents"] for r in joint["supports"][q]] == [docs]
for result in (alone, joint):
    assert result["supports"]["!" + q] == []
    assert result["checked"] == 8 and result["full_status"] == "supported"
```

The Python switch `survive_passage_loss` defaults to `False`. When true,
the report records it and tests each sign with all passages present
and after removing all direct grants at any one `(document, locator)`.
This uses the case mapping even where no catalog excerpt is linked.
The test runs with all rules and again without each named rule
individually. A different proof may succeed each time.

Each subset costs one baseline graph build. In each rule trial the
search tracks which passages a proof needs. A passage indispensable
to any premise is indispensable to that inference, but only a passage
required by every alternative can defeat the conclusion on its own.
The returned graphs still show all baseline routes. Neither supplier
audit accounts for passage loss, so requesting either applicable audit
leaves `certified` false. By default, for *k* searched documents completion takes
2^k checks including the empty set. Seven checks here find the three
pairs in the first search and no support in the second. Both reports
remain truncated with `full_status` null until the eighth check.

### Withdraw one editorial grant

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
options = dict(docs=["431", "Cyril12", "Leo28"], survive_grant_loss=True)
alone = analyze(q, max_checks=3, **options)
joint = analyze(q, survive_rules=["cross", "passion"], max_checks=2,
                max_requirements=11, max_unions=52, **options)
assert [r["documents"] for r in alone["supports"][q]] == [["Cyril12"], ["431", "Leo28"]]
assert [r["documents"] for r in joint["supports"][q]] == [["431", "Cyril12"]]
for result in (alone, joint):
    assert not result["truncated"] and result["full_status"] == "supported"
    assert result["supports"]["!" + q] == []
```

The keyword-only `survive_grant_loss=False` leaves ordinary reports
unchanged. When enabled, the report records `survive_grant_loss=True`.
Each trial keeps all grants or withdraws one `(document, signed claim)`
with all rules available and again with each named rule omitted separately.
The same claim in another document, other claims at the same locator
and independent inferences remain available. This hypothetical editorial
change leaves the source mapping intact. Selecting `survive_passage_loss`
at the same time raises `ValueError`.

Grant loss always uses `minimal_requirements` with `unit="grant"` and
the three limits below. Neither supplier audit certifies this search.
The joint example needs two graphs (the full pool and the pair), 11
requirement checks and 52 candidate unions. Lowering any one limit
by one gives `truncated=True` and `full_status=None`. The returned
graphs show the original proofs before any withdrawal.

### Find minimal simultaneous withdrawals

`minimal_withdrawals` fixes the pool and allows any combination of
evidence losses and named rule omissions. These are hypothetical trials.
The registered grants, rules and dialogue readings stay unchanged.

```python
from casaubon.supports import minimal_withdrawals

q = "suffered(word,human)"
for unit, budget in [("passage", 9), ("grant", 13)]:
    report = minimal_withdrawals(
        q, docs=["431", "Cyril12", "Leo28"], rules=["cross", "passion"],
        unit=unit, max_requirements=11, max_combinations=budget)
    assert not report["truncated"]
    assert report["families"]["!" + q] is None
    for evidence, rules in report["families"][q]:
        print(unit, len(evidence) + len(rules), evidence, rules)
```

Each sign’s family is ordered by total size, then lexically by the
two sorted tuples. Evidence keys are `(document, locator)` by default
or `(document, signed claim)` for grants. Rule labels occupy the second
tuple. Unlisted rules and any `local` mapping of signed claims to origins
remain fixed. A family of `None` means the sign was absent at baseline.
An empty tuple means it was established and no allowed withdrawal can
defeat it, as when a local grant supplies the sign directly.

Both limits default to 4096 and apply across both signs. After one
graph build, `requirement_checks` counts seeds and premise products
for the two signs and their dependencies. Then `combination_checks`
counts each pairing of a candidate withdrawal with one member of the
next requirement, before removing duplicates and supersets. A product
that would exceed its limit is skipped in full. Lowering either limit
in the example by one gives `truncated=True` and `families=None` for the
whole report. The limits exclude graph construction and comparisons
during minimization. Time and space can grow exponentially.

### Compare two accounts under the same withdrawals

`distinguishing_withdrawals` takes one hypothetical omission as a
`(document, signed claim)` tuple naming a direct grant in the pool.
The omission applies only to the shorter account, before grouping
grants by passage. Every subsequent loss applies to both accounts.
Leo’s reading stays fixed.

```python
from casaubon.supports import distinguishing_withdrawals

q = "suffered(word,human)"
for unit in ("passage", "grant"):
    for labels in ((), ("cross", "passion")):
        report = distinguishing_withdrawals(
            q, docs=["431", "Cyril12", "Leo28"], omit=("Cyril12", q),
            unit=unit, rules=labels, max_requirements=21, max_combinations=12)
        assert not report["truncated"]
        assert report["families"]["!" + q] == ()
        print(unit, labels, len(report["families"][q]))
        for evidence, rules in report["families"][q]:
            print(evidence, rules)
```

The counts are 0 and 3 for passages, then 2 and 6 for grants. At grant
scale each of the three ways of blocking the second letter combines
with either withholding `cross` or losing both crucifixion grants.
At passage scale the latter choice would lose the direct testimony too.

Each sign has its own sorted family in the same order as above.
`()` means agreement throughout the selected trials, even if neither
account ever establishes that sign. `(((), ()),)` means the accounts
already differ without a withdrawal. Local premises and unlisted rules
stay fixed. Both limits default to 4096. The requirement budget covers
both signs and both accounts together. Equal requirement families need
no cut calculation. The combination budget counts cut products as above,
excluding comparisons against surviving proofs. Either cutoff gives
`truncated=True` and `families=None`, leaving agreement undecided.

### Compare two sets of editorial omissions

`compare_withdrawals` takes two collections of direct grants from the
selected documents. Either collection can be empty, and the same grant
can appear in both. These hypothetical edits leave the registered grants unchanged.
Each account loses its specified direct steps **before** proof requirements
are minimized, so removing Cyril’s direct testimony can expose the inference
from the same passage.

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
for unit in ("passage", "grant"):
    report = compare_withdrawals(
        q, docs=["Cyril12", "Gregory101"], rules=["cross"], unit=unit,
        left_omit=[("Gregory101", q)], right_omit=[("Cyril12", q)],
        max_requirements=8, max_combinations=6)
    assert not report["truncated"]
    for side in ("left_only", "right_only"):
        signs = report["families"][side]
        assert signs["!" + q] == ()
        print(unit, side, len(signs[q]), signs[q])
```

Each direction prints one passage minimum and two grant minima.
`left_only` names the account that **keeps** the sign. An empty family
means that direction never occurs, while `(((), ()),)` records a difference
at baseline. Each subsequent withdrawal acts identically on both accounts.
Every `(document, locator)` at passage scale or `(document, signed claim)`
at grant scale and each listed rule label can be withdrawn independently.
Local premises and unlisted rules stay fixed.

Adding `Leo28` and including `("Leo28", "crucified(word,human)")` in
both omission lists reproduces these families. Keeping Leo’s grant in
both accounts makes the evidence-only grant minimum in each direction
grow to three losses, since Leo can still supply the premise of `cross`.
Withholding the rule blocks both suppliers at once. For this last trial
with Leo retained, `max_requirements=12` and `max_combinations=14`
suffice for either scale.

The report sorts and deduplicates each omission list. Each family orders
its pairs by total size, then lexicographically by sorted evidence and
sorted labels. The two limits above default to 4096 each and span both
accounts, signs and directions. Identical relevant omissions share one
requirement calculation. Cut products run left-only first, query before
opposite sign within each direction. As above, either cutoff suppresses
all families. Graph construction, minimization comparisons and tests for
surviving proofs fall outside the counters. Growth can be exponential.

### Skip an impossible direction

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
direct = ("Cyril12", q)
crucified = ("Cyril12", "crucified(word,human)")
for unit, budget in (("passage", 2), ("grant", 3)):
    report = compare_withdrawals(
        q, docs=["Cyril12"], rules=["cross"], unit=unit,
        left_omit=[crucified], right_omit=[direct],
        max_requirements=5, max_combinations=budget)
    assert not report["truncated"]
    assert report["requirement_checks"] == 5
    assert report["combination_checks"] == budget
    print(unit, report["families"])
```

At passage scale the two checks try losing the passage and withholding
`cross`. Only the latter leaves a left proof. Inclusion settles the reverse
direction before any cut products are formed. At grant scale the third
check finds the right-only withdrawal of `direct`. A budget of two there
suppresses **all** families, including the two left-only minima.

The inclusion test uses completed requirements for each sign. With
*m* and *n* minimal requirements it can take up to *m* × *n* subset
comparisons per direction, each examining up to the size of the smaller
set. Neither budget charges for these comparisons or for building the
sets. A saving in cut products therefore need not shorten the run.

### Keep a signed denial in both accounts

`preserve` accepts a collection of typed signed claims. An empty collection
leaves the comparison unchanged. The report records nonempty requirements
as a sorted tuple without duplicates. Their proof routes share the query’s
requirement budget and common premises. With `preserve` alone, only the
two query signs generate cuts. If either account lacks a required proof at baseline,
a completed search returns empty families in both directions. Either
budget cutoff still gives `truncated=True` and `families=None`.

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
denial = "!suffered(word,divine)"
for unit in ("passage", "grant"):
    for keep in ((), (denial,)):
        report = compare_withdrawals(
            q, docs=["431", "Cyril12", "Leo28"], right_omit=[("Cyril12", q)],
            rules=["cross", "passion"], unit=unit, preserve=keep,
            max_requirements=23, max_combinations=25)
        assert not report["truncated"]
        print(unit, keep, len(report["families"]["left_only"][q]))

p = "priorabsence(word)"
report = compare_withdrawals(
    p, docs=["325", "Arius"], right_omit=[("Arius", p)], preserve=["!" + p])
assert not report["truncated"]
assert report["families"]["left_only"][p] == (((), ()),)
```

The counts are 3 and 2 for passages, then 6 and 6 for grants. The last
example shows why protecting a denial leaves the full verdict free to
vary. Both accounts retain Nicaea’s denial, while only the left keeps
the affirmation from Arius. Even before a withdrawal the answer to
`priorabsence(word)` is `BOTH` on the left and `OPPOSED` on the right.
The signed denial supplies evidence in its own right. It cannot establish
that a proof of the affirmation is impossible.

### Require a sign to be absent from both accounts

```python
from casaubon.supports import compare_withdrawals

p = "priorabsence(word)"
report = compare_withdrawals(
    p, docs=["Arius", "325"], right_omit=[("Arius", p)], absent=["!" + p],
    max_requirements=3, max_combinations=3)
assert not report["truncated"]
loss = ("325", "Closing anathemas §2")
assert report["families"]["left_only"][p] == (((loss,), ()),)
```

The keyword `absent` accepts an iterable of typed signed claims. A bare
string or an ill-typed claim raises `ValueError`. The report lists distinct
signs in sorted order under `absent` only when the collection is nonempty.
Each constraint concerns just the sign named. A fixed local proof of a
forbidden sign or a request to preserve that same sign leaves no solution.
An empty family then means no distinction meets all the constraints.

Both limits default to 4096 and span both accounts and directions.
The extra roots share the requirement budget. Each cut calculation
counts identical routes only once across the losing and forbidden proofs.
The combination limit covers cut products, excluding survivor tests.
Either cutoff returns `truncated=True` and `families=None`. The number
of minimal cuts can grow exponentially.

### Keep the identity and the denial together

```python
from casaubon.supports import compare_withdrawals

q = "suffered(word,human)"
options = dict(right_omit=[("Cyril12", q)], rules=["cross"], unit="passage",
               preserve=["sameperson(child,word)", "!suffered(word,divine)"])
docs = ["431", "Cyril12"]
report = compare_withdrawals(q, docs=docs, max_requirements=19,
                             max_combinations=0, **options)
empty = {q: (), "!" + q: ()}
assert not report["truncated"] and report["combination_checks"] == 0
assert report["families"] == {"left_only": empty, "right_only": empty}

reply = compare_withdrawals(q, docs=docs + ["Nestorius"], **options)
loss = (("431", "Cyril II, suffering"),)
assert reply["families"]["left_only"][q] == ((loss, ("cross",)),)
```

The [mandatory labels](#when-does-keeping-two-claims-settle-the-comparison)
are computed only after both accounts’ requirements are complete.
Their intersections and subset tests cost no cut combinations. With
18 requirement checks the first comparison still truncates. With
Nestorius the denial has two suppliers, so zero combinations no longer
suffice. Even without the reply, changing `unit` to `"grant"` lets the
reader withdraw the child’s suffering separately from the denial.
Making `passion` withdrawable instead lets both passages stand while
the reader withholds both inferences.

### Combine passage requirements across all 22 documents

```python
from casaubon.corpus import DOCS
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=DOCS, survive_passage_loss=True, survive_rules=["cross", "passion"],
            passage_requirements=True, max_checks=6, max_requirements=20, max_unions=442)
assert not r["truncated"] and r["full_status"] == "supported"
assert (r["checked"], r["requirement_checks"], r["union_checks"]) == (6, 20, 442)
assert not r["supports"]["!" + q]
assert [s["documents"] for s in r["supports"][q]] == [
    ["Cyril12", "Gregory101"],
    ["431", "553", "Cyril12"], ["431", "553", "Gregory101"],
    ["431", "Cyril12", "Leo28"], ["431", "Gregory101", "Leo28"],
]
```

The Python switch `passage_requirements` defaults to `False` and takes
effect only with `survive_passage_loss=True`. Three limits cover both
signs together.

* `max_checks` pays for the full searched pool first, then one graph per
  distinct minimum in size and key order. A minimum equal to the pool
  reuses its graph, as do minima shared by the signs. The graphs retain
  all baseline proofs, even those redundant for survival.
* `max_requirements` pays for one seed per step and one union per pair
  in each premise product of [`minimal_requirements`](../../casaubon/provenance.py)
  on the graph below the two signs. Here seven positive alternatives
  involve eight passages. Losing any other passage leaves them intact.
* `max_unions` pays for every pair of sets combined across trials,
  starting with the empty set. Here each of three rule settings has
  nine passage settings including no loss. The 442 unions count
  candidates before duplicates and supersets are removed.

The last two bounds each default to 4096 and accept nonnegative integers.
Neither counts the comparisons needed to minimize a family, which can
grow exponentially. If a seed or a whole product exceeds the remaining
budget, the search stops before charging it and returns no rows. If the
graph limit interrupts the final listing, earlier rows remain available.
Either cutoff gives `truncated=True` and `full_status=None`. For example,
441 unions leave the answer unsettled, while five graph builds with
both other limits as shown return the first four minima.

### Bound the search across all 22 documents

```python
from casaubon.corpus import DOCS
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=DOCS, max_checks=26, survive_rules=["cross", "passion"],
            trial_inclusion=True)
assert r["certified"] and not r["truncated"] and r["checked"] == 26
assert r["full_status"] == "supported" and not r["supports"]["!" + q]
assert [s["documents"] for s in r["supports"][q]] == [
    ["Cyril12"], ["Gregory101"], ["431", "553"], ["431", "Leo28"]
]
```

The Python switch `trial_inclusion` defaults to `False` and applies only
to rule withdrawals alone. With it enabled, each singleton graph supplies
all the trial indexes. For each claim the graph proves, the document
enters a trial’s index unless every proof requires the omitted rule. Each audit
checks [supplier inclusion](#when-do-the-individual-witnesses-settle-the-pool)
using its own index and only the rules still available. If any audit
fails, ordinary enumeration resumes at pairs under the same budget.
For instance, splitting the identity and the child’s suffering between
two documents can make `passion` work only when they are pooled.

When all audits pass, a sign missing suppliers in any trial needs no
further search. For each other sign the search keeps documents supplying
some but not all trials. With *k* searched documents, *t* distinct trials
and *m* such remaining suppliers for a sign, the empty set and singletons
cost *k* + 1 builds in total. Each sign adds at most the sum of the
binomial coefficients C(*m*, *i*) for sizes 2 through min(*m*, *t*).
Candidates shared by the signs cost one build. This can still grow
exponentially as the number of trials grows, and fallback can require
all 2^k builds. The indexes can store each singleton consequence up to
*t* times.

Only completion under the audit sets `certified` true. At 24 checks
the first pair has appeared but the search is truncated and
`full_status` remains null. At 26 the last candidate has been checked,
so the verdict covers the whole pool.

### Follow direct grants to excerpts

From the repository root, the two phrase searches compare the direct
grants linked to each excerpt with the conclusions of its document.

```sh
python3.12 -B -m casaubon catalog --phrase 'παθόντα σαρκὶ' --question 'suffered(word,human)'
python3.12 -B -m casaubon catalog --phrase 'crucifixus dicitur' --question 'suffered(word,human)'
```

For Cyril both answers are `SUPPORTED`. For Leo the change from `OPEN`
to `SUPPORTED` marks precisely the work of `cross`. The broader search
below finds the Latin word, while the identifiers retrieve the full
records, including transcription, local gloss and editorial reading.

```sh
python3.12 -B -m casaubon catalog 'crucifixus'
python3.12 -B -m casaubon catalog leo-cross
python3.12 -B -m casaubon catalog cyril-cross
```

The support search retains every proof within each minimal set.
Adding `--excerpts` shows catalog identifiers and languages on the
document steps.

```sh
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 8
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 8 --excerpts
```

The Greek record (`grc`) appears twice, once for each grant. The Latin
record (`la`) appears only at the premise of `cross`. Neither inference
carries an excerpt of its own. Both premises of `passion` display
`no linked excerpt` because [catalog coverage](../coverage/README.md)
measures explicit links. The grants still suffice for the inference.

The same links are available with `--excerpts --json` or in Python.

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=["431", "Cyril12", "Leo28"], max_checks=8, excerpts=True)
leo = r["supports"][q][2]["graph"]
assert leo["crucified(word,human)"][0]["excerpts"][0]["id"] == "leo-cross"
assert "excerpts" not in leo[q][0]
```

Each document step gains an `excerpts` list in catalog order, matched by
document key and exact signed grant. Each reference gives `id`, `language`,
`work` and the catalog `locator`. The step keeps its own document locator and
URL. An empty list means no link. Rule steps omit the field. The option
validates the full local catalog once and leaves the subset budget unchanged.
Without it the original report requires no catalog lookup.

### Check the reading in a dialogue

Each transcript begins in a fresh `python3.12 -B dialogue.py` session
with no documents, local grants or readings.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

Until A specifies the flesh, “God suffered” is `AMBIGUOUS`. The
interpreter keeps one proof per sign, so the `SUPPORTED` answer shows
only the direct grant from `Cyril12`. The reduced transcript isolates
Leo’s proof.

```text
use Leo28
A read suffering flesh
A ? God suffered
```

The answer stays `SUPPORTED` through `cross`. Removing the document leaves
the resolved question `OPEN` within this fragment. The support search
pools all direct grants of each selected subset before inference. A
[comparison](../dialogues/README.md#choosing-the-documents) intersects
the consequences derived separately.

### Opposing evidence and JSON

What would the report look like if one witness supplied the very sign
another denied? At Nicaea the closing anathemas deny what the mapping
of Arius’s letter affirms about the Son’s prior absence.

```sh
python3.12 -B -m casaubon.supports '!priorabsence(word)' \
  --doc Arius --doc 325 --max-checks 4 --json
```

The full pool yields BOTH. [325](https://www.papalencyclicals.net/councils/ecum01.htm),
Closing anathemas §2, suffices for the denial.
[Arius](https://www.newadvent.org/fathers/27021.htm), Church History I.4,
close of letter, suffices for the affirmation. The [Nicene mapping](../../sources/01-nicaea/case.json)
keeps existence before the ages separate from prior absence. Hypothetically
inferring a denial from the former would make Arius alone yield BOTH.
A signed denial differs from a constructive proof ruling out derivations.
Forward closure and backward certificate search share grants and rules.
[Agda](../../agda/README.md#what-the-check-establishes) checks emitted
contexts. These searches emit no certificates.

The Python API returns the same report as JSON.

```python
from casaubon.supports import analyze

q = "!priorabsence(word)"
r = analyze(q, docs=["Arius", "325"], max_checks=4)
assert r["full_status"] == "both"
assert [s["documents"] for s in r["supports"][q]] == [["325"]]
assert r["supports"][q][0]["graph"][q][0]["locator"] == "Closing anathemas §2"
```

Each key under `supports` is a signed formula, query first. Each row gives
one minimal document set and its [provenance graph](../provenance/README.md).
The steps listed under a sign are alternatives. A document step ends
at its locator and URL in the mapping, whereas a [rule](../../casaubon/corpus.py)
requires a proof of every premise in order. When two proofs depend on
the same premise, its key stores the alternatives once. This lets the
graph retain every route without expanding their combinations into
trees. The text report prints premises first.

### Bounds and completeness

The command takes a typed formula, one or more `--doc` options and a
positive integer `--max-checks`. Each case-sensitive key selects one
whole document. The search sorts the distinct keys and accepts no
aliases, local grants or implicit readings. Invalid command-line input
exits with code 2. The Python API also accepts `docs=[]` for the empty
baseline alone.

In Python, `relevant_only`, `excerpts`, `supplier_inclusion` and `trial_inclusion` default
to `False` and accept only booleans. A string such as `"false"` or an integer
such as `0` raises `ValueError` before the search or catalog lookup begins.
The API validates the switches in the order listed.
On the command line, omitting a switch leaves that option off.

In ordinary enumeration each subset costs one check, including the empty set. The search visits
subsets by size, then lexicographically, keeping a separate list for each
sign. A successful set is discarded if it contains an earlier result
for that sign. Since every successful proper subset contains a minimum
that the search visits earlier, the reported sets remain minimal
even at cutoff. In general, minimal sets can have different sizes.

By default, completion takes 2^n checks for n distinct keys. Time and output
can grow exponentially. With limit 2 in the Nicene example, the search
reaches only the empty set and `325`. The report has `truncated` true
and `full_status` null. The empty list for the affirmation tells us
nothing yet about Arius. In default mode only after all four checks
would an empty list establish that a sign has no support in this pool.

### Which documents can a proof use?

Leo’s case shows why searching only for direct answers would lose
evidence. His grant of crucifixion matters because it supplies a premise
of `cross`. Conversely, a shared numeral can conceal a change of subject.
In the [Florence mapping](../../sources/09-florence/case.json), `1439`
(*Laetentur caeli*, procession) counts one principle of the Spirit’s
procession. The [Cairo mapping](../../sources/07-wills/case.json) of
`2014` (§8) counts one personal will. Only a different exact count
**of personal wills** could yield a denial by the count rules.
Neither of Florence’s grants bears on either sign of this question.

With two checks the default search visits the empty set and Florence
alone, leaving the full verdict unknown. The optional search spends
the second check on Cairo instead and finishes.

```sh
python3.12 -B -m casaubon.supports 'count(personalwills,one)' \
  --doc 1439 --doc 2014 --max-checks 2 --relevant-only
python3.12 -B -m casaubon.supports 'count(personalwills,one)' \
  --doc 1439 --doc 2014 --max-checks 2 --relevant-only --json
```

The text shows the requested `Pool`, the keys `Searched` and those
`Excluded`. JSON and Python retain the requested keys in `documents`
and add the two lists below only when the option is on.

```python
from casaubon.supports import analyze

q = "count(personalwills,one)"
r = analyze(q, docs=["1439", "2014"], max_checks=2, relevant_only=True)
assert r["documents"] == ["1439", "2014"]
assert r["searched_documents"] == ["2014"]
assert r["excluded_documents"] == ["1439"]
assert r["checked"] == 2 and not r["truncated"]
assert r["full_status"] == "supported"
assert [row["documents"] for row in r["supports"][q]] == [["2014"]]
```

Starting from both signs, the search follows every rule backwards
through all its premises, recursively. It keeps a document if any
direct grant occurs among the signs reached, even if a companion
premise is missing. Every document leaf of every proof must occur
along such a path. Removing excluded documents from any subset therefore
preserves every proof of either sign, so no minimal support can contain
an excluded key. This argument also covers proofs whose premises come
from different documents, independently of the pooling theorem above.

The full verdict still concerns the requested pool. With *k* retained
keys the filter alone takes 2^k checks to finish, including one if
all keys drop out. Both Nicene witnesses survive the filter, as do
Cyril and Leo for suffering. When every key survives, the exponential
bound and the cutoff are unchanged.

### When do the individual witnesses settle the pool?

Cyril and Nestorius both supply a premise of the argument for Mary’s
title, the divinity of the Word. Does their combination add anything?
In the [Ephesus mapping](../../sources/04-ephesus/case.json), Cyril’s
“union and birth” also supplies the identity of Mary’s child with the
Word and the child’s human birth. Through `birth` and `title`, Cyril
alone therefore establishes `theotokos(mary)`. The reply’s preference
for *Christotokos* supplies no denial of the other title. Reading that
preference as an explicit denial would change the pooled verdict from
`SUPPORTED` to `BOTH`. The search keeps the mapping fixed.

```sh
python3.12 -B -m casaubon.supports 'theotokos(mary)' \
  --doc 431 --doc Nestorius --max-checks 3 --relevant-only --supplier-inclusion
```

Both letters survive the relevance filter. Without the last switch the
three checks leave the pair unexamined and the verdict unknown. With it,
the same three graphs establish completeness. The reason extends beyond
this question to every signed claim in the searched pool.

Under the [all-selections theorem](../research/theory.md#one-theorem-about-all-selections),
documents contribute fixed grants and the same positive Horn rules
act on signed atoms throughout. The search checks that the empty set
derives nothing, then records for each sign every document that proves
it alone, including by inference. Each rule must have at least one
premise whose suppliers all prove its conclusion. A premise with no
suppliers qualifies. If a rule fires in the union of any selection’s
individual closures, a supplier of its qualifying premise already
provides the conclusion there. The union is thus closed, and monotonicity
puts every individual consequence in the pooled closure. The two sets
coincide. Consequently each supported sign has a singleton witness,
even when the pool offers additional proofs.

With `supplier_inclusion=True` in Python or `--supplier-inclusion --json`,
`certified` is true when this argument saves checking pairs and larger
sets. The text then says “Completeness certified by supplier inclusion.”
For *k* searched documents this takes *k* + 1 checks. Here `checked` is
3, `truncated` is false and `full_status` is `"supported"`. Only graphs
actually built count toward the limit. With zero or one document the
search already exhausts the subsets, so `certified` stays false. Omitting
the option leaves the field out.

The subset limit counts graph builds. The supplier audit also takes
time and space. It stores one entry per document and signed consequence
in the singleton graphs, then tests at most one set inclusion per
premise occurrence. Each comparison can inspect up to *k* suppliers.
For the two letters that means 18 entries and at most 68 comparisons
across 61 rules, with no additional graphs. The search skips the index
when there are no pairs to save or the budget cannot reach every
singleton. It releases the index if the audit fails.

How much work does the audit save for the whole collection? Of the
22 documents, these nine survive the filter for Mary’s title.

```sh
python3.12 -B -m casaubon.supports 'theotokos(mary)' \
  --doc 1994 --doc 325 --doc 381 --doc 431 --doc 451 --doc 553 \
  --doc 681 --doc Gregory101 --doc Nestorius \
  --relevant-only --supplier-inclusion --max-checks 10 --json
```

With 107 supplier entries, ten checks settle what exhaustive search
settles in 512. Each of `1994`, `431`, `451`, `553`, `681` and `Gregory101`
establishes the title alone and no selection establishes its denial.
The six supports differ in their grounds. Where `431` depends on
`title`, `1994` and `553` each supply the title directly as well.
The graphs retain both routes within each of those two documents.

At nine checks the same six supports have already appeared, but the
search has yet to visit Nestorius. Until it does, the list could grow
on either side, so `truncated` is true and `full_status` is null.

Even a complete list of individual verdicts can leave a pooled
question unsettled. If the audit fails, enumeration continues with pairs under
the original limit, reusing all earlier work. For example, suppose
one hypothetical document supplies only the child’s birth and another
supplies identity and divinity. Neither alone proves the Word’s birth,
so neither premise of `birth` passes the inclusion test. Three checks
leave the verdict unknown. The fourth finds the pair as a minimal
support for the title. In general the fallback can still take 2^k checks.

The tests in `python3.12 -B -m unittest tests.test_supports` compare
the results with independent forward closure. They include a hypothetical
split of the two premises of `passion` across documents.
