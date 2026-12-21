# Which witnesses distinguish the readings?

[Research questions](README.md) · [Vocabulary](../language.md) · [Source notes](../../sources/README.md)

A reader of the [anathemas of 553](../../sources/06-one-nature/README.md)
might reasonably wonder what difference it makes whether “one nature”
means a fusion of natures or a claim about their number. In the passages
selected here, the council opposes both readings. The difference becomes
apparent only when we turn to a witness that has grounds for rejecting
one of the claims while leaving the other undecided.

Two witnesses do this in complementary ways. The [Exposition of
680–681](../../sources/07-wills/README.md) counts two natures without
addressing fusion in the selected clauses, whereas the Cairo agreement
of 2014 excludes fusion without settling the numerical question in our
reading. The first row of the table shows why the distinction matters
for an interpretation of the formula itself. A witness can affirm union
while rejecting either of the other senses of “one”.

| Reading of “one nature” | `553` | `681` | `2014` |
| --- | --- | --- | --- |
| Union without fusion or division | SUPPORTED | OPEN | SUPPORTED |
| Fusion | OPPOSED | OPEN | OPPOSED |
| Exactly one nature | OPPOSED | OPPOSED | OPEN |

Either pairing of 553 with one of these later witnesses has a surprising
property. Between them, the two fragments distinguish every pair of
readings of the same phrase in the collection, even for phrases about
hypostasis, will and suffering. Yet a scholar who wanted to preserve
those distinctions after the loss of any one fragment would need at least
five. The reason lies in the uneven distribution of the evidence,
especially for the two readings of “one will”.

## What counts as a distinction?

The seven registered [English phrases](../language.md) give rise to
eleven comparisons between alternative meanings, counting the comparisons
that recur in both forms of “one nature”. For each comparison we ask which
of the 22 fragments gives different verdicts on the two readings. We
evaluate each fragment separately because pooling the premises would
obscure which witness supplies the distinction.

Whereas the [reading table](../readings/README.md) finds small selections
for a single phrase, our selection must work across the entire vocabulary.
To survive the loss of one fragment, each comparison needs at least two witnesses.
A distinction that rests on a single witness disappears with it, whereas
any two witnesses that establish the distinction cannot both be lost
in a single deletion.

## Why two become five

Three comparisons suffice to establish the lower bounds. The table lists
every witness that distinguishes the two readings in each comparison.

| Comparison | Documents with different verdicts |
| --- | --- |
| [One hypostasis](../studies/02-hypostasis.md) as essence or person | `362`, `Tert25`, `382`, `553` |
| [One will](../studies/07-wills.md) as natural or personal | `681`, `2014` |
| [God suffered](../studies/04-ephesus.md) in humanity or divinity | `431`, `Nestorius`, `Cyril12`, `Leo28`, `451`, `553`, `Gregory101` |

The two witnesses on wills occur nowhere else in the table, so a selection
of just two fragments must cover both hypostasis and suffering with its
remaining witness. Only `553` can do that. The opening example shows why
either choice of companion also resolves the apparent tie between fusion
and number. The same choices continue to work when the question changes
from one hypostasis to three or from one will to two, which leaves exactly
two successful pairs.

Once we require two witnesses for each comparison, the three rows demand
six places, of which only one can be shared. A selection of five must
therefore include `553` together with both witnesses on wills. These
three fragments already distinguish each pair of nature readings at
least twice. To complete the selection we may choose any of the three
remaining witnesses on hypostasis and any of the six on suffering.
The choices are independent, giving **18** minimum selections.

The row on wills also sets an absolute limit. Even the entire collection
would lose that distinction if both `681` and `2014` disappeared.

## What if only explicit disagreement counts?

The opening example relies on treating silence and denial as different
answers. If we require a witness to support one reading and oppose the
other, the distinction between fusion and an exact count of one nature
vanishes from both forms of the phrase. Neither reading receives support
in any fragment considered separately, so adding more of these witnesses
cannot recover the distinction under the stricter test.

The prominence of 553 thus depends both on which claims an editor
represents in each fragment and on what counts as a difference between
answers. The result describes the coverage of those selections
and offers no ranking of the councils’ historical authority.

## Reproduction

The [test](../../tests/test_research_witnesses.py) enumerates selections
in order of size through the first successful size for each requirement.
It also checks every single deletion from the five-member selections and
repeats the comparison under the stricter definition of disagreement.
Both commands run offline from the repository root.

```sh
python3 -m casaubon.readings 'one nature' 553 681 2014
python3 -m unittest tests.test_research_witnesses
```
