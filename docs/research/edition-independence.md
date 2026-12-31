# Does the Latin Nicaea give us a second witness?

At Nicaea the bishops professed that the Son was begotten, “not made”.
The [Greek clause on the Son](https://www.fourthcentury.com/urkunde-24/)
has οὐ ποιηθέντα, the
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
non factum. Suppose we look up the council’s denial that the Son was
*created*. If the index loses the Greek entry, the Latin still takes
us to the denial. What if we doubt that *making* here means creation?

Both routes depend on that judgment. The [catalog](../../sources/catalog.json#L33-L78)
files `nicaea-son` and `nicaea-latin` under one document key,
[`325`, Profession §1](../../sources/01-nicaea/case.json). Each passage
links to two *grants*, claims the editor takes directly from the text.
Reading *made* as *created* gives `!created(word)`, the denial that
the Son, here called the Word, was created. Withdraw that reading and
both entries lose the denial. Each still carries `sameessence(word,father)`,
the claim that the Son shares the Father’s essence, drawn from the
following words about substance.

[Collation](../collation/README.md) identifies the shared clause, and the
[coverage audit](../coverage/README.md) counts each grant once per document.
The Latin gives us a second citation for a single editorial judgment.
I use the local transcriptions and mappings throughout and have not
consulted the linked external editions.

## What can a damaged index tell us?

Imagine a card for each grant, with a mark beside every passage cited
for it. To **find a grant**, we need just one mark left on its card.
To **tell two grants apart** by their citations, we need a mark on one
card where the other is blank. The two claims in the profession show
the difference. Adding the Latin gives each a second citation, yet even
with the index intact their cards look identical.

A denial has a card of its own. A blank position means only that the
editor made no link there. We compare the [editor’s assignments](theory.md)
without pooling grants or adding conclusions drawn under the rules.
Of 24 passages, 19 have explicit links to grants. Their 34 links cover
32 distinct combinations of document and grant across 15 keys.

Each column counts successes among 23 grants or 253 unordered pairs
under **every** loss of up to the stated size. We know which positions
went missing. The first two rows lose whole documents. The first marks
a document if any passage qualifies, while the second retains passage
locations. The last two rows lose individual passages. Only the third
omits `nicaea-latin` before losses begin.

| Index and unit of loss | Grants after one | Pairs after one | Grants after two | Pairs after two |
| --- | ---: | ---: | ---: | ---: |
| Document totals | 8 | 233 | 1 | 131 |
| Passages lost by document | 8 | 235 | 1 | 131 |
| Passages without nicaea-latin | 8 | 238 | 1 | 133 |
| All passages | 10 | 238 | 1 | 159 |

Why do the last two rows agree at 238 pairs after one loss but differ
after two? Compare the denial of creation with `!priorabsence(word)`.
In the [closing anathemas §2](../../sources/01-nicaea/README.md) the
bishops quote the claim that the Son did not exist before he was
begotten. The excerpt omits the words of condemnation on which
the catalog bases the denial. Mistaking the quotation for the bishops’
own profession would reverse the sign.

The Greek profession marks only the first card and the Greek condemnation
(`nicaea-before`) only the second. Either mark alone tells the cards
apart, so the pair already survives any one passage loss. Lose both
Greek entries and the Latin mark on the first card becomes decisive.
Yet a reader who looks up only the document sees just `325` on both
cards, and losing `325` erases all three marks at once.

## Why the unit of loss matters

Why keep passage locations if we risk losing whole documents?
The two extra pairs after one loss (235 against 233) come from
[Gregory’s Letter 101](../../sources/catalog.json#L176-L205).
The editor applies the maxim about healing to the human mind.
For the mind to be healed, Christ must have taken it as his own
(`requires(intellect)`). In a separate passage Gregory contrasts flesh
and divinity. The catalog takes him to affirm suffering in the flesh
and deny it in divinity, although the adjective for the flesh speaks
only of capacity to suffer.

Each claim about suffering has one other citation,
[Cyril for the affirmation or Nestorius for the denial](../../sources/catalog.json#L111-L140).
Lose Cyril and only `Gregory101` remains on the card for suffering in
the flesh, just as on the card for the mind. The passages still tell
them apart. Losing Nestorius gives the second such pair.

For any two cards, count the units containing at least one difference.
Call this distance *d*. A blank card lets us use the same test for
finding a grant. The distinction survives any loss of up to *k* units
exactly when *d > k*. If more than *k* units differ, at least one
difference must remain. Otherwise we can erase them all. For one loss
this is the two-witness criterion (`Deletion.classification` in
[Separation.agda](../../agda/Separation.agda#L103-L113)), taking all
the marks in a unit together as its answer. The general bound is the
erasure case of the [distance argument](README.md#how-many-differences-must-survive).

Whenever a document marks only one card, some passage must distinguish
the two. Gregory shows why the converse fails. Keeping passage locations
can therefore only increase the distance or leave it unchanged. The same
holds when we count differing passages separately instead of losing
them together.

Duplicating a passage under the same key leaves both document distances
unchanged. When passages can disappear separately, the copy adds one
to the distance if it marks exactly one card, zero otherwise. So only
pairs starting at distance *k* can gain protection against *k* losses.

Against a blank, each Nicene profession card starts at distance one.
The Latin brings both to two, raising the count of grants a reader can
find after one loss from eight to ten. Neither card has a rival at
distance one that the Latin separates, but each has thirteen at distance
two. Those 26 pairs explain the rise from 133 to 159.

Counting passages separately can overstate what survives even without
a translation. In [Arius’s letter, §§3–4](https://www.fourthcentury.com/urkunde-1/),
`arius-ages` and `arius-before` distinguish existence before the ages
from absence before generation in two places. Both vanish with the
one key `Arius`. Nor do separate keys establish independent transmission.

At Nicaea, *non factum* can lead us back to the denial if we lose
the Greek entry. For the Latin to count as independent evidence we
would need a reason of its own to read *made* as *created*. The index
records no such argument.

## Reproduction

The [offline test](../../tests/test_inquiry_edition_independence.py)
compares distances with explicit deletion of zero, one or two units in
each index, stopping after all subsets through size two.

```sh
python3.12 -B -m unittest tests.test_inquiry_edition_independence
```
