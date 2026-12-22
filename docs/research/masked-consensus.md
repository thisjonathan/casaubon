# Can every source of agreement change?

[Investigations](README.md) · [Executable comparison](../../tests/test_inquiry_masked_consensus.py)

In [Leo’s letter to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
*Filius Dei crucifixus dicitur* leaves a reader to decide what force to
give *dicitur*. Does Leo authorize the attribution to the Son or merely
report it? The [local reading](../../sources/04-ephesus/README.md#god-suffered)
takes the contrast with divinity to locate the crucifixion in the Son’s
humanity. With the Son identified as the Word, this gives `Leo28` one
premise. That the Word suffered in his humanity follows by the rule
[`cross`](../../casaubon/corpus.py#L72-L73).

In [Cyril’s Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
*παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* qualify both events. Taking
the required confession as given and flesh in the same human respect,
`Cyril12` grants both claims directly. The [study of supports](../supports/README.md)
shows how these routes converge. Suppose we knew everything two readers
could affirm or deny, separately and together. Would that record preserve
even one source for any part of their agreement?

**Every source can change.** Across the 22 fragments, precisely three
nonempty agreements admit complete replacement while preserving the
pooled answers. They concern the Passion, procession, or both. Each can
survive even if we keep every answer attached to its speaker.
All three require the readers to share a document at least once.
If they always read different documents, the answers to the seven
[dialogue phrases](#what-do-the-phrase-answers-conceal) can still hide
a complete change of sources. A question about worship in the creed
of 381 belongs on every fixed list that guarantees a visible change.
Whether it needs a [second question](#when-does-the-second-question-matter)
depends on how we read Leo and Gregory of Nazianzus.

## What counts as replacement?

Each speaker selects any subset of the documents, with no further grants
or readings. Its closure contains every signed claim that follows.
Comparison retains the intersection of the two closures, while pooling
closes the combined premises. We preserve both sets across two records,
counting affirmation and denial separately. OPEN means neither sign
follows in the relevant context. A denial is itself a claim, distinct
from a proof that an affirmation cannot be derived.

For each common sign we collect **all** inclusion-minimal document sets
that prove it in the pool. Complete replacement requires that no key in
any such support recur in any support for that sign in the second record.
Swapping speakers therefore achieves nothing. This asks more than
[identifying a speaker](attribution.md) and differs from
[intersecting direct grants](common-ground.md), which can lose conclusions
even with the documents fixed.

| Record | A selects | B selects |
| --- | --- | --- |
| First | `Augustine5 Cyril12 787` | `Augustine5 Cyril12 Tert25` |
| Second | `1439 Leo28 787` | `1439 Leo28 Tert25` |

The readers deliberately consult the same two sources within each row.
Their private interests distinguish them. A retains the [icon clauses](../../sources/08-images/case.json)
and B the [reading of Tertullian, 25.1](../../sources/02-hypostasis/case.json).
These contribute five and three private signs respectively. A keeps the
same 14 signs, B the same 12 and the pool the same 17. Of the nine they
share, the two about the Passion change their warrant from Cyril to Leo.

The other seven depend on how much we admit with Augustine’s
[*unum principium*, V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm).
The [catalog](../../sources/catalog.json#L238-L268) takes the preceding
argument to identify Father and Son together. That supplies joint origin
in addition to one principle, matching the reading of *ex utroque* and
*ab uno principio* in [Florence, §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm).
The count excludes two and three principles. Joint origin yields procession
from each person and denies that the Father alone is the source. Each
of these seven signs rests on `Augustine5` alone in the first pool and
`1439` alone in the second. Removing either subject’s pair of witnesses
from the comparison realizes the other agreement by itself.

## Why can no tenth sign survive?

The [union theorem](theory.md#one-theorem-about-all-selections) makes
every minimal document support a singleton here. It does not tell us
which suppliers can be replaced together. The following bound works
for any finite collection satisfying that theorem.

If a document is the only supplier of some sign in the collection, its
presence is visible in the pool. It must occur in both records or
neither, so it cannot supply **any** common sign under complete
replacement. Among the remaining keys each common sign needs at least
two suppliers, one per record. Each record in which the speakers’
selections are disjoint raises that minimum by one.

There is a further constraint. If both speakers establish *p* but
*q* is outside their agreement, one speaker lacks *q*. That speaker
must have a supplier of *p* that does not supply *q*. The second record
needs another such key, even if the speaker lacking *q* changes.
Thus whenever fewer than two eligible suppliers of *p* avoid *q*,
agreement on *p* forces agreement on *q* under replacement.

For example, among eligible suppliers of procession from the Father,
only `John1526` lacks procession from the Son. Of those supplying the
latter, only `Quicumque` lacks joint origin. So even agreement on the
Father forces the entire seven-sign group here. This constraint on two
records adds no inference to [John 15:26](../../sources/13-procession/README.md).
Likewise, every eligible supplier of human suffering supplies crucifixion.
The apparent exceptions, [`431`](../../sources/04-ephesus/case.json) and
[`Gregory101`](../../sources/12-gregory/case.json), give themselves away
through the child’s suffering and the requirement of intellect respectively.

Starting with every reachable sign, the first reduction applies the
supplier minimum. Each subsequent round removes signs forcing an
already excluded sign, stopping at equality. Testing every subset of
the remainder against the same implications gives the following sizes.
This gives only an upper bound in general, since choices of suppliers
for different signs might conflict. Here the two records above and
their reductions realize every surviving possibility.

| Reading and selection | Signs remaining by round | Possible nonempty sizes |
| --- | --- | --- |
| Registered | 65 → 25 → 14 → 9 | 2, 7, 9 |
| Augustine count alone | 65 → 19 → 7 → 2 | 2 |
| Leo report alone | 65 → 25 → 12 → 7 | 7 |
| Both restrictions | 65 → 19 → 5 → 0 | none |
| Registered, exclusive | 65 → 1 → 0 | none |

With just the count in Augustine, Florence becomes uniquely visible
through joint origin. Even the numerical agreement then loses its
second eligible source. Treating Leo’s words as report removes his
only grant. Although [553, anathema 10](../../sources/06-one-nature/case.json)
still supplies crucifixion, sharing that document would also share
its count of two natures, for which no second eligible key remains.

The last two rows reach zero for different reasons. Exclusive selection
keeps both readings intact but leaves only procession from the Father
with four eligible suppliers, and it forces the Son’s participation.
The pool matters here. Comparing `431` with `Cyril12`, then `Gregory101`
with `Leo28`, preserves just human suffering with four different keys.
There are 15 signs in the first pool and 6 in the second.

## Must the readers share a source in both records?

The exclusive case rules out keeping the readers’ selections disjoint
in **both** records. For the Passion, however, they can begin with
different grounds and end by reading Leo together.

| Record | A selects | B selects |
| --- | --- | --- |
| First | `362 451 553` | `Cyril12` |
| Second | `362 451 Leo28` | `Leo28` |

In the first record A infers suffering from the crucifixion attributed
to the Word in [Constantinople II, anathema 10](../../sources/06-one-nature/case.json).
B finds both claims explicit in Cyril. A can relinquish `553` without
losing the council’s count of two natures because Chalcedon already
supplies it. Indeed, the readings of [Alexandria, *Tomus* §§5–6](../../sources/02-hypostasis/case.json)
and the [Chalcedonian Definition](../../sources/05-chalcedon/case.json)
yield 27 signs between them. All that `553` adds for A is crucifixion
and suffering in the human respect.

On the reading of *dicitur* adopted above, Leo supplies exactly those
two signs. A therefore keeps the same 29 signs and B the same two.
By the union theorem, the pool keeps A’s 29 because A already
establishes everything B does.
For each Passion sign the first pool has two minimal supports, `553`
alone and `Cyril12` alone. In the second, both readers depend on
`Leo28` alone. Even a complete record of their answers would conceal
the loss of a second witness.

Crucifixion has just the three suppliers in the table. Once the
readers use two different witnesses in the first record, complete
replacement leaves only one for them to share in the second. Keeping
their selections disjoint throughout would require a fourth.

**Joint origin requires sharing in both records.** Only `Augustine5`
and `1439` supply it. If the readers divided those witnesses between
them in either record, neither could recur in the other. So both
readers must rely on Augustine in one record and Florence in the other.

## What do the phrase answers conceal?

In [Cyril’s second letter, §2](../../sources/04-ephesus/README.md),
the identity of Mary’s child matters to the attribution of suffering.
Yet both readings of “God suffered” already name the Word. Changing
the respect from human to divine never asks whether the argument began
with the child. How much of the evidence for agreement would we recover
if we had only the answers to such phrases?

Suppose again that A and B select disjoint sets of whole documents in
each record. We still require the **entire nonempty intersection** of
their signed conclusions to stay the same and every minimal supplier
of each common sign to change. What varies is the disclosure. For each
question we see the verdicts of A, B and the pool, in that order.
Asking about one unsigned claim costs one question and reveals both
signs in all three contexts.
The seven [dialogue phrases](../../casaubon/dialogue.py#L34-L73) admit
16 readings, yielding 13 distinct questions because the two formulations
of “one nature” repeat the same three. The other conclusions can now
change unseen outside the intersection.

| A selects | B selects | Signs for A, B, pool | Did the child suffer in his humanity? |
| --- | --- | --- | --- |
| `431` | `Cyril12` | 14, 2, 15 | SUPPORTED, OPEN, SUPPORTED |
| `Gregory101` | `Leo28` | 5, 2, 6 | OPEN, OPEN, OPEN |

Despite the difference in size, both rows give SUPPORTED three times
for the Word’s human suffering, their sole common sign. For divine
suffering both give OPPOSED, OPEN, OPPOSED. All eleven other questions
remain OPEN throughout. Each of the four keys suffices alone for the
human attribution. Where `431` reaches it through the identity of the
child, [Gregory’s Letter 101](../../sources/12-gregory/case.json)
grants it directly. The rule `passion` runs only from child to Word.
Even A’s answer alone to `suffered(child,human)` reveals the difference.

### Which questions have to be on a fixed list?

Of the 436 well-typed unsigned questions, 13 distinguish these two
records. All 13 lie outside the phrase list. Adding witnesses to both
sides of the comparison narrows the choice.
In each pair below, the repeated keys contribute background evidence
without supplying the common sign. Each of the two keys in the last
column constitutes a separate minimal support.

| Record | A selects | B selects | Sole common sign | Suppliers |
| --- | --- | --- | --- | --- |
| Passion I | `431 451 Nestorius` | `Cyril12` | `suffered(word,human)` | `431`, `Cyril12` |
| Passion II | `451 Gregory101 Nestorius` | `Leo28` | `suffered(word,human)` | `Gregory101`, `Leo28` |
| Procession I | `1439` | `325 381 Arius` | `proceeds(spirit,father)` | `1439`, `381` |
| Procession II | `Augustine5` | `325 Arius John1526` | `proceeds(spirit,father)` | `Augustine5`, `John1526` |

[Chalcedon](../../sources/05-chalcedon/case.json) already gives A the
child’s identity and human birth in both Passion records. Nestorius
denies the Word’s divine birth in both. Just three verdict triples
now differ. Alongside
the child’s suffering, the first record preserves Cyril’s denial
`!originates(mary,divine)`. In the [closing explanation of the
title](../../sources/catalog.json#L96-L108), he denies that divinity
took its beginning from Mary.
The second alone supplies `requires(intellect)`, the [reading of
Gregory’s maxim](../../sources/12-gregory/README.md) that healing of the
intellect presupposes its assumption. Merely asking whether the Word
took a human mind would miss the distinction, since Chalcedon supplies
that too.

In the procession pair, B can exchange the creed for [John 15:26](../../sources/13-procession/README.md)
without losing the Father as source. We deliberately retain both
[Nicaea’s anathemas and the close of Arius’s letter](../../sources/01-nicaea/case.json),
giving B and the pool BOTH on `priorabsence(word)` in each record.
Together the fragments also cover the creed’s claims about the Son.
Only `coworship(spirit)` distinguishes the records, giving OPEN,
SUPPORTED, SUPPORTED in the first and three OPEN answers in the second.
The pooled affirmation in the first record thus comes from B alone.
The readers agree on procession from the Father, while only one of
them can establish shared worship.

Both pairs preserve every phrase answer. Of the 423 remaining questions,
only shared worship distinguishes the procession records, and it leaves
the Passion records tied. Any successful fixed list must therefore include
`coworship(spirit)` and at least one of `suffered(child,human)`,
`originates(mary,divine)` or `requires(intellect)`. Why should a clause
about worship be decisive when the agreement concerns procession?

### What if the editor omits shared worship?

In the [local Greek excerpt](../../sources/catalog.json#L79-L94) from
the [parallel creeds, 381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the Father is named as source in the first clause. The Son appears
alongside the Father in the next, where *συμπροσκυνούμενον* describes
the worship of the Spirit. The [mapping for the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
keeps the two attributions separate. It leaves the Son’s participation
in procession undecided. Since `381` alone among the 22 fragments
supplies shared worship, the second attribution identifies a witness
to the first.

Suppose an editor interested in procession records only the first
attribution from this passage. Withholding only `coworship(spirit)`
from `381` leaves the two procession records with the same 7 signs
for A, 8 for B and 14 for the pool. Each reader still establishes
procession from the Father independently, and the two minimal suppliers
in each record are unchanged. Even disclosure of **every** verdict
would now fail to reveal their complete replacement. The omission
changes the evidence available to B. Merely leaving worship off the
questionnaire would keep that evidence available to a later inquiry.

With both clauses restored, the two comparisons tell us what every
fixed list needs. To see whether those questions suffice, we must
also account for agreements beyond the Passion and procession.

### How far can an unseen agreement extend?

For each of the 61 rules, some premise has only suppliers that also
establish the conclusion. By the [union theorem](theory.md#one-theorem-about-all-selections),
we can therefore recover each pooled answer by taking the union of
the two readers’ signs on that question. To preserve the disclosed
answers it suffices to match each reader’s signs across records.
The difficulty is to do so without introducing a new common sign.

Suppose a set of signs still contains every possible
common sign. For any one of them, each speaker in each record needs a
supplier. These four keys must be distinct by exclusivity within records
and replacement across them. Anything the two chosen keys in either
record both prove must still be in the set.

Now consider a disclosed sign that A’s chosen key supplies in the first
record. A must match it in the second, possibly with another key.
Neither chosen key from the first record may recur there, since both
supply the common sign under test. Nor can A borrow B’s chosen key
in the second. Whatever the matching key and B’s key both prove must
again lie in the set. The same test applies to each speaker in both
directions, including disclosed denials.

Starting with all 65 reachable signs, each round drops every sign for
which no four keys meet these conditions. Genuine agreements survive
each round by the argument above. We stop when the set is unchanged.
Separate matches might be incompatible, so a survivor alone gives no
guarantee of a record.

| Questions added to the phrases | Signs remaining by round |
| --- | --- |
| None | 65 → 12 → 11 → 7 → 6 → 4 |
| Shared worship | 65 → 12 → 10 → 6 → 5 → 2 → 1 |
| Child’s suffering or origin of divinity | 65 → 7 → 3 |
| Requirement of intellect | 65 → 10 → 4 → 3 |
| Shared worship with either child’s suffering or origin of divinity | 65 → 7 → 2 → 0 |
| Shared worship with requirement of intellect | 65 → 10 → 2 → 0 |

The four initial survivors can each occur alone. Besides the two
agreements above, `god(word)` survives when A changes from
`1994 Cyril12 Nestorius` to `431` and B from `325` to `381`.
For `sameessence(word,father)`, A changes from `325` to `381`
and B from `362` to `382`. The final two rows exclude even a single
common sign under replacement. **Two extra questions are necessary and
sufficient in advance**, and the three pairs shown exhaust the minimum
lists.

One question suffices if we see the named phrase answers first.
If both affirm human suffering, the child’s suffering suffices because
that question eliminates the common affirmation from the bound. Either
of the other Passion questions works as well. If either speaker lacks
the affirmation, we ask about shared worship. Its sole survivor is
precisely the sign we already know to be absent from the intersection.
This choice uses the affirmative evidence
of each speaker, which a pooled SUPPORTED verdict alone cannot locate.
The bare Passion records show why zero extra questions cannot suffice.

### When does the second question matter?

To call someone capable of suffering in the flesh is to leave open
whether he suffered. In Gregory’s Letter 101 to Cledonius,
*παθητὸν σαρκί, ἀπαθῆ θεότητι* contrasts capacities. The catalog
flags the step from these adjectives to an event
([`gregory-passion`, Contrast of flesh and divinity](../../sources/catalog.json#L176-L190)).
The [reading of the letter](../../sources/12-gregory/case.json) takes
that step. A more cautious editor could withhold `suffered(word,human)`
from `Gregory101` while keeping the denial of divine suffering and
every other grant.

Leo presents a different difficulty. The event
figures in the report, but does *dicitur* commit Leo to endorsing
the attribution to the Son? If we take
[`leo-cross`, V, opening paragraph](../../sources/catalog.json#L142-L155)
as report alone, `Leo28` loses `crucified(word,human)` and with it the
inference by `cross`. The excerpts consulted here are local. The linked editions,
[Early Church Texts, extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Latin Wikisource, Letter 28](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
were unconsulted.

Each hypothetical reading applies to both records. Varying just these
two grants independently leaves all 22 keys available, even when Leo
has no premise left. In each trial all 61 rules still satisfy the
union criterion. With the same exclusive selections and the same
requirement to preserve the full nonempty intersection while replacing
all its suppliers, we add shared worship to the 13 named and pooled
phrase questions.

| Gregory grants the event | Leo endorses the attribution | Signs remaining by round | Final bound |
| --- | --- | --- | --- |
| Yes | Yes | 65 → 12 → 10 → 6 → 5 → 2 → 1 | `suffered(word,human)` |
| No | Yes | 65 → 12 → 9 → 5 → 4 → 1 → 0 | Empty |
| Yes | No | 65 → 12 → 10 → 6 → 4 → 1 → 0 | Empty |
| No | No | 65 → 11 → 9 → 5 → 4 → 1 → 0 | Empty |

Either single withdrawal leaves four suppliers of human suffering,
enough at first sight for two readers in each of two records. But
crucifixion has at most three suppliers, `553`, `Cyril12` and, on the
stronger reading, `Leo28`. It cannot belong to the preserved agreement.
So in **each** record at least one reader must establish suffering
without establishing crucifixion. Only `431` and `Gregory101` can do
that, and we need both.

Withholding Gregory’s event leaves only one
such witness. Withholding Leo’s grant leaves both, but now all four
remaining suppliers must be used. Whichever of `431` or `Gregory101`
faces `553` in its record, the two readers also agree on the Marian
title, `theotokos(mary)`. Even though the phrases never ask about
that title, the full intersection must preserve it. With neither
attribution, even the initial count falls short of four suppliers.

The empty bound in the third row rules out preserving that larger
agreement even with additional documents. Every genuine common sign
would have survived every round. Conversely, the survivor in the first
row needs an actual example. Passion I and II supply it, agreeing even on worship
while differing on the three Passion questions. Procession I and II
use neither letter, so in all four trials they still differ only on
worship. **The fixed minimum is two only when both attributions stand.**
Otherwise worship alone is necessary and sufficient, and choosing
after seeing the phrase answers saves no question.

### Can the answers tell us whether B kept Cyril?

The minimum questions guarantee a difference in verdicts if every
supplier changes. With both grants restored, the converse fails even
in the [first comparison
about Mary’s child](#what-do-the-phrase-answers-conceal). Starting from
`431` and `Cyril12`, suppose A turns to `Gregory101`. A’s answer about
the child passes from SUPPORTED to OPEN whether B turns to `Leo28` or
keeps `Cyril12`. In either case the Word’s human suffering remains
their sole common conclusion. Only in the first case do both original
suppliers disappear.

What conceals B’s choice is the force we gave Leo’s *dicitur*.
Crucifixion in the flesh suffices by `cross` for the suffering that
Cyril also confesses explicitly. The two passages thus yield exactly
the same two signed conclusions for B. Since A reads Gregory in both
versions, the [union theorem](theory.md#one-theorem-about-all-selections)
gives the same pooled conclusions as well. Even all 436 verdicts for
each reader and the pool cannot tell us whether B kept `Cyril12`.
The proof Casaubon records for B would settle the question here.
It retains Cyril’s direct grant where Leo requires the inference.

The calculation uses the local [Greek and Latin excerpts](../../sources/catalog.json)
and case mappings. Linked editions were unconsulted. Distinct keys
establish no historical independence. [Agda](../../agda/Closure.agda)
proves the general closure criterion. The [dialogue certificates](../../agda/README.md#what-the-check-establishes)
check both signs in the contexts emitted for them. Forward inference
and certificate generation share the same corpus inputs. Neither the
editorial choices nor the finite supplier calculation and questionnaire
minimum are certified by those proofs.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_masked_consensus
```
