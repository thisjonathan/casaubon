# The type system for theological terms

[Research guides](README.md) · [Theological glossary](glossary/theology.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

Can someone who speaks of Christ’s “one nature” also affirm that
he has two natures, human and divine? If both phrases give exact
counts of the same thing, the claims contradict each other. But
if “one” describes the union of Christ’s humanity and divinity,
we still need to ask whether the speaker thinks we can distinguish
the two.

To test either **reading** against a passage, we need to say what
we think the speaker is claiming. Even when we are sure the speaker
means to count, we may disagree about what to count. The English
phrases below belong to Casaubon’s [dialogue language](dialogues/README.md).
The linked studies distinguish them from the words preserved in
each source.

| Term and study | Phrases in the dialogue | What needs a definition? |
| --- | --- | --- |
| [Hypostasis at Alexandria](studies/02-hypostasis.md) | `one hypostasis`, `three hypostases` | Does *hypostasis* name an essence or a personal subsistence? |
| [Suffering in Cyril and Leo](studies/04-ephesus.md) | `God suffered` | In which nature is suffering attributed to the Word? |
| [Nature at Constantinople II](studies/06-one-nature.md) | `one nature`, `one incarnate nature` | Does “one” describe a union, imply fusion or give a number? |
| [Will at Constantinople III and Cairo](studies/07-wills.md) | `one will`, `two wills` | Are we counting natural faculties or the will of the acting subject? |

In the account of the meeting at Alexandria, each party accepted
the other’s explanation of *hypostasis*. Those who said “one”
meant the divine essence, while those who said “three” counted
the persons who share it. Whether “one will” excludes “two wills”
likewise depends on what each speaker counts. With “one nature”
we first have to decide whether the speaker is counting at all.

## What does “one nature” mean?

In the [dialogue on Constantinople II](../sources/06-one-nature/dialogue.txt),
three readers put different questions to the same evidence.
When A first asks about “one nature”, Casaubon answers
`AMBIGUOUS`. Even the fuller phrase “one incarnate nature”
allows three readings. Each reader can choose which claim to
test without committing to it.

A takes the phrase to affirm the union of humanity and divinity
without blending the two or dividing Christ into two subjects,
one who acts as God and another who acts as man. B hears in the
same words a claim that humanity and divinity have blended beyond
distinction. Casaubon calls this *fusion*. C takes the shorter
phrase, “one nature”, as an exact count.

Could A and B both settle their questions by citing anathemas
7–8? The editors take these passages to rule out fusion, which
answers B directly. Even if we also read them as ruling out
division, A still needs an affirmation of union. Does the council
itself affirm the union here, or does it merely report the formula
“one incarnate nature” to reject an inference drawn from it?

The editors look to anathemas 4–5 for the affirmation of union
(`union`) and the denial of division (`!divided`). Here `!` marks
a denial. The denial in 7–8 (`!fusion`) both opposes B’s reading
(`fusion`) and completes A’s argument. The distinction between
`union` and `united` matters here. The first names a single
premise, while A’s conclusion, `united`, requires all three.

At Chalcedon the editors find all three premises in the final
confession, alongside the count of two natures. Each column
below tests the same three readings against the selected passages
of one council alone.

| Reading | Claim | Chalcedon (`451`) | Constantinople II (`553`) |
| --- | --- | --- | --- |
| Union without fusion or division | `united` | SUPPORTED | SUPPORTED |
| Fusion | `fusion` | OPPOSED | OPPOSED |
| Exactly one nature | `count(natures,one)` | OPPOSED | OPPOSED |

B and C both get OPPOSED, but only C’s answer turns on the
numeral. The editors take anathemas 7–8, like Chalcedon’s final
confession, to count two distinguishable natures
(`count(natures,two)`). C could accept all three premises of A’s
argument and still have to explain how the same natures could
number exactly one (`count(natures,one)`). A can accept the count
of two because A uses *one* to describe how the two are united.
Which sense a historical speaker intended remains a question
for the texts.

**Reproduction**

```sh
python3 -m casaubon.readings 'one nature' 451 553
```

## A type tells us what can fill a place

Suppose we keep C’s number but use it to say that there is one
subject who acts as God and as man. To write that claim we change
only the first place in `count(natures,one)`, giving
`count(subjects,one)`. The first place names what we count, or
the *axis*, and the second gives the number. The
[rule for exact counts](../casaubon/corpus.py#L94-L101) excludes
a different number only **on the same axis**. A count of natures
alone leaves the number of subjects undecided.

To say that this subject suffered in the flesh, we need two places
again. This time the first tells us who suffered and the second
in which nature. We can tell what belongs in each place by looking
at the word before the parentheses, called the *predicate*. Where
`count` takes an axis and a number, `suffered` takes a person and
a nature.

Each name in the
[vocabulary](../casaubon/corpus.py#L12-L50) has a type, or *sort*,
such as Person or Image. The middle column gives the sorts each
predicate requires, in order. These examples cover all seven sorts.

| Predicate | Argument sorts in order | Example |
| --- | --- | --- |
| `count` | Axis, Number | `count(subjects,one)` |
| `suffered` | Person, Nature | `suffered(word,human)` |
| `requires` | Faculty | `requires(intellect)` |
| `represents` | Image, Person | `represents(icon,word)` |
| `permitted` | Cult, Image | `permitted(veneration,icon)` |

In the [study of images](studies/08-images.md), `represents(icon,word)`
says that an image depicts the Word, the Son of God. If we ask
whether the image suffered in the flesh, `suffered(icon,human)`,
we have put an image where the language requires a person.
Casaubon answers `ILL-TYPED` before looking for evidence.

Both `child` and `word` fit the place reserved for the sufferer,
but that alone cannot tell us whether they name the same person.
Even a count of one subject leaves that subject unnamed. If a
letter tells us that Mary’s child suffered in the flesh, what
entitles us to say that the Word suffered in the flesh?

## What a document can settle

In the [study of Ephesus](studies/04-ephesus.md) the editors take
both premises from Cyril’s second letter. Because Mary’s child is
the Word (`sameperson(child,word)`), the rule `passion` allows us
to replace `child` with `word` in `suffered(child,human)`. The
qualification *in the flesh* (`human`) stays the same.

The two readings of “God suffered” vary just that qualification.
Both name the Word as the sufferer, and both `human` and `divine`
fit the second place. We can test each reading against Cyril’s
letter and then, separately, against Leo’s Letter 28 to Flavian.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

The editors read Leo as attributing crucifixion in the flesh to
the Word. By the rule `cross`, that entails suffering in the flesh.
Neither argument tells us whether the Word suffered in the divinity.

For Cyril the editors record a separate denial. They take Leo’s
contrast with divinity only to locate the crucifixion in Christ’s
humanity. On that reading neither divine suffering nor its denial
follows from the selected passage and rules. Treating an unproved
claim as false would turn Leo’s `OPEN` into apparent agreement
with Cyril.

Unlike A’s `AMBIGUOUS` question about “one nature”, the question
that remains `OPEN` for Leo already has a definite meaning. We can
keep that meaning fixed and reconsider Leo’s contrast. If we take
him also to exclude suffering in the divinity, the second row
becomes OPPOSED for both letters.

The same two checks that yield `OPEN` when neither the claim
nor its denial follows can also yield `BOTH`. In the
[trial objections](studies/11-counterpositions.md), pooling the
speakers’ premises can supply grounds for each side of a dispute.

**Reproduction**

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

The [historical sequence from Nicaea to Cairo](history.md) follows
the disputes over what to count. The [Python example](../casaubon/README.md)
shows how Casaubon turns “one will” into a question before testing
it against a document.
