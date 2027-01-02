# The type system for theological terms

[Research guides](README.md) · [Theological glossary](glossary/theology.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

Can someone who speaks of Christ’s “one nature” also affirm that
he has two natures, human and divine? If both phrases give exact
counts of the same thing, the claims contradict each other. But
if “one” describes the union of Christ’s humanity and divinity,
does the speaker still distinguish the two? A speaker might
mean that humanity and divinity have blended beyond distinction.
Casaubon calls this *fusion*.

A **reading** specifies the claim we take the speaker to be
making. If we take “one nature” as a count, we need two places
to record it, one for what we count and one for the number.
If “one” describes how humanity and divinity are united, the
claim has no place for a number. A **type** tells us what can
fill a given place. We have to choose a reading before we know
which places Casaubon should check.

Even if we agree that “one will” gives a number, we may disagree
about what the speaker is counting. A reading can also supply a
qualification when no one is counting. In Casaubon, for example,
both readings of “God suffered” identify the sufferer as the Word,
the Son of God. They differ over whether he suffered in his
humanity or in his divinity.

For each phrase in Casaubon’s [dialogue language](dialogues/README.md),
the last column shows what a reading must specify. The linked
studies distinguish these English phrases from the words
preserved in the sources.

| Term and study | Phrases in the dialogue | What needs a definition? |
| --- | --- | --- |
| [Hypostasis at Alexandria](studies/02-hypostasis.md) | `one hypostasis`, `three hypostases` | Does *hypostasis* name an essence or a personal subsistence? |
| [Suffering in Cyril and Leo](studies/04-ephesus.md) | `God suffered` | In which nature is suffering attributed to the Word? |
| [Nature at Constantinople II](studies/06-one-nature.md) | `one nature`, `one incarnate nature` | Does “one” describe a union, imply fusion or give a number? |
| [Will at Constantinople III and Cairo](studies/07-wills.md) | `one will`, `two wills` | Are we counting natural faculties or the will of the acting subject? |

At Alexandria, for example, those who spoke of “one hypostasis”
meant the divine essence, the nature common to the Father, the
Son, and the Holy Spirit. Those who spoke of “three hypostases”
counted the distinct persons who share it. The bishops report
that each party accepted the other’s explanation.

The distinction between nature and person suggests how someone
might affirm both “one will” and “two wills”. We might count
one personal will belonging to Christ and two faculties of
willing, one for each of his natures. With “one nature” we
first have to decide whether the speaker is counting at all.

## What does “one nature” mean?

In the [dialogue on Constantinople II](../sources/06-one-nature/dialogue.txt),
three imaginary readers put different questions to the same
evidence. When A first asks about “one nature”, Casaubon answers
`AMBIGUOUS` because A has yet to choose a claim to test. Even
the fuller phrase “one incarnate nature” allows three readings.
Choosing one for a question leaves the reader free to reject it.

A takes the phrase to affirm the union of humanity and divinity
without blending the two or dividing Christ into two subjects,
one who acts as God and another who acts as man. B hears in the
same words a claim of fusion. C takes the shorter phrase,
“one nature”, as an exact count.

Could A and B both settle their questions by citing two of the
council’s condemnations, anathemas 7–8? In the local account of
anathema 8, a speaker appeals to “one incarnate nature” to argue
that humanity and divinity form a compound substance. The editors
take 7–8 to rule out fusion, which answers B directly. Even if
we also read them as ruling out division, A still needs an
affirmation of union. Does the council itself affirm the union
here, or does it merely report the formula to reject an inference
drawn from it?

The editors take two premises from anathemas 4–5. On their
reading, the council affirms the union (`union`) and denies
division (`!divided`). Here `!` marks a denial. The denial of
fusion (`!fusion`) in 7–8 both opposes B’s reading and supplies
A’s third premise. Casaubon distinguishes `union`, the first
premise, from `united`, A’s conclusion that the union preserves
the distinction of natures without dividing Christ.

At Chalcedon the editors find all three premises in the final
confession, alongside the count of two natures. We can now ask
the same three questions of each council separately. Where only
the claim follows from the selected passages and rules, Casaubon
answers `SUPPORTED`. Where only its denial follows, the answer
is `OPPOSED`.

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

To say that this subject suffered in the flesh, we again need
two places. This time the first tells us who suffered and the
second in which nature. The word before the parentheses, the
*predicate*, determines what belongs in each place. Where
`count` takes an axis and a number, `suffered` takes a person
and a nature.

In `suffered(word,human)`, for example, the two *arguments* of
the predicate are `word`, which names the Word, and `human`,
which names his human nature. Each name in the
[vocabulary](../casaubon/corpus.py#L12-L50) has a type, also
called a *sort*, such as Person or Nature. The middle column
gives the sorts each predicate requires, in order. These
examples cover all seven sorts.

| Predicate | Argument sorts in order | Example |
| --- | --- | --- |
| `count` | Axis, Number | `count(subjects,one)` |
| `suffered` | Person, Nature | `suffered(word,human)` |
| `requires` | Faculty | `requires(intellect)` |
| `represents` | Image, Person | `represents(icon,word)` |
| `permitted` | Cult, Image | `permitted(veneration,icon)` |

In the [study of images](studies/08-images.md), `represents(icon,word)`
says that an image depicts the Word. If we ask whether the image
suffered in the flesh, `suffered(icon,human)`, we have put an
image where the language requires a person. Casaubon answers
`ILL-TYPED` before looking for evidence.

Both `child` and `word` fit the place reserved for the sufferer,
but that alone cannot tell us whether they name the same person.
Even a count of one subject leaves that subject unnamed. If a
letter tells us that Mary’s child suffered in the flesh, what
entitles us to say that the Word suffered in the flesh?

## What a document can settle

In the [study of Ephesus](studies/04-ephesus.md), the editors
read Cyril’s second letter to Nestorius as saying both that
Mary’s child suffered in the flesh (`suffered(child,human)`)
and that the child is the Word (`sameperson(child,word)`).
Given that identification, the rule `passion` allows us to
replace `child` with `word` while keeping the qualification
*in the flesh* (`human`).

The two readings of “God suffered” vary just that qualification.
Both name the Word as the sufferer, and both `human` and `divine`
fit the second place. We can test each reading against Cyril’s
letter and then, separately, against Leo’s Letter 28 to Flavian.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

How does Leo’s letter support the claim that the Word suffered
in the flesh? The editors read the opening of section V as
attributing crucifixion in the flesh to the Word. By the rule
`cross`, that entails suffering in the flesh. Neither this
inference nor the argument from the child’s identity tells us
whether the Word suffered in the divinity.

For Cyril the editors record a separate denial of suffering in
the divinity. They take Leo’s contrast with divinity only to
locate the crucifixion in Christ’s humanity. On that reading
neither divine suffering nor its denial follows from the selected
passage and rules. Treating an unproved claim as false would turn
Leo’s `OPEN` into apparent agreement with Cyril.

Unlike A’s `AMBIGUOUS` question about “one nature”, the question
that remains `OPEN` for Leo already has a definite meaning. We can
keep that meaning fixed and reconsider Leo’s contrast. If we take
him also to exclude suffering in the divinity, the second row
becomes OPPOSED for both letters.

Casaubon checks separately for the claim and for its denial.
What if we have grounds for both? In the
[trial objections](studies/11-counterpositions.md), for example,
an imaginary objector affirms the very fusion that the editors
take Constantinople II to deny. Pooling the two speakers’ premises
gives `BOTH`. To see who denies fusion, we need their separate
answers.

**Reproduction**

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

The [historical sequence from Nicaea to Cairo](history.md) follows
the disputes over what to count. The [Python example](../casaubon/README.md)
shows how Casaubon turns “one will” into a question before testing
it against a document.
