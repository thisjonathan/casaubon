# Can a third fragment distinguish two tied witnesses?

[Investigations](README.md) · [Typed readings](../language.md) · [Comparison and pooling](../compare/README.md)

Cyril of Alexandria affirms that Christ’s divinity and humanity
are united. Does that give us grounds to speak of “one nature”?
On one reading we must also rule out fusing divinity and humanity
into a single substance and dividing Christ into two subjects.

The [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json)
(`431`) gives us the affirmation in “Cyril II, union and birth”.
The entry “Cyril II, one Son” might seem to settle the question
of division too. The editor takes it to count one subject. Under
our rules this excludes a count of two subjects, but we need a
separate premise to deny division. The passages selected from
Cyril’s letter supply neither that denial nor the denial of fusion.

The [fragment of Gregory of Nazianzus](../../sources/12-gregory/case.json)
lacks even the affirmation of union. Yet if we ask whether divinity
and humanity are united without fusion or division, both fragments
leave the question open. We will write `union` for the affirmation
and `united` for the conclusion that requires all three premises.

How could we tell from the answer what Cyril contributes?
We might read each letter in turn alongside a third witness who
supplies the missing denials. On the reference edition’s reading,
the Cairo agreement supplies both. But Cairo also affirms union,
so we could leave out either letter and still have the entire
argument. **If we borrow just the two denials from Cairo, the
letter has to supply the affirmation.** Only Cyril’s letter does.

Could we tell the fragments apart without borrowing anything?
On the reference reading they give the same answers to all the
questions in our table. Their agreement on whether the Word
suffered in the flesh turns on how we read one adjective in Gregory.

