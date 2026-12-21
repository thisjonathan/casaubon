# Can a third fragment distinguish two tied witnesses?

[Investigations](README.md) · [Typed readings](../language.md) · [Comparison and pooling](../compare/README.md)

What would it take to read “one nature” as union without fusion or
division? The [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json)
(`431`, “Cyril II, union and birth”) grants `union`, a premise absent
from the [Gregory fragment](../../sources/12-gregory/case.json).
Yet neither fragment establishes the full claim, `united`, and the
two give the same answers to every registered phrase. No third
fragment in the collection breaks the tie. The Cairo agreement
shows why. Its mapped clauses supply the entire argument on either
side. If we borrow only the denials of fusion and division, the
argument has a gap that only Cyril can fill.

The tie itself depends on how we read Gregory on suffering. For
`Gregory101`, Letter 101, “Contrast of flesh and divinity”, the
[catalog](../../sources/catalog.json#L175-L190) transcribes
*παθητὸν σαρκί, ἀπαθῆ θεότητι*. Its gloss reads “Capable
of suffering in flesh, impassible in divinity.” The step from capacity
to event belongs to the editorial reading of the letter. Alongside
the denial `!suffered(word,divine)`, the case grants that the Word
suffered in the flesh, `suffered(word,human)`.

Cyril reaches the same affirmation by another route. In
[Cyril II, suffering](../../sources/04-ephesus/README.md), it is the
child who suffers in the flesh. Since Cyril identifies the child with
the Word, the rule `passion` attributes that suffering to the Word.
The divine denial is direct. If we took Gregory’s first adjective
to express capacity alone and withheld the event, human suffering
would remain OPEN for Gregory. Cyril and Gregory would then differ
before we brought in a third witness.

We consulted only the local records. The linked editions of
[Gregory](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Cyril](https://www.papalencyclicals.net/councils/ecum03.htm)
remain unconsulted.

## The comparison

[Which witnesses distinguish the readings?](witnesses.md) holds a
document fixed and varies the reading. Here we hold **all** readings
fixed and substitute one document for another. Each key represents
a fragment with all its mapped grants and no local commitments.
Two keys tie if, after applying the [ground rules](../../casaubon/corpus.py),
they support exactly the same affirmations and exactly the same
denials on the questions below, however they reach those answers.

The table gives each reading a position. In
[registry order](../../casaubon/dialogue.py#L33-L59) the 16 positions are

* one hypostasis, three hypostases (essence then person each time)
* one will, two wills (natural then personal)
* one nature, one incarnate nature (union, fusion, number)
* God suffered (flesh then divinity).

The two nature phrases repeat three formulas, giving 13 distinct
questions. A `+` means SUPPORTED, a `-` OPPOSED and a `B` BOTH.
A dot (`.`) means OPEN. Neither sign follows in this fragment.

| Verdicts | Document keys |
| --- | --- |
| `................` | 325, Arius, 381, 1994, 787, 1439, John1526, Quicumque, Augustine5 |
| `+--+............` | 362, 382 |
| `+.-.............` | Tert25 |
| `..............+-` | 431, Gregory101 |
| `...............-` | Nestorius |
| `..............+.` | Cyril12, Leo28 |
| `........+--+--.-` | 451 |
| `.........-..-...` | Vincent14 |
| `+--+....+--+--+.` | 553 |
| `....-.+...-..-..` | 681 |
| `....-++-+-.+-...` | 2014 |

The last two positions show why Cyril’s second letter and Gregory’s
fragment occupy a different row from `Cyril12` and `Leo28`. Both pairs
affirm suffering in the flesh, but where the first pair denies
suffering in divinity, the second leaves the question open. On the
question of union without fusion or division, all four are silent.

A third witness might supply what one member of a pair needs to
complete an argument. To see whether it does, we pool its grants
with each member’s separately and compare the two sets of answers.
Intersecting conclusions would discard anything only one witness
could establish and miss what it contributes to the pool.

The first row accounts for 36 unordered pairs and the other rows
for three more. With each of the other 20 keys in turn as the third
witness, **0 of 39 ties broke in 780 comparisons**. Across all 231
two-key pools, every observed sign already followed from at least
one member alone. Why did none of these signs require evidence
from both fragments?

## Why the ties survive

A direct grant already has a source, and a single-premise rule such
as `cross` or exact-count exclusion can be applied wherever its
premise holds. Only two rules with multiple premises can reach the
signs observed here. None of their inputs is a rule conclusion, so
we can see from the grants themselves whether the premises ever
need to come from different documents.

For `passion`, the decisive fact is who grants the child’s suffering.
Only `431` grants `suffered(child,human)`, and it also supplies the
identity `sameperson(child,word)`. For `united`, the corresponding
premise is the denial of division. Only `451`, `553` and `2014` grant
`!divided`. Each also grants `union` and `!fusion`. Any whole fragment
that could supply Cyril with the missing denial of division can
therefore make the entire argument for Gregory as well.

The general theorem on pooling whole documents applies here because
each of these rules has a premise whose every supplier can already
establish the conclusion. However large the pool, each observed
sign therefore has a witness in one member. Since every member’s
signs also persist in the pool, the pool gives us exactly the union
of their observed signs. Two equal sets of signs remain equal when
we add the same witness to each.

The restriction to the selected questions matters. Asking about
`union` itself would already separate Cyril and Gregory. To see the
difference while still asking about `united`, we need a witness who
can deny division without also supplying `union`.

## A smaller intervention that does split the pair

The [Cairo](../../sources/07-wills/case.json) agreement
(`2014`, §§4–5, union and distinction) shows why a whole witness
gives us too much. A and B bring Cyril and Gregory respectively
to the exchange. We ask whether C, with Cairo alone, can establish
`united`, the union reading of “one nature”, and then ask the same
question of each pool. All three answers are SUPPORTED. The first
explains the other two, since C already has all three premises of
the rule.

```text
use none
A uses 431
B uses Gregory101
C uses 2014
C ? united
A&C ? united
B&C ? united
```

What if C contributed only the denials of fusion and division?
These two hypothetical commitments come from the same clauses.
We change what C contributes to the argument without attributing
a selective reading to the signatories.

```text
use none
A uses 431
B uses Gregory101
C - fusion
C - divided
C ? united
A&C ? united
B&C ? united
```

The answers are OPEN, SUPPORTED, OPEN. Neither A nor C alone can
establish `united`, but A supplies the `union` that C now lacks.
B cannot do so. The denial of `fusion`, by contrast, comes directly
from C on both sides. Deleting either denial leaves all three answers
to `united` OPEN.

The same dependence on `union` explains a difference hidden in the
first row of the table. Although every answer there is OPEN,
[`1994`](../../sources/04-ephesus/case.json#L37-L50) alone among
those keys grants `union` in its “Union and Marian titles” mapping.
The two denials therefore distinguish it from each of its eight
partners just as they distinguish `431` from `Gregory101`.

Across all selections from the five inputs to `passion` and `united`,
**4 of 32 subsets broke the same 9 ties**. Exactly those
four contain both denials and omit `union`. Either input to `passion`
can be present or absent without affecting the result. Two added
grants are thus sufficient and minimal in this trial.

Cairo’s denials let us see what Cyril contributes precisely because
we have withheld Cairo’s own affirmation of union. Restoring that
premise preserves the proof on Cyril’s side and gives Gregory’s
side the same conclusion. The tie survives because of the way the
premises travel together in these fragments. It tells us how far
the answers agree while leaving their grounds out of view.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_research_silent_pairs
```

The [test](../../tests/test_research_silent_pairs.py) checks the table
and closes each union of grants afresh. It searches backwards from
each sign with the same grants and rules as a control on forward
pooling. Any unequal position counts as a split. The search covers
every third key for each tied pair and, in a separate trial, every
subset of the five inputs, including the empty set, as shared local
grants on all 39 ties. Neither search stops at the first split.

Both transcripts start in fresh sessions with no prior grants or
readings. The test replays them and checks each single deletion of
a denial in the second exchange. A signed denial is distinct from
a proof of non-derivability. These Python trials add no
[Agda certificates](../../agda/README.md).
