# The type system for theological terms

[Research guides](README.md) · [Theological glossary](glossary/theology.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

At Alexandria, how could those who spoke of one *hypostasis* accept
the confession of three? Had both parties been counting persons,
one would have excluded three. But those who spoke of three counted
personal subsistences, while those who spoke of one meant the
essence the three persons share. Once each party explained its use
of *hypostasis*, each could accept the other’s confession.

In Cyril’s second letter a count of one subject still leaves us
to say who he is. If Mary’s child suffered *in the flesh*, on what
grounds can we say that the Word suffered in the flesh? On the
reading adopted here, Cyril identifies the child with the Word.
That identification allows us to change the name of the sufferer
while keeping the qualification.

To say that the Word suffered in his divinity would be to change
the respect in which we predicate suffering of him. Nothing in the
identity of the child and the Word warrants that further step.

| Term and study | Phrases in the dialogue | What needs a definition? |
| --- | --- | --- |
| [Hypostasis at Alexandria](studies/02-hypostasis.md) | `one hypostasis`, `three hypostases` | Does *hypostasis* name an essence or a personal subsistence? |
| [Suffering in Cyril and Leo](studies/04-ephesus.md) | `God suffered` | In which nature is suffering attributed to the Word? |
| [Nature at Constantinople II](studies/06-one-nature.md) | `one nature`, `one incarnate nature` | Does “one” describe a union, imply fusion or give a number? |
| [Will at Constantinople III and Cairo](studies/07-wills.md) | `one will`, `two wills` | Are we counting natural faculties or the will of the acting subject? |

These English phrases belong to the [dialogue language](dialogues/README.md).
The studies distinguish them from the words preserved in each witness.
The dispute over will recalls Alexandria. Whether one will excludes
two depends on what each speaker counts. With nature the difficulty
begins a step earlier. Is the speaker counting at all?

## What does “one nature” mean?

In the [dialogue on Constantinople II](../sources/06-one-nature/dialogue.txt),
A and B appeal to the same denial of fusion yet disagree over
“one incarnate nature.” For A, the phrase describes a union
of Christ’s natures that excludes fusion and division. B takes it
to assert the very fusion the council excludes.

C asks about the shorter form, *one nature*. The dialogue allows
the same three readings for both forms, and C chooses the numerical
one. On that reading, what matters is how many natures the council
acknowledges. Chalcedon’s final confession sets the count of two
alongside the qualifications on the union. The table tests each
reading against the selected passages of Chalcedon and
Constantinople II separately.

| Reading | Claim | Chalcedon (`451`) | Constantinople II (`553`) |
| --- | --- | --- | --- |
| Union without fusion or division | `united` | SUPPORTED | SUPPORTED |
| Fusion | `fusion` | OPPOSED | OPPOSED |
| Exactly one nature | `count(natures,one)` | OPPOSED | OPPOSED |

The two OPPOSED entries in each column have different grounds.
The denial of fusion (`!fusion`) answers B directly. For A the same
denial is indispensable. Only with all three premises, `union`,
`!fusion` and `!divided`, can A establish `united`.

C could concede all three premises. The objection to C’s reading
comes from the count of two natures (`count(natures,two)`), which
rules out exactly one. Each fragment can thus support A’s reading
while excluding C’s. Even this close agreement between the columns
leaves open how each author would have understood the phrase.

**Reproduction**

```sh
python3 -m casaubon.readings 'one nature' 451 553
```

## A type tells us what can fill a place

The first place in `count(natures,one)` tells us what we are
counting. In `suffered(word,human)` the same position tells us who
suffered. How does the language keep these questions apart?

Each name in the [vocabulary](../casaubon/corpus.py#L12-L50) has a
*sort*, the kind of thing it can stand for. A predicate specifies
which sort belongs in each place. The examples below illustrate
all seven sorts.

| Predicate | Argument sorts in order | Example |
| --- | --- | --- |
| `count` | Axis, Number | `count(subjects,one)` |
| `suffered` | Person, Nature | `suffered(word,human)` |
| `requires` | Faculty | `requires(intellect)` |
| `represents` | Image, Person | `represents(icon,word)` |
| `permitted` | Cult, Image | `permitted(veneration,icon)` |

In the [study of images](studies/08-images.md), `icon` fits the first
place in `represents` because it names an image. In
`suffered(icon,human)` the same name occupies a place reserved for
a person, so the type checker rejects the question before consulting
a text. With `word` in place of `icon` we have a question a text
could answer.

Why, though, does a count of two natures exclude one nature and
leave room for one subject? Both `count(natures,one)` and
`count(subjects,one)` take an axis followed by a number. The sorts
are the same, but the [rule for exact counts](../casaubon/corpus.py#L94-L101)
excludes a different number only **on the same axis**. The count
of natures alone leaves the count of subjects undecided.

A sort alone cannot settle identity either. The names for Mary’s
child and for the Word both fit the first place in `suffered`.
Cyril’s argument requires evidence that the two names designate
the same person.

## What a document can settle

In the [Ephesus comparison](studies/04-ephesus.md), both readings of
“God suffered” name the Word as the sufferer. The second place in
the formula specifies the respect in which we ask about his
suffering. Whether we ask about his humanity or his divinity,
the question is well formed.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

Only one of the two SUPPORTED answers in the first row depends on
identifying Mary’s child with the Word. In our reading of Cyril’s
second letter, we begin with the child’s suffering in the flesh.
Given `sameperson(child,word)`, the rule `passion` lets us attribute
that suffering to the Word in the same respect. In the reading of
Leo’s letter, the Word is already the subject of the crucifixion
in the flesh, so the rule `cross` takes us straight from crucifixion
to suffering.

Neither inference tells us whether the Word suffered in his divinity.
Why, then, does Cyril’s column read OPPOSED? The editor records a
separate denial of divine suffering in Cyril’s letter. In Leo’s
letter the editor takes the contrast with divinity only to specify
the human respect of the crucifixion. If the contrast also amounted
to a denial, the columns would agree in the second row as well.
On the narrower reading adopted here, neither the claim nor its
denial follows from the selected Leo fragment.

**Reproduction**

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

Treating every unproved claim as false would erase the difference
between Leo’s silence on this reading and the denial recorded for
Cyril. The interpreter therefore checks the claim and its
signed opposite separately. When neither follows from
the selected passages and rules, the answer is `OPEN`. When both
follow, as in the [trial objections](studies/11-counterpositions.md),
the answer is `BOTH`.

An open question is already a definite, well-typed question.
An `AMBIGUOUS` phrase still needs a reading, while an `ILL-TYPED`
formula has failed a language check. The [historical sequence](history.md)
follows these distinctions through the studies, and the
[Python example](../casaubon/README.md) shows how parsing a phrase
differs from testing it against a document.

At Alexandria the speakers themselves explain what they count.
Where a passage leaves us to choose between readings, as Leo’s
contrast does here, the type system lets us see what turns on
the choice. The case for preferring one reading still rests on
the words of the passage.
