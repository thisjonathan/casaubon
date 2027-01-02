# Does the Latin Nicaea give us a second witness?

At Nicaea the bishops professed that the Son was begotten, “not made”.
The [Greek clause on the Son](https://www.fourthcentury.com/urkunde-24/)
has οὐ ποιηθέντα, the
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
non factum. Both English glosses in the [catalog](../../sources/catalog.json#L33-L78)
say “not made”. How much evidence do we have, then, that the bishops
denied that the Son was *created*?

The editor takes *made* to mean *created* in both passages. On that
reading, even if the Greek entry goes missing from the index, the
Latin still leads us to the denial. But suppose we doubt that *making*
here means creation. The Latin gives us a second citation for the
very judgment we are questioning. If we withhold that judgment,
neither entry gives us the denial. We can still read the words about
substance that follow in each language as saying that the Son shares
the Father’s essence.

The catalog files `nicaea-son` and `nicaea-latin` under one document key,
[`325`, Profession §1](../../sources/01-nicaea/case.json).
[Collation](../collation/README.md) shows that the editor links both
passages to the same two *grants*, claims taken directly from the text.
They are `!created(word)`, the denial that the Son, here called the
Word, was created, and `sameessence(word,father)`, the claim about
shared essence. The [coverage audit](../coverage/README.md) counts
each grant once per document.

What do we gain by keeping track of both passages? We hold the
editor’s reading fixed and compare two kinds of loss. An individual
passage can go missing from the index while the other remains.
If the index loses the whole document, both citations go with it.

I use the local transcriptions and mappings throughout and have not
consulted the linked external editions.

## What can a damaged index tell us?

Could we tell from the citations alone which claim concerns creation
and which concerns shared essence? If we give each grant a card and
mark every passage cited for it, the two cards look identical.
The Latin adds a mark to both.

To **find a grant**, we need just one mark left on its card.
To **tell two grants apart** by their citations, we need a mark on one
card where the other is blank.

A denial has a card of its own. A blank beside a surviving passage
means only that the editor made no link there. Even if we lose every
citation on the card, the grant remains in the case mapping. We
compare the [editor’s assignments](theory.md) without pooling grants
or adding conclusions drawn under the rules.

Of 24 passages in the catalog, 19 have explicit links to grants.
Their 34 links cover 32 distinct combinations of document and grant
across 15 document keys. The table counts how many of the 23 grants
we can find and how many of the 253 unordered pairs we can tell
apart after **every** loss of up to the stated size. We know which
entries went missing.

In the first two rows we lose whole documents. In the first row
we mark a document on a card if the editor cites any of its passages
for that grant. In the second we keep the marks beside the individual
passages, even though all the passages in a document disappear
together. In the last two rows we can lose passages separately.
Only the third row omits `nicaea-latin` before losses begin.

| Index and unit of loss | Grants after one | Pairs after one | Grants after two | Pairs after two |
| --- | ---: | ---: | ---: | ---: |
| Document totals | 8 | 233 | 1 | 131 |
| Passages lost by document | 8 | 235 | 1 | 131 |
| Passages without nicaea-latin | 8 | 238 | 1 | 133 |
| All passages | 10 | 238 | 1 | 159 |

In the last two rows, adding the Latin raises the number of grants
we are sure to find after one passage loss from eight to ten. Yet
the number of pairs we can tell apart stays at 238. Why does the
Latin help us distinguish more pairs only when we allow two losses?

We can see why by comparing the denial of creation with another
Nicene denial. In the [closing anathemas §2](../../sources/01-nicaea/README.md)
the bishops quote the claim that the Son did not exist before he was
begotten. The excerpt (`nicaea-before`) omits the words of condemnation.
On the strength of that context the editor takes the bishops to deny
the quoted claim and records `!priorabsence(word)`. Mistaking the
quotation for the bishops’ own profession would reverse the sign.

Without the Latin, the card for the denial of creation cites only the
Greek profession. The card for the denial of prior absence cites only
the anathema. Suppose the entry for the anathema goes missing. We can
no longer find a citation for the second denial, but we can still tell
the cards apart because only the first cites the profession. The same
reasoning works in reverse if we lose the profession.

Losing both Greek entries leaves two blank cards. With the Latin
included, we have three places where the cards differ, two on the
first card and one on the second. Whichever two entries we lose, at
least one difference remains. If we keep only document keys, however,
both cards bear just the one mark, `325`, even before any loss.
Even if we keep the passage locations, losing `325` erases all three
marks at once.

## Why the unit of loss matters

If all the passages in a document disappear together, what do we
gain by keeping their locations? The first two rows show that we
can distinguish two more pairs after any one document disappears
(235 against 233). In both pairs the extra distinction comes from
two passages in [Gregory’s Letter 101](../../sources/catalog.json#L176-L205).

Gregory holds that what Christ has not taken as his own goes
unhealed. The editor applies this maxim to the human mind. For
the mind to be healed, Christ must have taken it as his own
(`requires(intellect)`). In a separate passage Gregory contrasts flesh
and divinity. The adjective for the flesh speaks only of the capacity
to suffer. On a reading of the wider letter, the editor takes Gregory
to affirm that Christ suffered in the flesh and to deny that he
suffered in his divinity.

The card for the mind cites only the maxim. Each claim about
suffering has one citation besides Gregory’s contrast,
[Cyril for the affirmation or Nestorius for the denial](../../sources/catalog.json#L111-L140).
If we lose Cyril, only `Gregory101` remains on the card for suffering
in the flesh, just as on the card for the mind. We can still tell
the cards apart because one cites the contrast and the other the
maxim. If we lose Gregory instead, Cyril alone distinguishes the
cards. The same reasoning applies to the denial of suffering in
divinity, with Nestorius in Cyril’s place.

In each pair, then, two documents can distinguish the cards if we
keep the passage locations. More generally, the *distance* between
two cards is the number of units in which their marks differ at
least once. We write this distance as *d*. Comparing a grant’s card
with a blank card tells us how many units cite the grant.

We can tell two cards apart after every loss of up to *k* units
exactly when *d > k*. If more than *k* units differ, at least one
difference must remain. Otherwise we can erase them all.

For one loss this is the two-witness criterion (`Deletion.classification`
at lines 148–151 of [Separation.agda](../../agda/Separation.agda#L103-L113)).
Each unit gives one answer, the pattern of marks on a card within
that unit. We can tell whether two units are distinct by comparing
their passage or document keys, as the theorem requires. The general
bound is the erasure case of the [distance argument](README.md#how-many-differences-must-survive).

A document cited on just one card must contain a passage cited on
that card alone. Gregory’s letter shows why the converse fails.
Both cards cite the letter, but each cites a different passage.
Keeping passage locations can therefore increase the distance
without ever reducing it. Counting passages separately can increase
it again, since a single document may contain several passages
that distinguish the cards.

The Latin profession duplicates the Greek entry’s links under the
same document key. Adding an entry like this leaves the distances
in the first two rows unchanged. It adds no document to either
card and introduces no new difference within the document.
When passages can disappear separately, the new entry adds one to
the distance if it marks exactly one card, zero otherwise.
Since the distance must exceed *k*, only pairs starting at distance
*k* can gain protection against *k* losses.

Without the Latin, each Nicene profession card differs from a blank
card only at the Greek profession. The Latin brings both distances
from one to two, so we can now find either grant after any one
passage disappears. The profession cards still match each other.
Every other grant’s card already differed from both in at least two places.
It lacked the Greek profession and had at least one citation elsewhere.
That explains why the number of pairs we can tell apart after one
loss stays at 238.

Thirteen of those other cards have just one citation each, like the
card for the denial of prior absence. Pairing each of the thirteen
with both profession cards gives us 26 pairs at distance two. The
Latin adds a third difference to each, explaining the rise from
133 to 159 after two losses.

Even two passages in the same language can give us a misleading
impression of how much would survive the loss of a document.
In [Arius’s letter, §§3–4](https://www.fourthcentury.com/urkunde-1/),
the editor cites `arius-ages` for the Son’s existence before the
ages and `arius-before` for his absence before generation. Either
passage would tell the cards apart if we lost the other. Both
vanish with the one key `Arius`.

When we model the loss of whole documents, the keys tell us which
entries to remove together. Even separate keys would not establish
that the texts were transmitted independently.

At Nicaea, *non factum* can lead us back to the denial of creation
if we lose the Greek entry. For the Latin to count as independent
evidence for the editor’s reading, it would have to give us a reason
of its own to read *made* as *created*. The index records no such
argument.

## Reproduction

The [offline test](../../tests/test_inquiry_edition_independence.py)
compares distances with explicit deletion of zero, one, or two units in
each index, stopping after all subsets through size two.

```sh
python3.12 -B -m unittest tests.test_inquiry_edition_independence
```
