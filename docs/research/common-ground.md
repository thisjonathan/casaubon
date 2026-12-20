# When does agreement survive intersecting grants first?

[Investigations](README.md) · [Sources for procession](../../sources/13-procession/README.md) · [Executable comparison](../../tests/test_inquiry_common_ground.py)

John and Augustine both support procession from the Father. Could a
reader prove it using only premises the two fragments have in common?

In the [local Latin excerpts](../../sources/catalog.json#L207-L253),
[`John1526`, Nova Vulgata, 15:26](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
has *qui a Patre procedit*. The [mapping](../../sources/13-procession/case.json)
takes this relative clause to grant `proceeds(spirit,father)`, leaving
exclusivity open. [`Augustine5`, De Trinitate V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
has *relative ad Spiritum Sanctum unum principium*. The count gives
`count(principles,one)`. Taking Father and Son together as the origin
depends on the catalog’s account of the surrounding argument. That
second grant alone lets [`jointfather`](../../casaubon/corpus.py)
derive John’s relation. The linked editions were not consulted.

## How little evidence produces the difference?

This hypothetical dialogue copies the two mappings into local grants.
There are no initial books, commitments or reading choices. C receives
the intersection, here empty. The last three answers are SUPPORTED,
SUPPORTED and OPEN.

```text
use none
J + proceeds(spirit,father)
A + count(principles,one)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

The [count alone](observations.md#a-family-of-mappings-for-augustine)
leaves A’s question OPEN within this fragment. Removing the count
instead preserves all three answers.

```text
use none
J + proceeds(spirit,father)
A + jointorigin(spirit,father,word)
J ? proceeds(spirit,father)
A ? proceeds(spirit,father)
C ? proceeds(spirit,father)
```

Of all eight subsets of the original commitments, only these two work.
Two grants are a global minimum when counted once per side. Every rule
has a premise, so neither side can start empty. Across all losses, the
minimum total number of direct premises is two in ten instances, three
in eight and four in eight. Keeping mappings intact raises the minimum
to three grants. Only John paired with Augustine or with
[`1439`, Florence](../../sources/09-florence/case.json) attains it.

## Which pairs lose a sign?

The [pooling study](hidden-bridges.md) asks whether combining documents
creates new conclusions. The [passion example](../laws/KnowledgeOrder.md)
shows how an agreement can lack shared premises. How often does this
happen across the collection, and can the last proof step diagnose it?

For each of the 231 unordered pairs of distinct keys, let G and H be
their direct signed claims, ignoring citation labels. With C denoting
closure under all 61 rules, [comparison](../../casaubon/dialogue.py#L484-L489)
gives C(G) ∩ C(H). A sign survives if it belongs to C(G ∩ H).
Every proof from shared grants works on either side by using the same
leaves and rule applications. Thus only losses are possible.

Of 22 fragments taken in pairs, **152 pairs share nothing, 61 retain
all their nonempty agreement and 18 lose at least one sign**. Of 244
matches counted once per pair and sign, 218 survive. All 85 signed
denials survive. A denial is evidence in the language, distinct from
a proof that the affirmation cannot be derived.

| Direct sides | Kept + | Kept ! | Lost + | Lost ! |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 123 | 24 | 0 | 0 |
| 1 | 2 | 0 | 24 | 0 |
| 0 | 8 | 61 | 2 | 0 |

These are all exceptions to equality. Each group on the left pairs
with every key on the right. A pair can occur under several signs.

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
selects exactly the middle row. It finds as many direct versus inferred
matches as there are losses, **26 each, with only 24 in common**.
[`Cyril12`, Anathema 12](../../sources/04-ephesus/README.md#god-suffered)
grants suffering directly, yet also shares crucifixion with both
`Leo28` and `553`. The rule `cross` recovers suffering in both pairs.
Conversely, `431` uses `passion` where `Leo28` and `553` use `cross`.
Those two losses require no direct grant of suffering on either side.
Could competing rules explain every loss? Only **three** admit distinct
final rules on the two sides, counting all alternatives and excluding
direct grants as rules. The third is `431` with `Cyril12`, whose
unused `cross` proof also competes with `passion`.

Even agreement on a possible final rule can fail. In all four birth
pairs both sides can use `title` with `god(word)`. But
[`431`](../../sources/04-ephesus/case.json) and
[`451`](../../sources/05-chalcedon/case.json) need the child’s birth
and identity to infer the Word’s birth. `1994` and
[`553`](../../sources/06-one-nature/case.json) grant the latter directly.
The shared premises supply neither route to that input. These are
the only four losses with a common possible last step.

The test searches backwards from every grant or rule conclusion,
retaining each final step and set of direct leaves, even where a
direct proof was displayed. It combines all premise alternatives down
the acyclic rules and stops at grants or exhausted branches. No other
sign can enter closure. A route available on both sides predicts
survival exactly in the forward check. This finite result concerns
the registered mappings. [Agda’s passion proof](../../agda/KnowledgeOrder.agda#L563-L601)
compares book grants for Gregory and Leo. It does not certify this
census of claim intersections or decide the reading of Augustine.

From the repository root, the first command prints the one shared
relation. The second checks both orders offline.

```sh
python3.12 -B dialogue.py --common John1526 Augustine5
python3.12 -B -m unittest tests.test_inquiry_common_ground
```
