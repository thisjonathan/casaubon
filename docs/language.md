# The type system for theological terms

[Research guides](README.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

The same word can name different kinds of things. At Alexandria, one
*hypostasis* could name the essence shared by three persons. If it named
a person instead, the count of one would exclude the count of three.

| Term and study | Phrases in the dialogue | What needs a definition? |
| --- | --- | --- |
| [Hypostasis at Alexandria](studies/02-hypostasis.md) | `one hypostasis`, `three hypostases` | Does *hypostasis* name an essence or a personal subsistence? |
| [Suffering in Cyril and Leo](studies/04-ephesus.md) | `God suffered` | In which nature is suffering attributed to the Word? |
| [Nature at Constantinople II](studies/06-one-nature.md) | `one nature`, `one incarnate nature` | Does “one” describe a union, imply fusion or give a number? |
| [Will at Constantinople III and Cairo](studies/07-wills.md) | `one will`, `two wills` | Are we counting natural faculties or the will of the acting subject? |

These English phrases belong to the [dialogue language](dialogues/README.md).
The studies distinguish them from what survives in a particular witness.

## What does “one nature” mean?

In the [dialogue on Constantinople II](../sources/06-one-nature/dialogue.txt),
two speakers disagree over “one incarnate nature.” Both appeal to the same
denial of fusion. For one speaker, that denial helps explain how Christ
is united. For the other, fusion is precisely what the phrase would
assert. The apparent conflict turns on the missing definition.

A third speaker asks for an exact count. Each row below tests one
proposed meaning against the same two selections of texts.

| Reading | Claim | Chalcedon (`451`) | Constantinople II (`553`) |
| --- | --- | --- | --- |
| Union without fusion or division | `united` | SUPPORTED | SUPPORTED |
| Fusion | `fusion` | OPPOSED | OPPOSED |
| Exactly one nature | `count(natures,one)` | OPPOSED | OPPOSED |

The first row needs three premises in each fragment, namely `union`,
`!fusion` and `!divided`. The second needs only the denial `!fusion` to
explain the opposition. The third depends on a different premise,
`count(natures,two)`. Agreement on all three rows still leaves open
how each author would have understood the disputed phrase.

```sh
python3 -m casaubon.readings 'one nature' 451 553
```

## A type tells us what can fill a place

In the [vocabulary](../casaubon/corpus.py#L12-L50), each name has a
*sort*, the kind of thing it can stand for. A predicate specifies the
sort of each argument. This list covers the seven sorts in the model.

| Predicate | Argument sorts in order | Example |
| --- | --- | --- |
| `count` | Axis, Number | `count(subjects,one)` |
| `suffered` | Person, Nature | `suffered(word,human)` |
| `requires` | Faculty | `requires(intellect)` |
| `represents` | Image, Person | `represents(icon,word)` |
| `permitted` | Cult, Image | `permitted(veneration,icon)` |

The [study of images](studies/08-images.md) gives a useful control.
`icon` can occupy the first place in `represents`. In
`suffered(icon,human)` that place requires a person. The type checker
rejects the question before consulting a text. Replacing `icon` with
`word` makes the question well formed. It still needs evidence.

The limits of this test matter. `count(natures,one)` and
`count(subjects,one)` both have the required sorts. The
[rule for exact counts](../casaubon/corpus.py#L94-L101) excludes a
different number **on the same axis**. The count of two natures therefore
leaves room for one subject. That restriction belongs to the rule.
The sorts alone cannot establish it.

## What a document can settle

In the [Ephesus comparison](studies/04-ephesus.md), “God suffered”
has two well-formed readings. The first attributes suffering to the
Word in his humanity. The second changes the respect to divinity.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

For Cyril the editor records a denial in the second row. The selected
Leo fragment supplies grounds for neither sign. The difference between
denial and silence would disappear if the system treated every unproved
claim as false.

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

The interpreter checks the claim and its signed opposite separately.
Grounds for both yield `BOTH`, as in the [trial objections](studies/11-counterpositions.md).
Grounds for neither yield `OPEN`. Both outcomes presuppose a definite,
well-typed question. `AMBIGUOUS` means a reading is still missing.
`ILL-TYPED` means the proposed formula failed a language check.

The [historical sequence](history.md) follows these distinctions through
the studies. The [Python example](../casaubon/README.md) separates
parsing a phrase from testing it against a document.
