# Can a third fragment distinguish two tied witnesses?

[Investigations](README.md) · [Typed readings](../language.md) · [Comparison and pooling](../compare/README.md)

What would it take to read “one nature” as union without fusion or
division? The [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json)
(`431`, “Cyril II, union and birth”) grants `union`, a premise absent
from the [Gregory fragment](../../sources/12-gregory/case.json).
Yet neither fragment establishes the full claim, `united`. The two
give the same answers on every registered reading. No third
fragment in the collection breaks the tie.

The Cairo agreement illustrates the difficulty. Along with the
two denials Cyril needs, its mapped clauses supply the very premise
that distinguishes his letter from Gregory’s fragment. With Cairo
to draw on, either side can make the whole argument. If we borrow
just the denials of fusion and division, Cyril’s side can still
make it and Gregory’s cannot.

The tie itself turns on the force of an adjective. For
`Gregory101`, Letter 101, “Contrast of flesh and divinity”, the
[catalog](../../sources/catalog.json#L175-L190) transcribes
*παθητὸν σαρκί, ἀπαθῆ θεότητι*. Its gloss reads “Capable
of suffering in flesh, impassible in divinity.” To say that the Word
could suffer in the flesh leaves open whether he did. Alongside
the denial `!suffered(word,divine)`, the editorial reading of the
letter grants the event itself, `suffered(word,human)`.

Cyril reaches the same affirmation by another route. In
[Cyril II, suffering](../../sources/04-ephesus/README.md), it is the
child who suffers in the flesh. Since Cyril identifies the child with
the Word, the rule `passion` attributes that suffering to the Word.
The mapping denies divine suffering directly. If we took Gregory’s
first adjective to express capacity alone and withheld the event,
suffering in the flesh would remain OPEN for Gregory. The two
fragments would then differ before a third witness entered the
discussion.

We consulted only the local records. The linked editions of
[Gregory](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Cyril](https://www.papalencyclicals.net/councils/ecum03.htm)
remain unconsulted.

## The comparison

[Which witnesses distinguish the readings?](witnesses.md) holds a
document fixed and varies the reading. Here we hold **all** readings
fixed and substitute one document for another. Each key represents
a fragment with all its mapped grants and no local commitments.
After applying the [ground rules](../../casaubon/corpus.py), we compare
the affirmations and denials that follow on the questions below.
Two keys tie when they agree on both sets of signs, however
different their proofs.

Each position records the answer to one reading. Following
[registry order](../../casaubon/dialogue.py#L33-L59), the table
assigns its 16 positions as follows.

* one hypostasis, three hypostases (essence then person each time)
* one will, two wills (natural then personal)
* one nature, one incarnate nature (union, fusion, number)
* God suffered (flesh then divinity).

Because the two nature phrases repeat the same three formulas,
the table covers 13 distinct questions. A `+` means SUPPORTED,
a `-` OPPOSED and a `B` BOTH. A dot (`.`) means OPEN, so neither
sign follows from the fragment under these rules.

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

The plus sign in the penultimate position records an agreement
that crosses two rows. Cyril’s second letter and Gregory’s fragment
affirm suffering in the flesh, as do `Cyril12` and `Leo28`. The
last position separates the pairs. Where the first pair denies
suffering in divinity, the second leaves it open. On union without
fusion or division, all four are silent.

Such silence might conceal the beginnings of an argument that a
third witness could complete for one member of a pair alone. An
intersection of conclusions would discard any premise that only
one witness could establish. We therefore add the third witness’s
grants to each fragment separately and compare what follows in
the two pools.

The first row accounts for 36 unordered pairs and the other rows
for three more. With each of the other 20 keys in turn as the third
witness, **0 of 39 ties broke in 780 comparisons**. Across all 231
two-key pools, every observed sign already followed from at least
one member alone.

## Why the ties survive

Where could an argument have required both fragments? A direct
grant always belongs to one of them. If a rule such as `cross` or
exact-count exclusion needs only one premise, the fragment that
establishes the premise can carry the argument a step further.
Only two rules leading to the signs we observe require several
premises. Since no rule concludes any of those premises, we can
trace each one straight to the documents that grant it.

For `passion`, only `431` grants the child’s suffering in the flesh,
`suffered(child,human)`. The same letter supplies the identity
`sameperson(child,word)` that allows us to attribute the suffering
to the Word. For `united`, the telling premise is the denial of
division. Only `451`, `553` and `2014` grant `!divided`, and each
also grants `union` and `!fusion`. Any whole fragment that supplies
Cyril with the missing denial of division thus brings Gregory
everything he needs as well.

The [closure theorem for whole documents](theory.md#one-theorem-about-all-selections)
explains why the same result holds however many fragments we pool.
Each rule at
issue has a premise such that every document supplying it can
already establish the conclusion. Hence every observed sign in
the pool follows from some member alone. Since each member’s
signs also persist in the pool, we obtain exactly the union of
their observed signs. Adding the same witness to two tied fragments
enlarges both sets by the same signs, if at all.

We could distinguish Cyril from Gregory at once by asking about
`union` itself. To keep the question fixed at `united` and let
Cyril’s affirmation make a difference, we need the denial of
division to come without the premise `union`.

## A smaller intervention that does split the pair

In the [Cairo](../../sources/07-wills/case.json) agreement
(`2014`, §§4–5, union and distinction), the affirmation and the
denial occur together. A brings Cyril’s second letter to the
exchange and B brings Gregory’s fragment. Before pooling Cairo
with either, we ask whether C can establish `united`, the union
reading of “one nature”, from Cairo alone.

```text
use none
A uses 431
B uses Gregory101
C uses 2014
C ? united
A&C ? united
B&C ? united
```

All three answers are SUPPORTED. The first explains the other two,
since C has all three premises without help from either letter.

Suppose now that C borrows only the denials of fusion and division
from the same clauses. We vary C’s hypothetical commitments without
attributing that selection to the signatories.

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

This time the answers are OPEN, SUPPORTED, OPEN. Although neither
A nor C alone can establish `united`, A supplies the `union` that
C lacks. B cannot. The denial of `fusion` comes directly from C
in both pools. With either denial removed, all three answers to
`united` are OPEN.

## How much of the third witness can we keep?

Borrowing just two denials leaves out much else in Cairo, including
the counts of wills in §8. Would the difference survive if we kept
everything except the affirmation of union? The question is especially
pointed for [Constantinople II](../../sources/06-one-nature/case.json).
The mapping of Anathemas 4–5 places `union` alongside `!divided`,
while Anathemas 7–8 supply `!fusion`. Setting aside the whole of
4–5 would cost Cyril one of the very denials he needs.

We therefore withheld one direct grant at a time from a fresh local
copy of each mapping, leaving both letters intact. These hypothetical
edits test the dependence of the argument on individual premises.
They imply no change to the texts or to our readings of them.
The 37 trials cover all 14 grants of [Chalcedon](../../sources/05-chalcedon/case.json)
(`451`, including the Definition’s final confession), 15 of
Constantinople II (`553`) and 8 of Cairo (`2014`).

Only withholding `union` split the pair in each mapping. With all
its grants, each third witness supports `united` on its own. Without
`union` it leaves that question OPEN, and the two pools answer
SUPPORTED with Cyril and OPEN with Gregory. Of the 13 distinct
formulas, only `united` distinguishes the pools, though it appears
under both “one nature” and “one incarnate nature”.

The reason extends to any selection of grants from these mappings.
If either denial is missing, neither letter can supply it and both
pools leave `united` OPEN. With both denials in hand, the third
witness can prove `united` on its own if it grants `union`.
Only when it withholds that affirmation while retaining both denials
does the proof depend on Cyril’s contribution. The other grants
cannot introduce a second difference through `passion`, since both
letters already affirm the Word’s suffering in the flesh.

## Which other ties depend on union?

The same dependence on `union` brings out a difference hidden in
the first row of the table. Although every answer there is OPEN,
[`1994`](../../sources/04-ephesus/case.json#L37-L50) alone among
those keys grants `union` in its “Union and Marian titles” mapping.
The two denials therefore distinguish it from each of its eight
partners just as they distinguish `431` from `Gregory101`.

Across all selections from the five inputs to `passion` and `united`,
**4 of 32 subsets broke the same 9 ties**. Those four are precisely
the selections that contain both denials and omit `union`. Either
input to `passion` may be present or absent without affecting the
result, so two added grants are sufficient and minimal in this trial.

Why does less of Cairo tell us more about Cyril? With just the
denials, the argument for union without fusion or division depends
on Cyril’s own affirmation of union. Restoring Cairo’s affirmation
leaves that proof intact but gives Gregory’s side a proof as well.
The tie tells us how far the fragments agree in their answers
while leaving the grounds of that agreement out of view.

## Reproduce offline

Run the focused test from the repository root.

```sh
python3.12 -B -m unittest tests.test_research_silent_pairs
```

The [test](../../tests/test_research_silent_pairs.py) checks the table
and computes the consequences of each two-document pool afresh.
For individual documents and whole-document pools it also searches
backwards from each sign, using the same grants and rules as in
the forward calculation. It compares the two pools for every
third key available to each tied pair.

The hypothetical trials use forward closure alone. In the deletion
control the test closes the remaining direct grants afresh, first
alone and then with each letter separately, and compares the pools
on all 13 formulas. In the five-input trial, for each of
the 39 ties it adds the same local grants to both sides, trying
every subset of the five inputs, including the empty set. In all
trials a difference at any position counts as a split, and the
search continues after a split.

Both transcripts start in fresh sessions with no prior grants or
readings. The test replays both exchanges and repeats the second
with each denial omitted in turn. A signed denial is distinct from
a proof of non-derivability. These Python trials add no
[Agda certificates](../../agda/README.md).
