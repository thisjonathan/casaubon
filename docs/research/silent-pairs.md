# Can a third fragment distinguish two tied witnesses?

[Investigations](README.md) · [Typed readings](../language.md) · [Comparison and pooling](../compare/README.md)

Cyril of Alexandria affirms that Christ’s divinity and humanity
are united. Does that give us grounds to speak of “one nature”?
On one reading we must also rule out fusing divinity and humanity
into a single substance and dividing Christ into two subjects.
The [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json)
(`431`, “Cyril II, union and birth”) gives us the affirmation
(`union`) but neither denial. So the full claim (`united`) remains
open, just as it does in the [fragment of Gregory of Nazianzus](../../sources/12-gregory/case.json),
where even the affirmation is missing.

The Cairo agreement supplies both denials. Read alongside Cyril,
it completes his argument. But it also affirms union, so a reader
starting with Gregory can reach the same conclusion. **Borrow just
the two denials from Cairo and only Cyril’s side can complete the
argument.**

The two letters agree on every question in our table, but the
agreement about suffering depends on how we read one adjective.
For `Gregory101`, Letter 101, “Contrast of flesh and divinity”, the
[catalog](../../sources/catalog.json#L175-L190) transcribes
*παθητὸν σαρκί, ἀπαθῆ θεότητι*. Its gloss reads “Capable
of suffering in flesh, impassible in divinity.” To say that the Word
could suffer in the flesh leaves open whether he did. Alongside
the denial `!suffered(word,divine)`, the editorial reading of the
letter grants the event itself, `suffered(word,human)`.

In [Cyril II, suffering](../../sources/04-ephesus/README.md), the child
suffers in the flesh. Since Cyril identifies the child with the Word,
the rule `passion` attributes that suffering to the Word. The mapping
denies divine suffering directly. If we read Gregory’s first adjective
as capacity alone and withhold the event, suffering in the flesh
remains OPEN for Gregory. The letters would then differ before
we consulted a third witness.

We used the local records. The linked editions of
[Gregory](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Cyril](https://www.papalencyclicals.net/councils/ecum03.htm)
remain unconsulted.

## The comparison

[Which witnesses distinguish the readings?](witnesses.md) asks how
one document answers different questions. Here we put the same
questions to different documents. Each key names a *fragment*, the
passages selected from one document. We start with all the premises
the editor assigns to it (its *grants*) and no extra commitments.

For each question we record what follows under the [ground rules](../../casaubon/corpus.py).
A `+` means only the affirmation follows (SUPPORTED), a `-` only the
denial (OPPOSED), a `B` both (BOTH) and a dot (`.`) neither (OPEN).
A denial is itself a claim, so proving it does not establish that
the affirmation is impossible to derive.

**One different verdict anywhere in the row distinguishes two
witnesses.** OPEN against SUPPORTED suffices, while different
proofs of the same verdict leave a tie. The 16 positions follow
[registry order](../../casaubon/dialogue.py#L33-L59).

* one hypostasis, three hypostases (essence then person each time)
* one will, two wills (natural then personal)
* one nature, one incarnate nature (union, fusion, number)
* God suffered (flesh then divinity).

The two nature phrases repeat the same three questions, leaving
13 distinct questions in all. In both triples the first position
asks about `united`. The bare affirmation `union` has no position
of its own.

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

Read the last two positions together. Cyril’s second letter and
Gregory’s fragment end in `+-`, while Cyril’s Twelfth Anathema
(`Cyril12`) and Leo’s Letter 28 (`Leo28`) end in `+.`. All four
affirm suffering in the flesh, but only the first pair denies
suffering in divinity. On union without fusion or division all
four are silent.

Could a third witness complete a proof for just one member of a
tied pair? Keeping only conclusions the two share would discard
Cyril’s affirmation of union before we could try. Instead we pool
each fragment’s grants separately with the third witness’s grants
and compare the two resulting rows.

The nine keys in the first row give 36 unordered pairs. Three
other rows contribute one pair each. We tried each of the remaining
20 keys in turn for each pair. **0 of 39 ties broke in 780 comparisons**.
In all 231 two-document pools, every affirmation or denial we
observed already followed from at least one member alone.

## Why the ties survive

For a pool to yield a new affirmation or denial, some step would
have to draw on both documents. A direct grant comes from one.
A rule with a single premise can also be applied within the
fragment that supplies it. For instance, `cross` infers suffering
from crucifixion, and an exact count excludes a different count
of the same thing.

Only two rules contributing to our answers need several premises.
No rule produces any of those premises, so we can look directly
at which passages supply them.

* For `passion`, only `431` grants the child’s suffering in the flesh,
  `suffered(child,human)`. It also supplies the identity
  `sameperson(child,word)` needed to attribute the suffering to the Word.
* For `united`, only `451`, `553` and `2014` deny division (`!divided`).
  Each also affirms union (`union`) and denies fusion (`!fusion`).

For each rule we have found a premise with a special property.
Every whole fragment that supplies it can already establish the
conclusion. The [closure theorem for whole documents](theory.md#one-theorem-about-all-selections)
therefore applies to these questions. However many fragments we
pool, we keep all the affirmations and denials available from
individual members and gain no others. Adding the same fragments
to two tied witnesses adds the same signs to both.

Asking about `union` itself would distinguish the letters at once.
To see Cyril’s contribution while still asking about `united`, we
need a source that denies division without also supplying `union`.

## A smaller intervention that does split the pair

In the [Cairo](../../sources/07-wills/case.json) agreement
(`2014`, §§4–5, union and distinction), those commitments come
together. A takes Cyril’s letter, B takes Gregory’s and C takes
Cairo. We ask about the union reading of “one nature” (`united`)
first with C alone, then with C and Cyril (`A&C`), then with C
and Gregory (`B&C`).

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

Now suppose C borrows only the denials of fusion and division.
We make this choice for the speaker without attributing it to
the signatories.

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

This time the answers are OPEN, SUPPORTED, OPEN. C lacks the
affirmation of union and A lacks both denials. Together they have
all three premises, whereas B and C still lack `union`. Both pools
owe their denial of `fusion` directly to C. Remove either denial
and all three answers to `united` are OPEN.

## How much of the third witness can we keep?

Borrowing just two denials leaves out much else in Cairo, including
the counts of wills in §8. Would the difference survive if we kept
everything except the affirmation of union? The question is especially
pointed for [Constantinople II](../../sources/06-one-nature/case.json).
The mapping of Anathemas 4–5 places `union` alongside `!divided`,
while Anathemas 7–8 supply `!fusion`. Setting aside the whole of
4–5 would cost Cyril one of the very denials he needs.

We left both letters intact and withheld one direct grant at a time
from a fresh copy of each mapping. The 37 trials cover all 14 grants
of [Chalcedon](../../sources/05-chalcedon/case.json) (`451`, including the
Definition’s final confession), 15 of Constantinople II (`553`) and
8 of Cairo (`2014`). These hypothetical omissions test the argument
without revising our readings of the texts.

Only withholding `union` split the pair in each mapping. Each intact
fragment supports `united` on its own. With the affirmation removed,
the verdict is OPEN for the fragment alone, SUPPORTED with Cyril
and OPEN with Gregory. Only one of the 13 formulas distinguishes
the pools, though it appears under both “one nature” and “one incarnate nature”.

The same reasoning covers any selection of grants from these
mappings. Neither letter can replace a missing denial, so losing
either leaves both pools OPEN on `united`. With both denials present,
the argument depends on Cyril only if the selection lacks `union`.
The other rule with several premises, `passion`, cannot separate
the letters because both already affirm the Word’s suffering in
the flesh.

## Which other ties depend on union?

Among the nine fragments that leave every question OPEN, the
Catholic–Assyrian declaration of [`1994`](../../sources/04-ephesus/case.json#L37-L50)
alone grants `union`, in “Union and Marian titles”. Adding the two
denials distinguishes it from each of its eight partners just as
it distinguishes `431` from `Gregory101`.

Across all selections from the five inputs to `passion` and `united`,
**4 of 32 subsets broke the same 9 ties**. Each contains both
denials and omits `union`. Either input to `passion` can be present
or absent, which accounts for the four possibilities. Two added
grants are therefore sufficient and minimal in this trial.

Restoring Cairo’s affirmation of union leaves Cyril’s proof intact
and gives Gregory’s side a proof as well. The shorter borrowing
reveals who supplies the affirmation because it leaves that part
of the argument to the letter.

## Reproduce offline

Run the focused test from the repository root.

```sh
python3.12 -B -m unittest tests.test_research_silent_pairs
```

The [test](../../tests/test_research_silent_pairs.py) checks the table,
recomputes all two-document pools and compares them for every
eligible third key. For each fragment and whole-document pool it
also searches backwards from each sign using the same grants and
rules as the forward calculation.

The hypothetical trials use forward closure alone. After each
deletion the test derives the consequences afresh for the remaining
grants alone and with each letter separately, comparing the pools
on all 13 formulas. For each tie the five-input trial adds the same
subset to both sides, exhausting all subsets including the empty
one even after finding a split.

Both transcripts start in fresh sessions with no prior grants or
readings. The test replays both and repeats the second with each
denial omitted in turn. These Python trials add no
[Agda certificates](../../agda/README.md).
