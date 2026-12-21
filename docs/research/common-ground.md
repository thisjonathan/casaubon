# When does agreement survive intersecting grants first?

[Investigations](README.md) · [Sources for procession](../../sources/13-procession/README.md) · [Executable comparison](../../tests/test_inquiry_common_ground.py)

The Gospel of John names the Father in speaking of the Spirit’s procession.
Augustine, at the close of an argument in *De Trinitate*, counts one
principle. If the count itself names no one, on what grounds do we
say that the two passages agree about procession from the Father?

On the readings adopted here, each passage warrants that conclusion,
yet no proof of it can begin from premises common to both. John and
Augustine form one of **18 pairs** of witnesses whose agreement we
would understate if we began with what they grant in common. The
difficulty lies in recognizing such a pair. A witness who grants
outright what another must infer may also supply every premise of
the other’s inference. One proof on each side establishes agreement.
To show that the agreement is lost when we retain only shared premises,
we must account for every way of proving the claim.

In the [local Latin excerpts](../../sources/catalog.json#L207-L253),
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the relative clause *qui a Patre procedit*. The [mapping](../../sources/13-procession/case.json)
takes this clause as direct warrant for `proceeds(spirit,father)`,
leaving open whether the Father is the sole origin. The words preserved
for [`Augustine5`, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
*relative ad Spiritum Sanctum unum principium*, speak of one principle
in relation to the Spirit. Taken alone, they give us `count(principles,one)`
without naming the persons counted together.

According to the catalog, Augustine’s preceding argument identifies
Father and Son together as the origin. On that reading the editor
admits joint origin as a second premise. From it the rule
[`jointfather`](../../casaubon/corpus.py) derives what John grants directly.
Even for a question that mentions only the Father, then, the answer
depends on how much of Augustine’s argument we admit. We rely here on
the local records, without independent consultation of the linked editions.

## How little evidence produces the difference?

A hypothetical dialogue lets us separate the two contributions of
Augustine’s argument. J takes John’s premises and A takes Augustine’s.
C speaks for their common ground and receives only what both grant
directly. In this instance C receives nothing. All three begin without
books, commitments or choices of reading. The lines marked + supply
the only premises available when each speaker answers the same question.

```text
use none
J + proceeds(spirit,father)
A + count(principles,one)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

J and A answer SUPPORTED, while C answers OPEN. If we withhold joint
origin and leave A with the
[count alone](observations.md#a-family-of-mappings-for-augustine),
A too answers OPEN. On that narrower reading the fragment warrants
neither an affirmation nor a denial of procession from the Father.
What if we keep joint origin and drop the count?

```text
use none
J + proceeds(spirit,father)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

The count proves dispensable. Of the eight subsets of the original
commitments, only the two shown here give SUPPORTED for both J and A
while C answers OPEN. The shorter dialogue reaches the lower bound.
Since every rule requires a premise, J and A each need at least one
grant to answer affirmatively.

Across the collection, ten of the 26 losses of a shared conclusion
require only two premises, counting each premise once per side.
Eight require three and eight require four. If we keep each fragment’s
mapping intact, however, the minimum rises to three grants. Only John
paired with Augustine or with [`1439`, Florence](../../sources/09-florence/case.json)
attains that minimum. How do the losses of individual conclusions
fall among the pairs of witnesses?

## Which pairs lose a sign?

The [pooling study](hidden-bridges.md) found that every affirmation or
denial obtainable by combining whole documents already followed from
one of them alone. The [passion example](../laws/KnowledgeOrder.md)
turns the question around. Where two witnesses can establish the
same claim independently, how much of their agreement survives if
we restrict both to the premises they share?

For each of the 231 unordered pairs of distinct fragments, G and H
stand for the signed claims the two witnesses grant directly, ignoring
citation labels. C now denotes closure, the grants together with
everything that follows under the 61 rules. The ordinary [comparison](../../casaubon/dialogue.py#L484-L489)
allows each witness the full use of its own premises and so gives
C(G) ∩ C(H). Restricting the witnesses to shared premises at the outset
gives C(G ∩ H). Any proof from G ∩ H goes through unchanged on either
side. Intersecting first can therefore cost us a conclusion, but it
can never add one.

Among the 22 fragments, **152 pairs have no signed conclusion in common,
61 share at least one and retain all they share, and 18 lose at least
one sign**. A pair can agree on several claims, so counting each signed
conclusion once per pair gives 244 matches. Of these, 218 survive.
All 26 losses are affirmations (+). Every one of the 85 shared denials
(!) survives. A denial counts as a signed claim in its own right and
leaves open whether the corresponding affirmation is also derivable.

The table groups the matches by the number of witnesses who grant
the conclusion directly. If both do, the conclusion survives because
it is itself a shared premise. John’s case belongs in the middle
row, where one witness grants what the other must infer.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

The middle row comes close to identifying the losses. Two affirmations
there survive, while two in the last row disappear although both
witnesses infer them. All four exceptions concern the Word’s human
suffering.

The losses fall under five claims. Within each group every key on the
left pairs with every key on the right. A pair recurs whenever it
loses more than one claim.

* **Procession from the Father** pairs `381`, `John1526`, `Quicumque`
  with `1439`, `Augustine5`. The two pairs involving `Quicumque`
  also lose **procession from the Son**.
* **Human birth of the Word** pairs `431`, `451` with `1994`, `553`.
  Those four pairs also lose **Theotokos**, as do the same two
  witnesses on the left when paired with `681`, `Gregory101`.
* **Human suffering of the Word** pairs `431` with `Cyril12`,
  `Gregory101`, `Leo28`, `553`, and pairs `Gregory101` with `Leo28`, `553`.

## Can the last step predict survival?

The [proof comparison](../compare/README.md#find-direct-grants-that-another-fragment-derives)
displays one proof per witness for each match in the middle row,
a direct grant on one side and an inference on the other. Whenever
a direct grant is available it takes precedence, even if an inference
would do as well. Counting every such contrast as a loss gives us
exactly the right total. The two counts are **26 each, with only 24
in common**.

In the two cases of survival in the middle row, the displayed proofs
look much like those of John and Augustine.
[`Cyril12`, Anathema 12](../../sources/04-ephesus/README.md#god-suffered)
grants that the Word suffered in his humanity, whereas `Leo28` and `553`
each infer his suffering from his crucifixion in the flesh. What the
display leaves out on Cyril’s side is that the anathema also grants
the crucifixion. When we restrict Cyril to what he shares with either
witness, he loses the direct warrant for suffering but retains the
very premise from which the other witness infers it by `cross`.

The two losses the comparison misses come into view when we put
Cyril’s second letter, `431`, in place of `Cyril12`. Now both sides
infer suffering. While `Leo28` and `553` still proceed from crucifixion,
the letter identifies the child who suffered with the Word and so
attributes human suffering to the Word by `passion`. Neither inference
goes through on the shared premises.

Among all the losses, only **three** admit distinct final rules on the
two sides, even when we consider every proof. Here a direct grant
does not count as a rule. The third case pairs `431` with `Cyril12`.
The anathema still permits the inference by `cross` that preserved
its agreement with Leo, but Cyril’s letter lacks the premise of
crucifixion.

Even where both witnesses can finish with the same rule, the argument
may fail further back. In the four pairs that lose the Word’s human
birth, both sides can also derive the Marian title by `title`. They
share one premise of that rule, `god(word)`. The other is the very
claim about birth that the pair loses.
[`431`](../../sources/04-ephesus/case.json) and
[`451`](../../sources/05-chalcedon/case.json) infer the Word’s human
birth from the birth and identity of the child, whereas `1994` and
[`553`](../../sources/06-one-nature/case.json) grant it directly.
Since neither route to the birth survives, the title goes with it.
These four losses of the title are the only losses in which both
sides can finish with the same rule.

For agreement to survive, the witnesses need only have one proof
available to both. Every proof from the intersection meets that
condition. Conversely, if both witnesses grant all the starting
premises of a proof, it goes through on the intersection however
different the displayed proofs may be. We can therefore establish
survival from a single displayed proof by finding all its starting
premises among the other witness’s grants. If even one is missing,
we have ruled out only that proof.

[Agda’s passion proof](../../agda/KnowledgeOrder.agda#L1030-L1072)
compares grants of whole books for Gregory and Leo. Our census
intersects individual signed claims. Even at that finer level the
answer turns on what an editor admits as a premise. If we follow
the catalog back into Augustine’s preceding argument, we find an
agreement with John that shared premises cannot sustain. If we stop
at the count of one principle, we have yet to establish that the
two passages agree about procession from the Father.

**Reproduction.** The test starts with every direct grant or rule
conclusion, since no other sign can enter closure. Working backwards
through the acyclic rules, it records each possible final step together
with each set of direct premises that can support it. Even where a
grant finishes a branch, the search follows every alternative rule
until it reaches grants or exhausts the branch. For every pair, the
conclusions with a route available to both witnesses coincide exactly
with those obtained independently by forward inference from shared grants.

From the repository root, the first command prints the one relation
John and Augustine share. The second checks both orders of comparison
offline.

```sh
python3.12 -B dialogue.py --common John1526 Augustine5
python3.12 -B -m unittest tests.test_inquiry_common_ground
```
