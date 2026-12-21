# Does the Latin Nicaea give us a second witness?

The Nicene profession distinguishes begetting from making. In the
[Greek clause on the Son](https://www.fourthcentury.com/urkunde-24/),
οὐ ποιηθέντα corresponds to non factum in the
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
If the Greek quotation disappears from an index, a reader can still find
the denial through the Latin. But suppose the editor withdraws the judgment
that *making* here means creation. Which quotation would then warrant
retaining that entry?

The [catalog](../../sources/catalog.json#L33-L78) gives both quotations
one answer. Under [`325`, Profession §1](../../sources/01-nicaea/case.json),
`nicaea-son` and `nicaea-latin` link to the signed denial `!created(word)`
and, for the following words about substance, to
`sameessence(word,father)`. Withholding the equation of making with
creation from both would leave the second link in each. Counting the
Latin as an independent vote for the first would assume a second editorial
decision where the record supplies only one. I use the local transcriptions
and mappings throughout. The external editions linked here were unconsulted.

[Collation](../collation/README.md) already identifies the shared clause,
and the [coverage audit](../coverage/README.md) counts each document and
grant together just once. What changes if an index promises that a reader
can still **find a grant** or **tell two grants apart** after a loss?
The translation changes the first guarantee after one loss. It takes two
losses for it to change the second.

## What can a damaged index tell us?

Imagine an index card whose heading is missing. Each marked position
indicates a citation for the signed formula once written at the top.
A single surviving mark suffices to distinguish the card from a blank.
To choose between two candidate headings, the reader needs a position
marked for exactly one of them. A shared citation cannot help, however
many times it is copied.

The positions come from the 19 of 24 catalog passages with explicit
links to direct grants. Their 34 links cover 32 distinct document–grant
combinations across 15 keys and 23 signed formulas. A grant here is a
premise the editor assigns directly to a document. An unmarked position
says only that the link is absent. A denial is itself a possible heading.
We neither pool premises nor ask what follows under the rules. This keeps
the [editorial assignment and the observation](theory.md) separate from
deductive closure.

A document index marks a key if **any** of its passages carries the link.
A finer index preserves the individual passage marks. Either index can
lose a whole document, taking all its positions with it. Alternatively,
a copyist might lose individual passage entries, with the missing positions
known. To isolate the translation's contribution I also use the passage
index with just `nicaea-latin` omitted before any losses.

| Index and unit of loss | Grants after one | Pairs after one | Grants after two | Pairs after two |
| --- | ---: | ---: | ---: | ---: |
| Document totals | 8 | 233 | 1 | 131 |
| Passages lost by document | 8 | 235 | 1 | 131 |
| Passages without nicaea-latin | 8 | 238 | 1 | 133 |
| All passages | 10 | 238 | 1 | 159 |

Each column counts successes under **every** loss of up to that size,
among 23 headings or 253 unordered pairs. The first two rows allow
exactly the same documents to disappear. The gain from 233 to 235 comes
from keeping locations within [Gregory's Letter 101](../../sources/catalog.json#L176-L205).
The maxim about healing carries `requires(intellect)`, while the contrast
of flesh and divinity carries two signs about suffering. Each sign has
one other witness, [Cyril or Nestorius](../../sources/catalog.json#L111-L140).
If that witness disappears, the marks for the sign and the maxim coincide
at `Gregory101` but still occupy different passages. This result assumes
the catalog's stronger reading of capacity as an event for human suffering.

The last two rows count losses by passage. Their agreement at 238
might suggest that the translation never helps distinguish headings.
It conceals a change in how many positions a reader can afford to lose.

Consider the denial of creation and `!priorabsence(word)`. The latter
belongs to the [closing anathemas §2](../../sources/01-nicaea/README.md),
where the council condemns the quoted claim of prior absence. Taking the
quotation alone as assent would reverse its sign. Both denials have the
same document index, just `325`. With passage locations, the Greek
profession and `nicaea-before` already separate them twice. The Latin
makes a third difference. Losing both Greek entries now leaves one mark
that identifies the denial of creation, whereas withdrawing `325` removes
all three. By contrast, even the intact passage index cannot distinguish
the denial of creation from the assertion of shared essence.

## Why the unit of loss matters

For any two headings, including a blank, count the loss units containing
at least one differing position. Call this number *d*. The distinction
survives up to *k* losses exactly when *d > k*. Each loss can remove at
most one such unit, and losing all of them makes the records identical.
For one loss this is the two-witness criterion of
[Separation.agda](../../agda/Separation.agda#L103-L113), with the vector
of marks in a unit as its answer. The general bound is the erasure case
of the [distance argument](README.md#how-many-differences-must-survive).
Neither proof selects the historical unit for us.

If a document carries only one heading of a pair, some passage must
distinguish them. The converse fails when each heading occurs in a
different passage. Thus collapsing each document to one mark can only
reduce the distance compared with retaining its passages under joint
loss. Counting each passage separately can only increase it again.
A duplicate under the same key adds one to this last distance if it carries just
one of the two headings, and zero otherwise. It leaves both document
distances fixed. Consequently only pairs **at the loss budget** before
duplication can cross the threshold.

This explains why 238 appears twice. Neither heading in the profession
has a rival at distance one that the Latin separates, but each has thirteen
at distance two. Those 26 gains account for the rise from 133 to 159.
Against a blank each starts at distance one, accounting for the rise
from eight to ten. Even without the Latin, counting passages separately
can exaggerate resilience. In [Arius's letter, §§3–4](https://www.fourthcentury.com/urkunde-1/),
`arius-ages` and `arius-before` distinguish existence before the ages
from absence before generation in two places. Both places vanish with
the one key `Arius`.

A translation can therefore protect access to a reading while leaving
its warrant as vulnerable as before. The counts measure this particular
index. They establish neither historical independence among different
keys nor the correctness of the shared reading of Nicene making.

## Reproduction

The [offline test](../../tests/test_inquiry_edition_independence.py)
compares distances with explicit deletion of zero, one or two units in
each index, stopping after all subsets through size two.

```sh
python3.12 -B -m unittest tests.test_inquiry_edition_independence
```
