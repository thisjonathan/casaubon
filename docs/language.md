# The type system for theological terms

[Research guides](README.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

At Alexandria, how could those who spoke of one *hypostasis* accept
the confession of three? Had both parties counted persons, one would
have excluded three. But those who spoke of one meant the essence
shared by the three persons. Once each party explained what it counted,
each could accept the other’s answer.

A count can take us only so far. In the reading of Cyril’s letter
considered here, how do we get from the suffering of Mary’s child
to the suffering of the Word? Counting one subject still leaves us
to identify him. Once Cyril identifies the child with the Word, we
can change the name of the sufferer while keeping the qualification
*in the flesh*. Nothing in that identification warrants saying that
the Word suffered in his divinity.

At Alexandria the same word serves for two different counts. In Cyril
two names designate the same person, yet what we can predicate of him
depends on the respect in which we speak.

| Term and study | Phrases in the dialogue | What needs a definition? |
| --- | --- | --- |
| [Hypostasis at Alexandria](studies/02-hypostasis.md) | `one hypostasis`, `three hypostases` | Does *hypostasis* name an essence or a personal subsistence? |
| [Suffering in Cyril and Leo](studies/04-ephesus.md) | `God suffered` | In which nature is suffering attributed to the Word? |
| [Nature at Constantinople II](studies/06-one-nature.md) | `one nature`, `one incarnate nature` | Does “one” describe a union, imply fusion or give a number? |
| [Will at Constantinople III and Cairo](studies/07-wills.md) | `one will`, `two wills` | Are we counting natural faculties or the will of the acting subject? |

These English phrases belong to the [dialogue language](dialogues/README.md).
The studies distinguish them from what survives in each witness.
The question about will resembles the Alexandrian one. Before we
compare one will with two, we need to know what each speaker counts.
With nature the difficulty begins a step earlier. Is the speaker
counting at all?

## What does “one nature” mean?

In the [dialogue on Constantinople II](../sources/06-one-nature/dialogue.txt),
two speakers appeal to the same denial of fusion and disagree over
“one incarnate nature.” For the first, the phrase describes how Christ
is united. To exclude fusion is part of what this speaker means by
union. For the second, the phrase asserts precisely the fusion that
the council excludes.

A third speaker takes the phrase as an exact count. On this reading the
decisive evidence would be a statement of how many natures there are.
The distinction is particularly clear in the final confession at
Chalcedon, where the number of natures and the qualifications on their
union appear side by side. Each column tests the three readings
against one council’s selected passages independently.

| Reading | Claim | Chalcedon (`451`) | Constantinople II (`553`) |
| --- | --- | --- | --- |
| Union without fusion or division | `united` | SUPPORTED | SUPPORTED |
| Fusion | `fusion` | OPPOSED | OPPOSED |
| Exactly one nature | `count(natures,one)` | OPPOSED | OPPOSED |

Why do the last two rows both read OPPOSED?
The denial of fusion (`!fusion`) answers the second speaker directly.
It also helps the first speaker, who needs all three premises
`union`, `!fusion` and `!divided` to establish `united`. The third
speaker could concede all three and still face an objection. Each
fragment counts two natures (`count(natures,two)`), which rules out
exactly one.

The same fragments that support the first reading thus exclude the
numerical reading. Agreement across the columns tells us what follows
on each interpretation while leaving open how each author would have
understood the phrase.

**Reproduction**

```sh
python3 -m casaubon.readings 'one nature' 451 553
```

## A type tells us what can fill a place

How does the language keep the questions apart? In `count(natures,one)`
the first place tells us what we are counting. In `suffered(word,human)`
it tells us who suffered. Each name in the
[vocabulary](../casaubon/corpus.py#L12-L50) has a *sort*, the kind of
thing it can stand for. A predicate specifies the sort it requires in
each place. These examples cover all seven sorts.

| Predicate | Argument sorts in order | Example |
| --- | --- | --- |
| `count` | Axis, Number | `count(subjects,one)` |
| `suffered` | Person, Nature | `suffered(word,human)` |
| `requires` | Faculty | `requires(intellect)` |
| `represents` | Image, Person | `represents(icon,word)` |
| `permitted` | Cult, Image | `permitted(veneration,icon)` |

In the [study of images](studies/08-images.md), `icon` fits the first
place in `represents` because it names an image. If we ask
`suffered(icon,human)`, the type checker rejects the question before
consulting a text, since the sufferer must be a person. Substituting
`word` for `icon` gives us a question a text could answer.

Both `count(natures,one)` and `count(subjects,one)` put an axis first
and a number second. Why then does a count of two natures exclude
only the former? The [rule for exact counts](../casaubon/corpus.py#L94-L101)
excludes a different number **on the same axis**. That restriction
leaves room for one subject. The sorts alone cannot establish it.

They also leave the question of identity unsettled. The names for
Mary’s child and for the Word both fit the first place in `suffered`.
To carry the child’s suffering over to the Word on grounds of identity,
we need evidence that the two names designate the same person.

## What a document can settle

In the [Ephesus comparison](studies/04-ephesus.md), both readings of
“God suffered” name the Word as the sufferer. What varies is the
respect in which suffering is attributed to him. The question is
equally well formed whether we ask about his humanity or his divinity.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

The first row gives the same answer twice, but only Cyril’s argument
needs the identity of the child and the Word. In the reading of his
second letter, the child suffered in the flesh. The identification
of the child with the Word (`sameperson(child,word)`) allows the rule
`passion` to attribute that suffering to the Word in the same respect.
In the reading of Leo’s letter, the Word is already the subject of
the crucifixion in the flesh. The rule `cross` takes us from
crucifixion to suffering.

Neither inference changes the respect from human to divine. Where,
then, does the opposition in the second row come from? For Cyril the
editor records a separate denial of suffering in the divinity. In Leo
the editor takes the contrast with divinity to specify the human
respect of the crucifixion. Reading the contrast as a denial too
would bring the two columns into agreement. On the narrower reading
adopted here, neither the claim nor its denial follows from the
selected Leo fragment.

**Reproduction**

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

The interpreter looks for grounds for the claim and for its signed
opposite separately. If both have grounds, as in the
[trial objections](studies/11-counterpositions.md), the answer is
`BOTH`. If neither does, the answer is `OPEN`. Treating every unproved
claim as false would erase the difference between Leo’s silence on
this reading and the denial recorded for Cyril.

An open question is already a definite, well-typed question.
`AMBIGUOUS` means we still lack a reading of the phrase, while
`ILL-TYPED` means the proposed formula failed a language check.
The [historical sequence](history.md) follows these distinctions through
the studies. The [Python example](../casaubon/README.md) separates
parsing a phrase from testing it against a document.

At Alexandria the speakers themselves explain what they count. Where
a passage admits rival readings, the type system lets us trace what
turns on the choice. The case for choosing between them still rests
on the words of the passage.
