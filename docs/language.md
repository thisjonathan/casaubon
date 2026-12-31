# The type system for theological terms

[Research guides](README.md) · [Theological glossary](glossary/theology.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

Can someone who speaks of Christ’s “one nature” also affirm that
he has two natures, human and divine? If “one” gives an exact count,
the two claims contradict each other. But if “one” describes the
union of Christ’s humanity and divinity, we still need to ask
whether the speaker thinks we can distinguish the two.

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

At Alexandria the speakers themselves explained how they could
accept each other’s answers. Those who spoke of one *hypostasis*
meant the divine essence, while those who spoke of three counted
the persons who share it. Whether “one will” excludes “two wills”
likewise depends on what each speaker counts. With “one nature”
we first have to decide whether the speaker is counting at all.

## What does “one nature” mean?

In the [dialogue on Constantinople II](../sources/06-one-nature/dialogue.txt),
three readers share the same evidence. When A first asks about
“one nature”, Casaubon answers `AMBIGUOUS`. Even the fuller phrase
“one incarnate nature” leaves A with three readings to choose from.

A takes the phrase to affirm the union of humanity and divinity
without blending the two or dividing Christ into two subjects,
one who acts as God and another who acts as man. B hears in the
same words a claim that humanity and divinity have blended beyond
distinction. Casaubon calls this *fusion*. C takes the shorter
phrase, “one nature”, as an exact count.

Since A and B ask their questions in exactly the same words,
we need a way to tell them apart. Casaubon writes down the claim
each reader wants to test, `united` for A and `fusion` for B.
Only C’s claim needs a place for a number. In `count(natures,one)`
we can see at once what C counts and what total C gives.

Chalcedon’s final confession offers a useful comparison because it
gives the number of natures alongside the qualifications on their
union. Each council’s column tests the three claims against the
selected passages of that council alone.

| Reading | Claim | Chalcedon (`451`) | Constantinople II (`553`) |
| --- | --- | --- | --- |
| Union without fusion or division | `united` | SUPPORTED | SUPPORTED |
| Fusion | `fusion` | OPPOSED | OPPOSED |
| Exactly one nature | `count(natures,one)` | OPPOSED | OPPOSED |

The denial of fusion helps A and defeats B. In Casaubon the mark
`!` records a denial, so `!fusion` directly opposes B’s claim.
A needs that same denial along with an affirmation of union
(`union`) and a denial of division (`!divided`). Together these
three premises establish `united` without specifying a number.

C could accept all three premises and still face an objection.
On the editors’ reading, each council counts two natures
(`count(natures,two)`). A can accept that count because A uses
*one* to describe how the two are united. For C, accepting it
would mean giving two different totals for the same thing. So
although the last two rows both read OPPOSED, only the last turns
on the numeral. The agreement between
the columns leaves open which sense of the phrase a historical
speaker intended.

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

In the [Ephesus comparison](studies/04-ephesus.md) we take two
premises from Cyril’s second letter. The child suffered *in the
flesh*, and the child is the Word. We write the first claim as
`suffered(child,human)` and the claim of identity as
`sameperson(child,word)`. With that identification the rule
`passion` lets us change the name of the sufferer from `child`
to `word` while keeping `human` in the second place.

The two readings of “God suffered” agree on the name of the
sufferer, the Word. They differ precisely where Cyril’s argument
kept the qualification fixed. Both `human` and `divine` fit the
second place. We can test each reading against Cyril’s letter
and Leo’s in turn.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

Of the two SUPPORTED answers, only Cyril’s depends on the change
of name. In Leo’s letter the editor takes the Word to be the one
crucified in the flesh. Since crucifixion entails suffering, the
rule `cross` gives us the same conclusion while keeping the name
of the sufferer throughout.

Neither argument settles the second row. For Cyril the editor
records a separate denial of suffering in the divinity. In Leo’s
letter the editor takes the contrast with divinity only to specify
that the crucifixion took place in Christ’s humanity. On this
reading neither divine suffering nor its denial follows from the
selected passage and rules. If we treated every unproved claim
as false, we would lose the difference between Cyril’s denial
and the `OPEN` answer for Leo.

**Reproduction**

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

Casaubon checks separately whether the claim follows and whether
its denial follows. When neither does, the answer is `OPEN`.
When both do, as in the [trial objections](studies/11-counterpositions.md),
the answer is `BOTH`.

The `AMBIGUOUS` answer to A’s first question meant that A still
had to choose a reading. With `OPEN` we already have a definite,
well-typed question. We can keep it fixed and
reconsider the force of Leo’s contrast. If he also means to exclude
suffering in the divinity, the second row becomes OPPOSED for both
letters.

The [historical sequence](history.md) follows these distinctions
through the studies. The [Python example](../casaubon/README.md)
shows how Casaubon turns a phrase into a question before testing
it against a document.
