# Can a third fragment distinguish two tied witnesses?

[Investigations](README.md) · [Typed readings](../language.md) · [Comparison and pooling](../compare/README.md)

Cyril and Gregory give the same answers to every registered phrase.
Yet the [mapping of Cyril’s second letter](../../sources/04-ephesus/case.json)
(`431`, “Cyril II, union and birth”) grants `union`. The
[Gregory fragment](../../sources/12-gregory/case.json) lacks it.
Could a third text supply just enough to establish “one nature” as
union without fusion or division on Cyril’s side alone?

The tie itself depends on an editorial decision. For `Gregory101`,
Letter 101, “Contrast of flesh and divinity”, the [catalog](../../sources/catalog.json#L175-L190)
transcribes *παθητὸν σαρκί, ἀπαθῆ θεότητι*. Its gloss reads “Capable
of suffering in flesh, impassible in divinity.” The case grants an
event, `suffered(word,human)`, and a denial, `!suffered(word,divine)`.
Taking the first adjective as capacity alone and withholding the event
would leave human suffering OPEN for Gregory and lose the tie before
pooling. In [Cyril II, suffering](../../sources/04-ephesus/README.md),
the human event follows by `passion` from the child’s suffering and
identity with the Word. The divine denial is direct. We consulted the
local records only. The linked editions of
[Gregory](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [Cyril](https://www.papalencyclicals.net/councils/ecum03.htm)
remain unconsulted.

## The comparison

[Which witnesses distinguish the readings?](witnesses.md) holds a
document fixed and varies the reading. Here we hold **all** readings
fixed and substitute one document for another. Start each key alone
with all its mapped grants and no local commitments. Close under the
[ground rules](../../casaubon/corpus.py) and record both signs of each
question. In [registry order](../../casaubon/dialogue.py#L33-L59) the
16 positions are

* one hypostasis, three hypostases (essence then person each time)
* one will, two wills (natural then personal)
* one nature, one incarnate nature (union, fusion, number)
* God suffered (flesh then divinity).

The two nature phrases repeat three formulas, giving 13 distinct
questions. Read `+` as SUPPORTED, `-` as OPPOSED, `.` as OPEN and
`B` as BOTH. OPEN means neither sign follows in this fragment.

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

For every unordered pair in a row, pool each member separately with
each of the other 20 keys. Close both unions of grants afresh. Any
unequal position counts as a split. **0 of 39 ties broke in 780 comparisons**
(36 pairs in the first row and three more pairs). Across all 231
two-key pools, every observed sign already followed on at least one
side alone. Intersecting conclusions would miss such one-sided evidence.

## Why the ties survive

Direct grants and single-premise rules such as `cross` and exact-count
exclusion need only one source. Just two rules with multiple premises
can reach the observed signs. Their inputs are never rule conclusions.

* Only `431` grants `suffered(child,human)`. It already grants
  `sameperson(child,word)`, completing `passion`.
* Only `451`, `553` and `2014` grant `!divided`. Each also grants
  `union` and `!fusion`, completing `united`.

Thus even in a larger pool of whole keys, any derivation of an
observed sign has a witness in one member. Conversely every member’s
signs persist under pooling. Taking the union of equal sets of observed
signs with the same further set preserves equality. This argument
concerns the selected questions. Asking about `union` itself already
separates Cyril and Gregory.

## A smaller intervention that does split the pair

Start two fresh sessions with no prior grants or readings. Ask the
explicit formula `united` for the union reading of “one nature”.
In the first session [Cairo](../../sources/07-wills/case.json)
(`2014`, §§4–5, union and distinction) proves it alone by rule.
All three answers are SUPPORTED.

```text
use none
A uses 431
B uses Gregory101
C uses 2014
C ? united
A&C ? united
B&C ? united
```

Now replace Cairo by just two hypothetical commitments drawn from
those clauses. This changes the intervention. It makes no attribution
of a selective reading to the signatories.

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

The answers are OPEN, SUPPORTED, OPEN. Neither A nor C alone has
`united`. Only A supplies the missing `union`. Deleting either denial
leaves all three answers OPEN. In contrast, opposition to `fusion`
comes directly from C on both sides.

We tried every subset of the five inputs to `passion` and `united`
as shared local grants, including the empty set, on all 39 ties.
**4 of 32 subsets broke the same 9 ties**. Exactly those four contain
both denials and omit `union`, with either choice for each passion
input. They separate `431` from `Gregory101` and
[`1994`](../../sources/04-ephesus/case.json#L37-L50) from each
of its eight partners. Only the “Union and Marian titles” mapping
grants `union` in that all-OPEN row. Two added grants therefore suffice and are
minimal in this trial. The whole-document result depends on which
premises travel together.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_research_silent_pairs
```

The [test](../../tests/test_research_silent_pairs.py) checks the table,
searches backwards from each sign as a control on forward pooling,
replays both transcripts and exhausts both finite ranges without
stopping at the first split. Signed denial is distinct from a proof
of non-derivability. These Python trials add no [Agda certificates](../../agda/README.md).
