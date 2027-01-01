# Can every source of agreement change?

[Investigations](README.md) · [Executable comparison](../../tests/test_inquiry_masked_consensus.py)

In [Leo’s letter to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
*Filius Dei crucifixus dicitur* tells us that the Son of God **is said**
to have been crucified. Does *dicitur* commit Leo to that attribution
or merely report it? The [local reading](../../sources/04-ephesus/README.md#god-suffered)
takes Leo to endorse it and reads his contrast with divinity as
locating the crucifixion in the Son’s humanity. Identifying the Son
with the Word gives `Leo28` one premise, that the Word was crucified
in the flesh. That he suffered in the flesh follows by the rule
[`cross`](../../casaubon/corpus.py#L72-L73).

In [Cyril’s Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
*παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* put suffering and crucifixion
side by side. Taking the required confession as given and reading
flesh in the same human sense, we get both claims directly from
`Cyril12`. As the [study of supports](../supports/README.md) shows,
a reader could put down Cyril and pick up Leo without changing a
single answer.

Now imagine two readers. We know everything each can affirm or deny
and everything they can establish by pooling their evidence. Could
**every source of their agreement change** without our noticing?

Among Casaubon’s 22 fragments, exactly three nonempty agreements
survive complete replacement with the pooled answers fixed. They
concern Christ’s suffering and crucifixion (the Passion), the origin
of the Holy Spirit (procession), or both. Each can survive even with
every answer attached to its reader. All three require the readers
to share a document at least once.

If the readers always consult separate documents, some pooled answer
must change. Yet the seven [dialogue phrases](#what-do-the-phrase-answers-conceal)
can miss the change entirely. In one case the readers agree
on procession, yet only a question about worship reveals the exchange. Whether we need a [second question](#when-does-the-second-question-matter)
to cover the other cases depends on how we read Leo and Gregory of
Nazianzus.

## What counts as replacement?

Each row below records the documents chosen by two readers, A and B.
Each may choose any subset, with no extra premises or readings.
A reader’s **closure** contains the claims the editor takes directly
from those passages (the **grants**) and everything that follows
under the rules. Affirmation and denial count as separate **signs**.
A denial needs evidence of its own, even if we can prove that no
affirmation follows. OPEN means neither sign follows from the
selected evidence under these rules.

**Comparison** keeps the signs both readers can establish independently,
the intersection of their closures. **Pooling** combines their grants
and draws all the consequences. For now we keep both the intersection
and the pooled conclusions fixed across rows.

Why let each reader draw conclusions before comparing? For Cyril’s
anathema and Leo, [intersecting direct grants](common-ground.md)
preserves crucifixion, so we can still infer suffering by `cross`.
In his Second Letter (`431`), Cyril reaches the same conclusion
by identifying Mary’s suffering child with the Word. The letter
and Leo agree on suffering yet share no premise from which to prove it.

To trace a change of witnesses, [identifying a speaker](attribution.md)
is only a start. A **minimal support** for a sign is a set of documents
that proves it and loses that power if any member is removed. For
each common sign we list **all** its minimal supports in each pool.
Complete replacement means no document appears on both lists for
that sign. Merely passing a witness from A to B leaves it on the list.

| Record | A selects | B selects |
| --- | --- | --- |
| First | `Augustine5 Cyril12 787` | `Augustine5 Cyril12 Tert25` |
| Second | `1439 Leo28 787` | `1439 Leo28 Tert25` |

A and B deliberately read the same two texts together, exchanging
Cyril’s anathema for Leo and Augustine for Florence. Each also
keeps a text the other never consults. The
[icon clauses](../../sources/08-images/case.json) (`787`) give A five
private signs and the [reading of Tertullian, 25.1](../../sources/02-hypostasis/case.json)
(`Tert25`) gives B three.

Cyril and Leo account for two of the nine shared signs. The other
seven depend on how far back we read in Augustine. His
[*unum principium*, V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
counts one principle of the Spirit, excluding two and three. The
[catalog](../../sources/catalog.json#L238-L268) takes the preceding
argument to identify Father and Son together as that one source.
This joint origin yields procession from each and excludes the Father
alone. In [Florence, §1300, concluding clause](https://www.clerus.org/bibliaclerusonline/en/dvr.htm),
*ex utroque* gives the joint origin and *ab uno principio* the count.

Each of the seven signs thus rests on `Augustine5` alone in the first
pool and `1439` alone in the second. A keeps the same 14 signs, B the
same 12 and the pool the same 17. Omit Augustine and Florence from
their respective rows and only the Passion remains in common. Omit
Cyril and Leo instead and only procession remains.

## Why can no tenth sign survive?

The [union theorem](theory.md#one-theorem-about-all-selections)
explains why we can count documents one at a time. In this collection
every pooled sign follows from some single document in the pool.
Each minimal support therefore consists of one document, a **supplier**.
Two further constraints limit which suppliers can change together
in any finite collection with this property.

First, if only one document supplies a sign, that sign reveals
whether the pool contains the document. With pooled answers fixed,
the document must occur in both records or neither. It therefore
cannot supply *any* common sign under complete replacement.
For instance, [`431`](../../sources/04-ephesus/case.json) gives itself
away through the child’s suffering and [`Gregory101`](../../sources/12-gregory/case.json)
through the claim that to heal the human mind Christ had to take
one himself. Every remaining supplier of human suffering also supplies
crucifixion.

Second, suppose the readers agree on *p* but do not both establish
*q*. The reader lacking *q* must have a supplier of *p* that leaves
out *q*. We need a different such document in the second record,
even if the reader lacking *q* changes. With fewer than two eligible
exceptions, agreement on *p* therefore forces agreement on *q*.

Among eligible suppliers of procession from the Father, only
`John1526` lacks procession from the Son. Among those eligible for
the latter, only `Quicumque` lacks joint origin. Both suppliers of
joint origin also give the count of one principle. So agreement on
the Father brings all seven signs with it. This constraint on
replacing witnesses across two records adds no inference to
[John 15:26](../../sources/13-procession/README.md).

Each common sign needs at least two eligible suppliers, one per record.
Each record in which A and B read disjoint selections adds one to that
minimum. Starting with all 65 reachable signs, we discard those with
too few suppliers, then repeatedly discard any sign that forces one
already excluded. When the list stops changing, we check each subset
against the same implications. This gives an upper bound because
choices for different signs could conflict. Here the first example
and its two reductions realize every surviving possibility.

| Reading and selection | Signs remaining by round | Possible nonempty sizes |
| --- | --- | --- |
| Registered | 65 → 25 → 14 → 9 | 2, 7, 9 |
| Augustine count alone | 65 → 19 → 7 → 2 | 2 |
| Leo report alone | 65 → 25 → 12 → 7 | 7 |
| Both restrictions | 65 → 19 → 5 → 0 | none |
| Registered, exclusive | 65 → 1 → 0 | none |

If Augustine supplies only the count, joint origin identifies Florence.
That makes Florence ineligible even for the count, leaving Augustine
without a replacement. If Leo merely reports the attribution, only
Cyril’s anathema and [553, anathema 10](../../sources/06-one-nature/case.json)
still supply crucifixion. To replace one with the other, both readers
would have to use `553` in the same record. They would then share its
count of two natures, for which no second eligible document remains.

Together the restrictions rule out all three agreements. The last row
reaches zero even with both passages restored. Under **exclusive**
selection A and B share no document in either record, so we need
four suppliers. Only procession from the Father has four eligible
suppliers, and it forces procession from the Son, which falls short.

Allow the pooled answers to change and four different documents
can preserve an agreement on human suffering alone. Pair `431` with
`Cyril12`, then `Gregory101` with `Leo28`. There are
15 signs in the first pool and 6 in the second.

## Must the readers share a source in both records?

Keep the pooled answers fixed, but let A and B start with different
witnesses and end by reading Leo together. How can A exchange a
council as wide-ranging as `553` for a passage with one premise?

| Record | A selects | B selects |
| --- | --- | --- |
| First | `362 451 553` | `Cyril12` |
| Second | `362 451 Leo28` | `Leo28` |

A keeps [Alexandria, *Tomus* §§5–6](../../sources/02-hypostasis/case.json)
and the [Chalcedonian Definition](../../sources/05-chalcedon/case.json).
Their 27 signs include Chalcedon’s count of two natures. The only
additions from `553` come through [Constantinople II, anathema 10](../../sources/06-one-nature/case.json).
A finds the Word’s human crucifixion there and infers his suffering.
B finds both explicit in Cyril’s anathema.

Leo can therefore replace **both** witnesses. A keeps the same 29 signs
and B the same two. Since A already establishes everything B does, the
union theorem gives the pool A’s 29 in both records. Yet for each
Passion sign the first pool offers two minimal supports, `553` alone
and `Cyril12` alone, where the second offers only `Leo28`.

These three documents exhaust the suppliers of crucifixion. Using
two in the first record leaves just one to share in the second.
**Joint origin requires sharing in both records.** Its only suppliers
are `Augustine5` and `1439`. If the readers divided those between them
in either record, neither would be available for the other.

## What do the phrase answers conceal?

Return to the four documents that took the pool from 15 signs to 6.
In [Cyril’s second letter, §2](../../sources/04-ephesus/README.md)
(`431`), the argument starts with Mary’s child. Both readings of
“God suffered” already name the Word. Asking whether he suffered in
his humanity or in his divinity could miss the very step that
identifies him with the child.

A and B now read disjoint selections in each record. We keep their
**entire nonempty intersection** fixed and replace every supplier of
each common sign. Outside that agreement, answers can change unseen.
One question about a claim reveals both signs for A, B and the pool,
in that order. The seven [dialogue phrases](../../casaubon/dialogue.py#L34-L73)
give 16 readings but only 13 distinct questions, since the two
formulations of “one nature” repeat the same three. The last column
asks a question outside that list.

| A selects | B selects | Signs for A, B, pool | Did the child suffer in his humanity? |
| --- | --- | --- | --- |
| `431` | `Cyril12` | 14, 2, 15 | SUPPORTED, OPEN, SUPPORTED |
| `Gregory101` | `Leo28` | 5, 2, 6 | OPEN, OPEN, OPEN |

Each of the four documents suffices for the Word’s human suffering,
the readers’ sole agreement. In both rows that question gives
SUPPORTED three times. Divine suffering gives OPPOSED, OPEN, OPPOSED,
since A alone contributes the denial. All eleven other phrase
questions remain OPEN throughout.

The last column singles out A’s change of argument. In `431` the rule
`passion` carries the child’s suffering over to the Word because they
are the same person. [Gregory’s Letter 101](../../sources/12-gregory/case.json)
supplies the Word’s suffering directly on the reading adopted here.
The rule runs only from child to Word, so A can no longer answer
`suffered(child,human)` affirmatively.

### Which questions have to be on a fixed list?

Of the 436 questions the vocabulary allows, 13 distinguish those
rows, all outside the phrase list. Giving A the same background texts
in both rows narrows the choice to three. In the procession pair,
B’s background texts leave just one. Compare I with II within
each pair. Each supplier in the last column suffices alone.

| Record | A selects | B selects | Sole common sign | Suppliers |
| --- | --- | --- | --- | --- |
| Passion I | `431 451 Nestorius` | `Cyril12` | `suffered(word,human)` | `431`, `Cyril12` |
| Passion II | `451 Gregory101 Nestorius` | `Leo28` | `suffered(word,human)` | `Gregory101`, `Leo28` |
| Procession I | `1439` | `325 381 Arius` | `proceeds(spirit,father)` | `1439`, `381` |
| Procession II | `Augustine5` | `325 Arius John1526` | `proceeds(spirit,father)` | `Augustine5`, `John1526` |

Start with **Procession I and II**. A exchanges Florence for Augustine
without disturbing any of the seven signs. B gives up the creed
of 381 for [John 15:26](../../sources/13-procession/README.md).
John preserves the one point B shares with A, procession from the
Father. But what becomes of the creed’s claims about the Son?

B keeps [the Nicene profession, its anathemas and the close of Arius’s letter](../../sources/01-nicaea/case.json).
Nicaea calls the Son divine, begotten, uncreated and of the same
essence as the Father. Arius places him before the ages. Between
them they cover all five claims about the Son recorded for `381`.

Keeping both texts also preserves a disagreement. Arius says the
Word did not exist before he was begotten, a proposition Nicaea
condemns. Whether “before” implies elapsed time or marks an order
of origin remains open to dispute. On either reading B and the pool
retain BOTH on `priorabsence(word)`, with evidence for affirmation
and denial. Only `coworship(spirit)` changes, from OPEN, SUPPORTED,
SUPPORTED to three OPEN answers. The first pool owes its affirmation
to B alone.

Agreement on the Father can now stand alone because the phrase
questions miss the loss of worship. Fixing every pooled answer
would have ruled out this exchange.

Asking about worship leaves **Passion I and II** tied. Here
[Chalcedon](../../sources/05-chalcedon/case.json) preserves the child’s
identity and human birth for A, while Nestorius preserves the denial
of the Word’s divine birth. Three questions still distinguish the
records. Only Passion I supplies the child’s suffering and Cyril’s
denial `!originates(mary,divine)`. In the [closing explanation of the
title](../../sources/catalog.json#L96-L108), Cyril denies that divinity
took its beginning from Mary. Only Passion II supplies
`requires(intellect)`, the [reading of Gregory’s maxim](../../sources/12-gregory/README.md)
that healing the intellect requires assuming it. Asking
whether the Word took a human mind would miss the difference because
Chalcedon already says he did.

Both pairs preserve all the phrase answers. Among the 423 remaining
questions, any fixed list guaranteed to expose a change must include
`coworship(spirit)` and at least one of `suffered(child,human)`,
`originates(mary,divine)` or `requires(intellect)`. Why should the
evidence that identifies a witness to procession lie in a clause
about worship?

### What if the editor omits shared worship?

In the [local Greek excerpt](../../sources/catalog.json#L79-L94) from
the [parallel creeds, 381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the first clause names the Father as source. The Son appears alongside
the Father in the next, where *συμπροσκυνούμενον* describes the Spirit
as worshipped together with them. The [mapping for the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
leaves the Son’s participation in procession undecided. Yet the second
clause identifies a witness to the first because `381` alone among the
22 fragments supplies shared worship.

If we skip the worship question today, we can still ask B tomorrow.
Suppose instead that an editor interested in procession records only
the first attribution from the Spirit clause. Withholding only `coworship(spirit)` from `381`
leaves Procession I and II with the same 7 signs for A, 8 for B and 14 for the pool.
The two suppliers in each row still establish procession from the
Father independently. Even if we saw **every verdict** for A, B and
the pool, we could no longer detect the exchange.

With both clauses restored, could the questions these pairs require
still miss an exchange elsewhere in the collection?

### How far can an unseen agreement extend?

For each of the 61 rules, some premise has only suppliers that also
establish the conclusion. By the [union theorem](theory.md#one-theorem-about-all-selections),
a sign appears in the pool exactly when at least one reader has it.
Matching A’s answers across records and B’s across records therefore
takes care of every question we ask the pool.

Start with all 65 reachable signs as candidates for agreement. For
each candidate try to pick four suppliers, one for each reader in
each record. All four must be distinct, since readers cannot share
a document within a record and suppliers of the candidate cannot
recur across records. Any sign the two suppliers in a row share must
also be on the candidate list.

Consider B’s choice of `381` in Procession I. If we ask about worship,
B needs a supplier of worship in Procession II. John cannot help,
and no other document can replace the creed on this point. In general,
if B’s second supplier lacks a sign the first supplies on a question
we ask, B may add a document to match it. Neither supplier chosen for the
first record can return, and A’s chosen document in the second belongs
to A alone. Anything B’s addition and A’s document both prove must
still be on the list. We check every disclosed sign this way for
both readers in both directions, including denials.

Each round removes signs for which no four suppliers pass these
checks. A genuine agreement provides all the required matches, so
none of its signs can disappear. We stop when the list stays fixed.
Separate matches may be incompatible, so a surviving sign still
needs an example.

| Questions added to the phrases | Signs remaining by round |
| --- | --- |
| None | 65 → 12 → 11 → 7 → 6 → 4 |
| Shared worship | 65 → 12 → 10 → 6 → 5 → 2 → 1 |
| Child’s suffering or origin of divinity | 65 → 7 → 3 |
| Requirement of intellect | 65 → 10 → 4 → 3 |
| Shared worship with either child’s suffering or origin of divinity | 65 → 7 → 2 → 0 |
| Shared worship with requirement of intellect | 65 → 10 → 2 → 0 |

With the phrases alone, each of the four survivors can occur as the
sole agreement. Besides suffering and procession from the Father,
the readers can agree that the Word is God, `god(word)`, when A
changes from `1994 Cyril12 Nestorius` to `431` and B from `325` to
`381`. For agreement that the Word shares the Father’s essence,
`sameessence(word,father)`, A changes from `325` to `381` and B
from `362` to `382`.

The two pairs of records showed why a single question chosen in
advance must fail. Only shared worship distinguishes Procession I
from II, and it leaves Passion I and II indistinguishable. The
second row now tells us how much that question accomplishes across
the whole collection. If the answers to the phrases and to worship
stay the same, the only agreement whose witnesses could all have
changed unseen is that the Word suffered in his humanity.

Each of the three Passion questions on its own rules out that
agreement and leaves the other three signs in the bound. In the
last two rows we ask about worship as well, and no sign remains.
**Two extra questions are necessary and sufficient in advance**, and
these three pairs exhaust the minimum lists.

If we see the readers’ phrase answers first, we need only one more
question. If both affirm human suffering, the child’s suffering suffices
because it rules out an unseen exchange on the very point we know
they share. Either of the other Passion questions works too. If one
reader lacks the affirmation, we ask about worship. Its only survivor
is already absent from their agreement. A pooled SUPPORTED answer
alone cannot tell us whether both readers affirm suffering, and the
first comparison about Mary’s child shows why we cannot stop at
the phrases.

### When does the second question matter?

The case for including a Passion question in advance depends on
two readings. In Passion I, A infers the Word’s suffering from
Cyril’s Second Letter and B finds it explicit in his Twelfth
Anathema. In Passion II, A turns to Gregory and B to Leo. What
licenses us to cite each of these passages for the same event?

To call someone capable of suffering in the flesh is to leave open
whether he suffered. In Gregory’s Letter 101 to Cledonius,
*παθητὸν σαρκί, ἀπαθῆ θεότητι* contrasts capacities. The catalog
flags the step from these adjectives to an event
([`gregory-passion`, Contrast of flesh and divinity](../../sources/catalog.json#L176-L190)).
The [reading of the letter](../../sources/12-gregory/case.json) takes
that step. A more cautious editor could withhold `suffered(word,human)`
from `Gregory101` while keeping the denial of divine suffering and
every other grant.

Leo’s *dicitur* reports an event but leaves his endorsement in doubt.
If we take [`leo-cross`, V, opening paragraph](../../sources/catalog.json#L142-L155)
as report alone, `Leo28` loses `crucified(word,human)` and with it the
inference by `cross`. The linked editions,
[Early Church Texts, extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Latin Wikisource, Letter 28](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
were unconsulted.

If we withhold either grant, Passion II loses one of its two
witnesses to suffering. Could another document take its place?
We still require A and B to read separate documents in each record
and to replace every supplier of every point on which they agree.
Their **whole agreement** must stay the same, including points we
never ask them about.

Suppose we take Leo’s words as a report alone and still credit
Gregory with the event. In Passion II, B could turn from Leo to
anathema 10 of Constantinople II (`553`) and still infer suffering
from crucifixion. But B takes the whole fragment. Anathema 6 also
allows B to call Mary Mother of God, as A can already do on Gregory’s
authority. In Passion I, B’s only text, `Cyril12`, supplies no such
title. The readers still agree on suffering, but their agreement
now extends to Mary’s title.

Could we give B grounds for the title in Passion I as well? A keeps
Chalcedon (`451`) in both records. On our reading, Chalcedon affirms
the human birth of Mary’s child and identifies him with the Word.
We can therefore attribute that human birth to the Word.
Since Chalcedon also calls the Word God, we can infer that Mary is
Mother of God. Once the title belongs to the agreement, **Chalcedon
itself is a witness we have to replace**, even if A cites Gregory
for the title in Passion II.

Could we change the background texts too? We repeat the calculation
with all 22 documents available, even when `Leo28` has no premise
left. We vary the two grants independently, applying each reading
to both records. All 61 rules still meet the union criterion. The
last column shows which signs remain candidates for agreement if
every supplier of the agreement changes while A, B, and the pool
each keep their answers to the 13 phrase questions and the question
about worship.

| Gregory grants the event | Leo endorses the attribution | Signs remaining by round | Final bound |
| --- | --- | --- | --- |
| Yes | Yes | 65 → 12 → 10 → 6 → 5 → 2 → 1 | `suffered(word,human)` |
| No | Yes | 65 → 12 → 9 → 5 → 4 → 1 → 0 | Empty |
| Yes | No | 65 → 12 → 10 → 6 → 4 → 1 → 0 | Empty |
| No | No | 65 → 11 → 9 → 5 → 4 → 1 → 0 | Empty |

With both grants in place, Passion I and II realize the first row.
They give identical answers about worship while differing on the
three Passion questions. With either grant withdrawn, exactly four
documents still supply suffering. We need all four, one for each
reader in each record. Could we pair them differently?

If both readers could establish crucifixion in either record,
we would have to preserve that agreement in the other. That would
take four suppliers of crucifixion. Only `553`, `Cyril12`, and, on
the stronger reading, `Leo28` supply it. So in **each** record at
least one reader must establish suffering without establishing
crucifixion. If we withhold the event from Gregory, only Cyril’s
Second Letter (`431`) can do that, and we cannot use it twice.

If we withhold Leo’s grant instead, `553` must face either `Gregory101`
or `431`, since pairing it with `Cyril12` would give both readers
crucifixion. Gregory supplies Mary’s title directly. Cyril’s letter
supports it by the same argument from birth and divinity we used
for Chalcedon. Either way the readers agree on `theotokos(mary)`.
The pairing argument alone leaves open whether we could preserve
that larger agreement by adding other documents. The third row
rules this out. No sign survives the requirement that the readers
also keep their answers to the phrases and the worship question.
With both grants withdrawn we lack even four suppliers of suffering.

Procession I and II use neither letter, so worship remains the only
question that distinguishes them in all four trials. **The fixed
minimum is two only when both attributions stand.** In each of the
other three trials the empty bound tells us that adding worship to
the phrases suffices to detect every complete replacement under
these conditions. Waiting for the phrase answers then saves no
question.

### Can the answers tell us whether B kept Cyril?

The minimum questions guarantee a difference in verdicts if every
supplier changes. Can we work backwards from a changed answer?

Restore both grants and return to the [first comparison
about Mary’s child](#what-do-the-phrase-answers-conceal). A starts
with `431` and B with `Cyril12`. When A turns to `Gregory101`, the
child’s suffering passes from SUPPORTED to OPEN for A. The Word’s
human suffering remains their sole agreement whether B turns to
`Leo28` or keeps `Cyril12`. Only the move to Leo replaces both
original witnesses.

Here the force of *dicitur* decides what we can recover. If Leo
endorses the attribution, `cross` gives B the suffering that Cyril
confesses explicitly. B keeps exactly the same two signs, and since
A reads Gregory either way, the [union theorem](theory.md#one-theorem-about-all-selections)
gives the same pooled answers. Even all 436 verdicts for each reader
and the pool cannot tell us whether B kept `Cyril12`. The proof
Casaubon records for B would settle it here. It cites Cyril directly
or infers suffering from Leo’s crucifixion claim.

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
