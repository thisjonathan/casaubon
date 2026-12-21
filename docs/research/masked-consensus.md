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

The calculation uses the local [Greek and Latin excerpts](../../sources/catalog.json)
and case mappings. Linked editions were unconsulted. Distinct keys
establish no historical independence. [Agda](../../agda/Closure.agda)
proves the general closure criterion. The replacement argument and the
finite checks here lie outside those certificates.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_masked_consensus
```