For `Gregory101`, Letter 101, “Contrast of flesh and divinity”, the
[catalog](../../sources/catalog.json#L175-L190) transcribes
*παθητὸν σαρκί, ἀπαθῆ θεότητι*. Its gloss reads “Capable
of suffering in flesh, impassible in divinity.” To say that the Word
could suffer in the flesh leaves open whether he did. Alongside
the denial `!suffered(word,divine)`, the editor grants the event
itself, `suffered(word,human)`, on the strength of the wider letter.

In [Cyril II, suffering](../../sources/04-ephesus/README.md), the child
suffers in the flesh. Since Cyril identifies the child with the Word,
the rule `passion` attributes that suffering to the Word. The mapping
denies divine suffering directly.

If we read Gregory’s first adjective as capacity alone and withhold
the event, suffering in the flesh remains OPEN for Gregory. Cyril’s
argument still establishes that the Word suffered in the flesh.
We could then tell the fragments apart without a third witness,
though we would have no grounds for saying that Gregory denied
the event.

We used the local records. The linked editions of
[Gregory](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Cyril](https://www.papalencyclicals.net/councils/ecum03.htm)
remain unconsulted.

## The comparison

[Which witnesses distinguish the readings?](witnesses.md) asks how
one document answers different questions. Here we put the same
questions to different documents. Each key names a *fragment*, the
passages selected from one document. We start with all the premises
the editor assigns to each fragment (its *grants*) and no extra
commitments. For Gregory this means accepting the editor’s reading
of the wider letter and including the event.

For each question we record what follows under the [ground rules](../../casaubon/corpus.py).
A `+` means only the affirmation follows (SUPPORTED), a `-` only the
denial (OPPOSED), a `B` both (BOTH), and a dot (`.`) neither (OPEN).
A denial is itself a claim, so proving it does not establish that
the affirmation is impossible to derive.

**One different verdict on the same question distinguishes two
witnesses.** OPEN against SUPPORTED suffices. If every verdict
agrees, the witnesses tie even when they reach an answer by
different proofs, as Cyril and Gregory do for suffering in the
flesh.

Each row groups the fragments that give the same answers in
all 16 positions. We read the positions from left to right in
[registry order](../../casaubon/dialogue.py#L33-L59).

* one hypostasis, three hypostases (essence then person each time)
* one will, two wills (natural then personal)
* one nature, one incarnate nature (union, fusion, and number)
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

The last two positions show why it matters to specify the respect
in which the Word suffered. Cyril’s second letter and Gregory’s
fragment end in `+-`, while Cyril’s Twelfth Anathema
(`Cyril12`) and Leo’s Letter 28 (`Leo28`) end in `+.`. All four
affirm suffering in the flesh, but only the first pair denies
suffering in divinity. On union without fusion or division all
four are silent.

Yet Cyril’s second letter supplies one of the three premises.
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

Could we do better for Cyril by taking several whole fragments
together? At least one would have to deny division, since no rule
lets us infer that denial. Only three fragments supply it, and
each already supplies the other two premises. Even if we use
Cyril’s affirmation in the proof, we could replace it with the
affirmation from whichever fragment denied division. The proof
would work just as well alongside Gregory.

To see why the same difficulty arises across the table, suppose
we could derive an affirmation or denial that no member of a pool
could establish alone. Somewhere in the proof there must be a
first step that goes beyond what any one member can establish.
We can rule out a direct grant, which comes from one member.
If the step uses just one premise, some member already supplies
that premise and can take the step alone.
For instance, `cross` infers suffering in the flesh from crucifixion
in the flesh, and an exact count excludes a different count of
the same thing.

Only two rules contributing to our answers need several premises.
No rule produces any of those premises, so we can look directly
at which fragments supply them.

* For `passion`, only `431` grants the child’s suffering in the flesh,
  `suffered(child,human)`. It also supplies the identity
  `sameperson(child,word)` needed to attribute the suffering to the Word.
* For `united`, only `451`, `553`, and `2014` deny division (`!divided`).
  Each also affirms union (`union`) and denies fusion (`!fusion`).

Neither rule can give us the first such step. For every rule
behind our answers we have found a premise such that any whole
fragment supplying it can establish the conclusion on its own.
That is the hypothesis of the
[closure theorem for whole documents](theory.md#one-theorem-about-all-selections).

However many whole fragments we pool, each affirmation or denial
in the table follows exactly when some member can establish it
alone. Since tied witnesses start with the same answers, adding
the same fragments to each side gives both the same new
affirmations and denials. The tie survives.

We could distinguish Cyril from Gregory at once by asking about
`union` itself. To keep the question fixed at `united`, we need
a way to borrow the denial of division without also borrowing
the affirmation that always accompanies it in a whole fragment.

## A smaller intervention that does split the pair

In the [Cairo](../../sources/07-wills/case.json) agreement
(`2014`, §§4–5, union and distinction), the editor records both
denials alongside `union`. A takes Cyril’s letter, B takes Gregory’s,
and C takes Cairo. To see whether we need either letter for the
union reading of “one nature” (`united`), we ask first what follows
from C alone. We then put the same question to C with Cyril
(`A&C`) and to C with Gregory (`B&C`).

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

This time the answers are OPEN, SUPPORTED, and OPEN. C lacks the
affirmation of union and A lacks both denials. Together they have
all three premises, whereas B and C still lack `union`. Both pools
owe their denial of `fusion` directly to C. If C omits either
denial, all three answers to `united` are OPEN.

## How much of the third witness can we keep?

Borrowing just two denials leaves out much else in Cairo, including
the counts of wills in §8. Would the difference survive if we kept
everything except the affirmation of union? We can ask the same
question of all three fragments that deny division.

For [Constantinople II](../../sources/06-one-nature/case.json)
it matters whether we omit a premise or a whole passage.
The mapping of Anathemas 4–5 places `union` alongside `!divided`,
while Anathemas 7–8 supply `!fusion`. Setting aside the whole of
4–5 would cost Cyril one of the very denials he needs.

We left both letters intact and withheld one direct grant at a time
from a fresh copy of each mapping. The 37 trials cover all 14 grants
of [Chalcedon](../../sources/05-chalcedon/case.json) (`451`, including the
Definition’s final confession), 15 of Constantinople II (`553`), and
8 of Cairo (`2014`). These hypothetical omissions test the argument
without revising our readings of the texts.

Only withholding `union` split the pair in each mapping. Each intact
fragment supports `united` on its own. With the affirmation removed,
the verdict is OPEN for the fragment alone, SUPPORTED with Cyril,
and OPEN with Gregory. Only one of the 13 formulas distinguishes
the pools, though it appears under both “one nature” and “one incarnate nature”.

The same reasoning covers any selection of grants from these
mappings. Neither letter can replace a missing denial, so losing
either leaves both pools OPEN on `united`. With both denials present,
the argument depends on Cyril only if the selection lacks `union`.
The other rule with several premises, `passion`, cannot separate
the letters because both already affirm the Word’s suffering in
the flesh. A rule with just one premise cannot draw on a second
fragment to complete a proof.

## Which other ties depend on union?

Since `union` has no position of its own in the table, even a
fragment with a dot in every position could supply it. Among
the nine fragments that leave every question OPEN, the
Catholic–Assyrian declaration of [`1994`](../../sources/04-ephesus/case.json#L37-L50)
alone grants `union`, in “Union and Marian titles”. Adding the two
denials distinguishes it from each of its eight partners just as
it distinguishes `431` from `Gregory101`.

Could a different choice of premises break any of the remaining
ties? We took the five inputs to `passion` and `united` and added
each possible subset to both sides of every tie.
**4 of 32 subsets broke the same 9 ties**. The other subsets
broke none. Each successful subset contains both denials and
omits `union`. Either input to `passion` can be present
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
recomputes all two-document pools, and compares them for every
eligible third key. For each fragment and whole-document pool it
also searches backwards from each sign using the same grants and
rules as the forward calculation.

The trials with a third fragment and the five-input trial use
forward closure alone for the hypothetical selections of grants.
After each omission the test derives the consequences afresh for
the remaining grants alone and with each letter separately, comparing the pools
on all 13 formulas. For each tie the five-input trial adds the same
subset to both sides, exhausting all subsets including the empty
one even after finding a split.

Both transcripts start in fresh sessions with no prior grants or
readings. The test replays both and repeats the second with each
denial omitted in turn. These Python trials add no
[Agda certificates](../../agda/README.md).
