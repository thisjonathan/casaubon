# When does agreement survive intersecting grants first?

[Investigations](README.md) · [Sources for procession](../../sources/13-procession/README.md) · [Executable comparison](../../tests/test_inquiry_common_ground.py)

The Gospel of John names the Father in the clause that speaks of the
Spirit’s procession. Augustine, at the close of an argument in
*De Trinitate*, counts one principle. On what grounds can we say that
the two passages agree about procession from the Father? On the readings adopted here,
each fragment warrants that conclusion, yet no argument for it can
begin from premises the two share.

This is one of **18 pairs** of witnesses whose agreement we would
understate by starting from shared premises. The difficulty lies in recognizing
such a pair. Even when one witness says outright what the other has to
infer, the first may also supply everything needed for the second’s
argument. A single proof on each side can establish agreement. To show
that the agreement would be lost, we have to account for every way
of proving the claim.

In the [local Latin excerpts](../../sources/catalog.json#L207-L253),
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the relative clause *qui a Patre procedit*. The [mapping](../../sources/13-procession/case.json)
takes the clause as direct warrant for `proceeds(spirit,father)`, leaving
open whether the Father is the sole origin. The words preserved for
[`Augustine5`, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
*relative ad Spiritum Sanctum unum principium*, speak of one principle
in relation to the Spirit. Taken alone, they give us `count(principles,one)`
without naming the persons counted together.

According to the catalog, Augustine’s preceding argument identifies
Father and Son together as the origin. The editor therefore includes
joint origin as a second premise, from which the rule
[`jointfather`](../../casaubon/corpus.py) derives what John grants directly.
How much of Augustine’s argument we admit thus matters even for a
question that mentions only the Father. Our comparison rests on the
local records, without independent consultation of the linked editions.

## How little evidence produces the difference?

We can separate the two contributions of Augustine’s argument in a
hypothetical dialogue. J takes John’s premises and A takes Augustine’s.
C speaks for their common ground, receiving only premises granted
directly by both. Here there are none. All three begin without books,
commitments or choices of reading, so the only evidence available when
they answer is what the following lines assign to each of them.

```text
use none
J + proceeds(spirit,father)
A + count(principles,one)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

J and A both answer SUPPORTED, while C answers OPEN. Dropping the
premise of joint origin would leave A with the
[count alone](observations.md#a-family-of-mappings-for-augustine).
A would then answer OPEN too, since the remaining evidence settles
neither side of the question. Dropping the count instead leaves all
three answers intact.

```text
use none
J + proceeds(spirit,father)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

Of the eight subsets of the original commitments, only these two
give two affirmative answers while C answers OPEN. The shorter dialogue
attains a lower bound. Since every rule requires a premise, J and A
each need at least one grant to answer affirmatively.

How often can we do as well? Across the collection, ten of the 26
losses of a shared conclusion require only two premises, counting
each premise once per side. Eight require three and eight require
four. Keeping each fragment’s mapping intact brings the minimum up
to three grants.
Only John paired with Augustine or with [`1439`, Florence](../../sources/09-florence/case.json)
attains it. To see how these losses arise, we need to distinguish
the conclusions we count from the pairs of witnesses who share them.

## Which pairs lose a sign?

The [pooling study](hidden-bridges.md) found that combining whole
documents never produced an affirmation or denial that none of them
could establish separately. The [passion example](../laws/KnowledgeOrder.md)
raises the converse difficulty. Where two witnesses can establish the
same claim separately, how much of their agreement survives if we
restrict both to the premises they share?

For each of the 231 unordered pairs of distinct fragments, G and H
stand for the signed claims each grants directly, ignoring citation
labels. C now denotes closure, the grants together with everything
that follows under the 61 rules. The ordinary [comparison](../../casaubon/dialogue.py#L484-L489)
gives C(G) ∩ C(H) by allowing each witness the full use of its own
premises. Intersecting first gives C(G ∩ H). Any proof from the
intersection is available to each witness with the same premises
and rule applications. The only possible difference, then, is a loss
when we intersect first.

Among the 22 fragments, **152 pairs have no conclusion in common, 61
retain all their nonempty agreement and 18 lose at least one sign**.
A pair can agree on several claims. Counting each signed conclusion
once per pair gives 244 matches, of which 218 survive. All 26 losses
are affirmations (+). Each of the 85 shared denials (!) survives.
A denial is itself a signed claim and leaves open whether the
corresponding affirmation can also be derived.

The advantage of a direct grant depends on who supplies it. When
both witnesses grant the conclusion, the conclusion itself belongs
to the common premises. When just one grants it, as John does, the
other must have a proof by inference. The table sorts the matches
by how many sides grant the conclusion directly.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

The middle row looks almost like a tally of the losses. Yet two
affirmations in that row survive, and two in the last row disappear
even though both witnesses infer them. All four concern the Word’s
human suffering. The following list groups the losses by the five
claims at issue. Within each group every key on the left pairs
with every key on the right. The same pair can recur under several
claims.

* **Procession from the Father** pairs `381`, `John1526`, `Quicumque`
  with `1439`, `Augustine5`. The two pairs involving `Quicumque`
  also lose **procession from the Son**.
* **Human birth of the Word** pairs `431`, `451` with `1994`, `553`.
  **Theotokos** includes those four pairs and adds the same two
  left witnesses paired with `681`, `Gregory101`.
* **Human suffering of the Word** pairs `431` with `Cyril12`,
  `Gregory101`, `Leo28`, `553`, and pairs `Gregory101` with `Leo28`, `553`.

## Can the last step predict survival?

The [proof comparison](../compare/README.md#find-direct-grants-that-another-fragment-derives)
displays one proof per witness for each match in the middle row.
It records a direct grant whenever one is available, even if an
inference would establish the same claim. If we took this difference
between the displayed proofs as our criterion for loss, we would get
the total exactly right. The two counts are **26 each, with only 24
in common**.

The two affirmations that survive in the middle row show what the
display leaves out.
[`Cyril12`, Anathema 12](../../sources/04-ephesus/README.md#god-suffered)
grants that the Word suffered in his humanity. Both `Leo28` and `553`
infer his suffering from his crucifixion in the flesh. So far the
comparison looks just like that of John and Augustine. But Cyril also
grants the crucifixion. Once we restrict Cyril to what he shares with
either witness, the direct warrant for suffering falls away and the
rule `cross` supplies a proof that the display had no occasion to show.

The two losses missed by the comparison arise when we put `431` in
place of `Cyril12`. Now both sides infer suffering. Where `Leo28` and
`553` still rely on crucifixion, the new witness identifies the child
who suffered with the Word and so reaches the conclusion by `passion`.
Neither argument can be made from the shared premises.

How often do different rules compete in this way? Among the losses,
only **three** admit distinct final rules on the two sides when we
consider every proof and exclude direct grants from the count of rules.
The third pairs `431` with `Cyril12`. The very inference by `cross`
that preserved the agreement with Leo is still available to the
anathema, but its premise is missing on the other side.

Even agreement on the final rule can conceal a loss further back in
the argument. In the four pairs that lose the Word’s human birth,
both sides can also derive the Marian title by `title`.
They share one premise of that rule, `god(word)`. For the other,
[`431`](../../sources/04-ephesus/case.json) and
[`451`](../../sources/05-chalcedon/case.json) infer the Word’s human
birth from the birth and identity of the child, whereas `1994` and
[`553`](../../sources/06-one-nature/case.json) grant it directly.
Since neither route to the birth survives, the title goes with it.
These four losses of the title are the only losses in which both sides
can finish with the same rule.

A proof from shared premises must be available in full to both
witnesses. Conversely, if both can make the same argument, every
direct premise it needs belongs to the intersection. This explains
why a single displayed proof can be enough to show survival if the
other witness grants all its starting premises. If even one is missing,
we still have to ask whether another proof survives.

[Agda’s passion proof](../../agda/KnowledgeOrder.agda#L1030-L1072)
compares grants of whole books for Gregory and Leo. The census
intersects individual signed claims. Even at that finer level the
answer depends on what an editor admits as a premise. With Augustine’s
preceding argument in view, we have an agreement with John that shared
premises cannot sustain. With the count alone, we have yet to establish
the agreement in the first place.

**Reproduction.** The test starts with every direct grant or rule
conclusion, since no other sign can enter closure. Working backwards
through the acyclic rules, it records every possible final step with
the set of direct premises it requires. A grant supplies one way to
finish a branch, but the search also follows every alternative rule
until it reaches grants or exhausts the branch. For every pair, the
conclusions with a route available to both witnesses coincide exactly
with those obtained independently by forward inference from shared grants.

From the repository root the first command prints the one relation
John and Augustine share. The second checks both orders of comparison
offline.

```sh
python3.12 -B dialogue.py --common John1526 Augustine5
python3.12 -B -m unittest tests.test_inquiry_common_ground
```
