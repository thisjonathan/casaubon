# When does agreement survive intersecting grants first?

[Investigations](README.md) · [Sources for procession](../../sources/13-procession/README.md) · [Executable comparison](../../tests/test_inquiry_common_ground.py)

The Gospel of John and Augustine’s *De Trinitate* both support the
claim that the Spirit proceeds from the Father, yet the two fragments
share no premise from which we could derive it. This is one of 18 pairs
of witnesses in the collection whose agreement would be understated
if we began by asking which premises they have in common. The example
is especially instructive because the agreement turns on how much of
Augustine’s surrounding argument an editor admits.

In the [local Latin excerpts](../../sources/catalog.json#L207-L253),
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the relative clause *qui a Patre procedit*. The [mapping](../../sources/13-procession/case.json)
takes this as a direct warrant for `proceeds(spirit,father)`, leaving
open whether the Father is the sole origin. The words preserved for
[`Augustine5`, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
*relative ad Spiritum Sanctum unum principium*, speak of one principle
in relation to the Spirit. Taken by themselves, they give us a number,
`count(principles,one)`, without identifying the persons counted together.

It is the catalog’s account of the preceding argument that leads the
editor to identify Father and Son together as the origin. From this
second premise the rule [`jointfather`](../../casaubon/corpus.py) derives
the relation that John supplies directly. The comparison rests on the
local records, without independent consultation of the linked editions.

## How little evidence produces the difference?

To isolate the source of the agreement, the following hypothetical
dialogue assigns John’s premises to J and Augustine’s to A. A third
speaker, C, receives only what the two have in common, which here
amounts to an empty set. All three begin without books, commitments
or choices of reading. J and A each answer SUPPORTED, whereas C
answers OPEN.

```text
use none
J + proceeds(spirit,father)
A + count(principles,one)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

Removing the numerical premise leaves all three answers unchanged, as
the shorter dialogue illustrates. Removing the premise of joint origin
instead would leave A with the [count alone](observations.md#a-family-of-mappings-for-augustine),
and the question of procession from the Father would remain OPEN for A.

```text
use none
J + proceeds(spirit,father)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

Only these two assignments among the eight subsets of the original
commitments reproduce the disagreement between the individual answers
and C’s answer. The shorter one also attains a lower bound. Since every
rule needs a premise, neither J nor A could have reached an affirmative
answer from an empty set of grants.

How economical is this example compared with the others? Counting
premises once per side, we can reproduce ten of the 26 lost conclusions
with just two premises, eight with three and eight with four. If we
keep the mappings intact, even the smallest example needs three grants.
Only John paired with Augustine or with [`1439`, Florence](../../sources/09-florence/case.json)
attains that minimum.

## Which pairs lose a sign?

The [pooling study](hidden-bridges.md) found that combining whole
documents never produced an affirmation or denial that none of them
could establish separately. Taking common ground raises the converse
difficulty illustrated by the [passion example](../laws/KnowledgeOrder.md).
How much of what two witnesses can establish separately remains provable
once we admit only premises that both supply?

For each of the 231 unordered pairs of distinct fragments, let G and H
denote their direct signed claims, ignoring citation labels, and let C
denote closure under all 61 rules. The ordinary [comparison](../../casaubon/dialogue.py#L484-L489)
returns C(G) ∩ C(H), whereas starting with shared grants gives C(G ∩ H).
Any proof using only shared grants is available to each witness, with
the same leaves and rule applications, so intersecting first can only
reduce the set of conclusions.

Among the 22 fragments, **152 pairs share nothing, 61 retain
all their nonempty agreement and 18 lose at least one sign**. Counting
each shared conclusion once per pair gives 244 matches, of which 218
survive. All 26 losses concern affirmations. Each of the 85 shared
denials survives, where a denial is itself a signed claim and says
nothing about the impossibility of deriving the corresponding affirmation.

The table groups these matches according to how many of the two
witnesses supply the conclusion directly. The middle row accounts for
nearly all the losses, but two exceptions in that row and two in the
last are crucial to understanding why a conclusion survives.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

Five claims account for every exception to equality. Within each group
below, every key on the left pairs with every key on the right. Since
a pair can lose more than one claim, the same witnesses sometimes recur.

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
identifies exactly the middle row of the table. At first sight it
seems to explain the losses perfectly. There are as many matches between
a direct and an inferred claim as there are losses, **26 each, with
only 24 in common**. The discrepancies show why the proof a reader
happens to see can be misleading.

Consider the claim that the Word suffered in his humanity.
[`Cyril12`, Anathema 12](../../sources/04-ephesus/README.md#god-suffered)
gives it directly, whereas `Leo28` and `553` infer it from crucifixion.
Yet Cyril also supplies crucifixion. Both pairs therefore retain a
proof through `cross` even though the direct grant makes it unnecessary
in Cyril’s own argument. In the two losses that the comparison misses,
`431` reaches suffering through `passion` while `Leo28` and `553` use
`cross`. Neither side needs a direct grant of suffering. Across all the
losses, only **three** admit distinct final rules when we consider every
proof and exclude direct grants from the count of rules. The third is
`431` paired with `Cyril12`, whose unused `cross` proof also competes
with `passion`.

Agreement on the final rule is equally inconclusive. In the four pairs
that lose the Word’s human birth, both witnesses can derive the Marian
title by applying `title` with `god(word)`. Their routes to the other
premise diverge. [`431`](../../sources/04-ephesus/case.json) and
[`451`](../../sources/05-chalcedon/case.json) infer the Word’s birth
from the birth and identity of the child, whereas `1994` and
[`553`](../../sources/06-one-nature/case.json) grant it directly.
The shared premises sustain neither route, so the title disappears as
well. These four losses of the title are the only cases in which both
sides can finish with the same rule.

What matters, then, is whether a complete route to the conclusion
remains available to both witnesses. The test searches backwards from
each grant or rule conclusion, retaining every possible final step and
its set of direct premises. It follows all alternatives through the
acyclic rules until it reaches a grant or exhausts a branch. No other
sign can enter closure. For these mappings, the existence of a common
route predicts survival exactly in the independent forward calculation.

[Agda’s passion proof](../../agda/KnowledgeOrder.agda#L1030-L1072) compares
book grants for Gregory and Leo. The census above concerns intersections
of individual claims, and its interpretation still depends on editorial
judgments such as the decision to include Augustine’s surrounding argument.

From the repository root the first command prints the one relation that
John and Augustine share. The second checks both orders of comparison
offline.

```sh
python3.12 -B dialogue.py --common John1526 Augustine5
python3.12 -B -m unittest tests.test_inquiry_common_ground
```
