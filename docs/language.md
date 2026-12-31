# The type system for theological terms

[Research guides](README.md) · [Theological glossary](glossary/theology.md) · [Historical sequence](history.md) · [Python](../casaubon/README.md)

Can someone who speaks of Christ’s “one nature” also affirm that
he has two natures, human and divine? If “one” gives an exact count,
the two claims contradict each other. But if “one” describes the
union of Christ’s humanity and divinity, we still need to ask
whether the speaker thinks we can distinguish the two.

Each **reading** of a phrase gives us a different claim to test
against a passage. The English phrases below belong to Casaubon’s
[dialogue language](dialogues/README.md). The linked studies
distinguish them from the words preserved in each source.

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
“one nature”, Casaubon answers `AMBIGUOUS`. A has yet to choose
among three readings, all still possible even with the fuller
phrase “one incarnate nature”.

A takes the phrase to affirm the union of humanity and divinity
without blending the two or dividing Christ into two subjects,
one who acts as God and another who acts as man. B hears in the
same words a claim that humanity and divinity have blended beyond
distinction. Casaubon calls this *fusion*. C takes the shorter
phrase, “one nature”, as an exact count.

Chalcedon’s final confession offers a useful comparison because it
gives the number of natures alongside the qualifications on their
union. Each column tests the three claims against the selected
passages of one council alone.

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
Each council, on the editors’ reading, supplies a count of two
natures (`count(natures,two)`), which excludes exactly one. So
although the last two rows both read OPPOSED, only the last turns
on the numeral. The agreement between the columns leaves open
which sense of the phrase a historical speaker intended.

**Reproduction**

```sh
python3 -m casaubon.readings 'one nature' 451 553
```

## A type tells us what can fill a place

Why does a count of two natures exclude one nature yet leave room
for one subject? In `count(natures,one)` the first place names
what we count and the second gives the number. In
`count(subjects,one)` the number stays the same but we have
changed what we count, or the *axis*. The
[rule for exact counts](../casaubon/corpus.py#L94-L101) excludes
a different number only **on the same axis**. A count of natures
alone leaves the number of subjects undecided.

The word before the parentheses, called the *predicate*, tells us
what belongs in each place. Where `count` asks what we are counting,
`suffered` asks who suffered. Each name in the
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

Both `child` and `word` fit the place reserved for the sufferer.
Even if we know there is just one subject, what warrants changing
the name from Mary’s child to the Word?

## What a document can settle

In the [Ephesus comparison](studies/04-ephesus.md), both readings
of “God suffered” name the Word as the sufferer. They differ in
the second place, which tells us in what respect he suffered.
Both `human` and `divine` fit there. We can now ask what grounds
each letter gives for affirming or denying each claim.

| Reading | Claim | Cyril (`431`) | Leo (`Leo28`) |
| --- | --- | --- | --- |
| In the flesh | `suffered(word,human)` | SUPPORTED | SUPPORTED |
| In the divinity | `suffered(word,divine)` | OPPOSED | OPEN |

Only one of the two SUPPORTED answers depends on identifying
Mary’s child with the Word. On our reading of Cyril’s second
letter, the child suffered *in the flesh*. Given
`sameperson(child,word)`, the rule `passion` lets us say that
the Word suffered *in the flesh*. We have changed the name of
the sufferer while keeping the qualification. In Leo’s letter
the editor takes the Word to be the one crucified in the flesh.
Since crucifixion entails suffering, the rule `cross` gives us
the same conclusion without the change of name.

Neither argument settles the second row. For Cyril the editor
records a separate denial of suffering in the divinity. In Leo’s
letter the editor takes the contrast with divinity only to specify
that the crucifixion took place in Christ’s humanity. On this
reading neither divine suffering nor its denial follows from the
selected passage and rules.

**Reproduction**

```sh
python3 -m casaubon.readings 'God suffered' 431 Leo28
```

If we treated every unproved claim as false, we would lose the
difference between Cyril’s denial and the `OPEN` answer for Leo.
Casaubon checks separately whether the claim follows and whether
its denial follows. When neither does, the answer is `OPEN`.
When both do, as in the [trial objections](studies/11-counterpositions.md),
the answer is `BOTH`.

An `AMBIGUOUS` phrase still needs a reading. With `OPEN` we already
have a definite, well-typed question. We can keep that question
fixed and reconsider Leo’s words. If his contrast also excludes
suffering in the divinity, the second row becomes OPPOSED for both
letters. The case for that stronger reading turns on the force of
the contrast in Leo’s letter.

The [historical sequence](history.md) follows these distinctions
through the studies. The [Python example](../casaubon/README.md)
shows how Casaubon turns a phrase into a question before testing
it against a document.
