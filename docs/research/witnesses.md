# Which witnesses distinguish the readings?

[Research questions](README.md) · [Vocabulary](../language.md) · [Source notes](../../sources/README.md)

In the [anathemas of 553](../../sources/06-one-nature/README.md), “one
nature” has two losing readings. The fragment opposes both fusion
and an exact count of one nature. A reader with this text alone
could infer that the two readings rise and fall together.

The [Exposition of 680–681](../../sources/07-wills/README.md) breaks
the tie. It counts two natures. In our selection the question of
fusion stays open. Cairo breaks the tie in the other direction.

| Reading of “one nature” | `553` | `681` | `2014` |
| --- | --- | --- | --- |
| Union without fusion or division | SUPPORTED | OPEN | SUPPORTED |
| Fusion | OPPOSED | OPEN | OPPOSED |
| Exactly one nature | OPPOSED | OPPOSED | OPEN |

This example suggests a question about the entire vocabulary. How few
document fragments could preserve every distinction between readings
of the same phrase? How much larger would the selection have to be to
survive the loss of **any one** of its members?

## What counts as a distinction?

The experiment takes the seven registered [English phrases](../language.md)
and the 22 document keys. For each phrase it compares every unordered
pair of meanings. There are eleven comparisons, including repetitions
across the two forms of “one nature.” A document distinguishes a pair
if its verdicts differ. Each document stands alone. Pooling grants
would change the question.

The [reading table](../readings/README.md) already finds small selections
for a single phrase. Here one selection must work for **all** phrases.
To survive one loss, each comparison needs at least two witnesses.
Otherwise removing the sole witness would erase that distinction.
Conversely, where two witnesses differ between the readings, one must
remain after any single deletion.

## Why two become five

Three lists give the lower bound. Each contains every document that
distinguishes the stated pair in this model.

| Comparison | Documents with different verdicts |
| --- | --- |
| [One hypostasis](../studies/02-hypostasis.md) as essence or person | `362`, `Tert25`, `382`, `553` |
| [One will](../studies/07-wills.md) as natural or personal | `681`, `2014` |
| [God suffered](../studies/04-ephesus.md) in humanity or divinity | `431`, `Nestorius`, `Cyril12`, `Leo28`, `451`, `553`, `Gregory101` |

Only `553` occurs twice. With one witness required per row, a pair
must therefore contain `553` and one of the two documents on wills.
Both choices work. The table above shows how either companion of
`553` separates fusion from a count. Changing “one” to “three” for
hypostasis or to “two” for wills preserves those distinctions.

With two witnesses required per row, six places have to be filled.
Only one place can be shared. Every solution of size five therefore
contains `553`, `681` and `2014`. It adds one of the three remaining
witnesses on hypostasis and one of the six remaining witnesses on
suffering. Every such selection works. The three fixed documents
already distinguish each pair of nature readings at least twice.
Hence there are exactly **18** smallest selections that survive one loss.
Even the full collection cannot survive two arbitrary losses, since
both documents on wills could disappear.

## What if only explicit disagreement counts?

Suppose a comparison requires one SUPPORTED and one OPPOSED verdict.
No document distinguishes fusion from a count of one nature on this
test. Neither claim receives support anywhere in these separate
fragments. The distinction depends on the difference between silence
and denial. It also depends on editorial selection. The prominent
role of `553` measures the coverage of its mapping here. It gives no
ranking of the importance or authority of the councils.

## Reproduction

The [test](../../tests/test_research_witnesses.py) enumerates all subsets
through each first successful size, checks every single deletion of
the five-member selections, and repeats the stricter comparison.
The commands run offline from the repository root.

```sh
python3 -m casaubon.readings 'one nature' 553 681 2014
python3 -m unittest tests.test_research_witnesses
```
