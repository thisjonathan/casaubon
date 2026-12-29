# Studies and tools

[Theological glossary](../glossary/theology.md) · [Historical sequence](../history.md) · [The type system](../language.md) · [Tools by task](../README.md#tools-by-task)

In [Genesis 1:26–27](../history/README.md#why-would-one-maker-say-let-us)
God says “let us make a human being”, yet the narrator says “and he
created”. At [Babel](../history/babel.md#which-verb-does-the-reader-choose)
the narrator has already said “he descended” when God says “let us
descend” (Genesis 11:5–7). In either order, the change of voice
matters. God issues an invitation and the narrator reports an act.
Can we count those who acted by counting those invited?

**Whose claim is it?** In [the dispute at Nicaea](01-nicaea.md#the-voice-in-the-anathema),
the words *οὐκ ἦν* (“he was not”) appear both in a letter from Arius
and in a statement by the bishops assembled there. On the reading
adopted here, Arius speaks for himself when he says that the Son of
God did not exist before the Father begot him, while the bishops quote
that claim. Recognizing a quotation removes the appearance of agreement,
but only the council’s condemnation of the claim gives the editor
grounds to record a denial. For a [worked proof](#route-1-from-greek-to-a-certificate),
follow the council’s own words “not made” and see what depends on
taking “made” to mean “created”.

**What does the plural count?** If you hesitated over the move from
those invited to those who acted, try [the exchange at Alexandria](02-hypostasis.md#362--athanasius-and-the-alexandrian-synod).
Here two groups seem to be counting the same thing because both use
the Greek word *hypostasis*. Yet when the bishops ask what each group
means, Athanasius reports that those who say “one” mean the divine
essence, what Father, Son and Spirit share, while those who say “three”
mean the persons themselves. Had both groups counted essences, their
answers would have conflicted. On this reading the counts can stand
together, but the editor still needs the explanation of “three” to
supply a count of persons. One essence alone leaves that question open.

**What did the visitors hear?** In [*Genesis Rabbah* 8.9](../history/divine-plurals.md#what-did-the-visitors-hear),
Rabbi Samlai answers the suggestion of several gods by pointing his
visitors to the singular verb and possessive in Genesis 1:27. Why,
then, “let us make”? Only after the visitors leave does Samlai
explain to his students that a man, a woman and the divine presence
take part in the generation of Adam and Eve’s descendants. He sets
those births apart from the formation of the first pair. If the
invitation looks ahead to those births, the two replies
together answer both questions. To credit the first reply with both
answers we would have to imagine the visitors hearing the account
of later generations too.

The midrash reports two replies by one teacher.
[Case 10](10-premises.md#where-the-speakers-need-each-other) asks
what happens when two speakers supply the grounds for one conclusion.
The study invents a dialogue to reconstruct Cyril’s argument for
calling Mary *Theotokos*, Mother of God. A says that Mary bore the
child in his humanity. B calls the Word divine and provisionally
identifies the child with the Word. Only by pooling their premises can they conclude
that Mary bore the Word and so justify the title. Suppose B now
grants the child’s human birth as well. B can make the whole argument
alone, though nothing has changed in what the pair can prove together.

## Studies by question

Each study works with selected passages. Where a question remains
`OPEN`, the evidence admitted in that study supplies grounds for
neither answer.

### Who speaks, and what follows from the words?

* [01 Nicaea and Arius](01-nicaea.md) · Arius places the Son before the ages yet says he did not exist before his generation. Nicaea rejects the latter claim.
* [03 Constantinople](03-constantinople.md) · Shared worship in the creed leaves the Spirit’s createdness open. The letter of 382 supplies the denial.
* [12 Gregory](12-gregory.md) · Gregory’s maxim and a hypothetical grant that the intellect is healed leave Christ’s human mind in question. Letter 101 affirms it separately.

### What does unity exclude?

* [02 Hypostasis](02-hypostasis.md) · Tertullian’s one substance leaves the number of personal subsistences open. The Alexandrian reading gives three.
* [05 Chalcedon](05-chalcedon.md) · Vincent and the Definition both exclude fusion. Only the Definition also excludes division in these readings.
* [06 One nature](06-one-nature.md) · “One incarnate nature” finds support as a claim of union. Read as fusion or as a count of one nature, it meets opposition.
* [07 Wills](07-wills.md) · Constantinople III counts two natural wills. Cairo adds one personal will without changing the natural count.

### To whom does the predicate belong?

* [04 Ephesus](04-ephesus.md) · Identifying the child with the Word lets Cyril’s argument attribute human birth and suffering to the Word while denying suffering in his divinity.
* [08 Images](08-images.md) · Honour reaches the prototype. Substituting the Word for the icon in the permission to venerate produces an ill-typed question.

### Who proceeds from whom, and how many principles are there?

* [09 Florence](09-florence.md) · “From the Father” leaves “from the Father alone” open in the creed. Florence’s joint origin excludes that reading.
* [13 Procession](13-procession.md) · John 15:26 names the Father. The Quicumque names Father and Son but leaves the count of principles open. Augustine gives one.

### What is restored?

* [14 Universal return](14-restoration.md) · Does restoration of nature imply enjoyment for every person? This exploratory comparison uses translated excerpts and a constructed position outside the thirteen registered dialogues.

### Constructed dialogues

* [10 Distributed premises](10-premises.md) · Two hypothetical speakers can prove the title *Theotokos* together while neither can prove it alone. No document supplies their premises.
* [11 Counterpositions](11-counterpositions.md) · Ten trial objections produce clashes with earlier witnesses. Only Prior’s objection draws on a mapped rival letter. A clash alone cannot establish attribution.

## Three reading routes

The [catalog](../../sources/catalog.json) identifies the edition behind
each transcription. The English gloss and the premises assigned to the
passage record an editor’s reading, which may depend on a wider context
than the words a search retrieves. The examples below draw on those
local records and give edition links for attribution.

### Reproduction

The examples run offline from the [repository root](../../README.md)
with Python 3.10+ and the standard library. The commands use `python3.12`.
The [source directory](../../sources/README.md) lists cases and document keys.
Three queries reproduce the comparison of Arius with the council.

```sh
python3.12 -B -m casaubon catalog 'οὐκ ἦν'
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

The first alternative in Arius’s letter, §4
([arius-before](../../sources/catalog.json#L17-L31)), shares its negative
wording with the second reported proposition in the closing anathemas
([nicaea-before](../../sources/catalog.json#L64-L78)). Since the words
“he was not” already belong to the meaning of `priorabsence(word)`,
Arius’s use of them counts as an affirmation (`SUPPORTED`). It is the
[frame of condemnation](../../sources/01-nicaea/README.md#read-the-witnesses)
that warrants assigning the denial `!priorabsence(word)` to `325`
(`OPPOSED` for the same question).

### Route 1 From Greek to a certificate

```sh
python3.12 -B -m casaubon catalog 'οὐ ποιηθέντα'
python3.12 -B -m casaubon source 325 'created(word)'
python3.12 -B -m casaubon.crosswalk --case 01
```

The profession at [Nicaea](01-nicaea.md) presents a different problem.
In the clause on the Son (`nicaea-son`), the local gloss renders
*οὐ ποιηθέντα* as “not made”. The reading of
[325, Profession §1](../../sources/01-nicaea/case.json) identifies
making with creation, yielding the direct denial `!created(word)` shared
with the Latin parallel. Without that identification, the reason for
answering `OPPOSED` disappears.

Following [Defender’s question on line 10](../../sources/01-nicaea/dialogue.txt)
through the [crosswalk](../crosswalk/README.md) leads to
[Scope-2.answer-6](../../agda/Sessions.agda#L75) in
[Sessions.agda](../../agda/Sessions.agda). The certificate both derives
the denial and rules out a derivation of the affirmation in this context.
The second step matters because a signed denial alone would still be
compatible with deriving both signs.

### Route 2 Who can prove the title

```sh
python3.12 -B -m casaubon catalog 'τῆς θεότητος'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

At [Ephesus](04-ephesus.md) the apparent obstacle to the title comes
from Cyril himself. The excerpt `cyril-birth` denies that Mary gave
divinity its beginning, a claim recorded as `!originates(mary,divine)`.
The [431 mapping, Cyril II, union and birth](../../sources/04-ephesus/case.json)
locates the grounds for the title in the identity of the child she bore.
Given that identity, the rule `birth` attributes the child’s human birth
to the Word. His divinity then supplies the remaining premise for
`title`, which yields `theotokos(mary)` (`SUPPORTED`). The reply attributed
to Nestorius leaves the same question `OPEN` within these grants and rules.

The [constructed dialogue](10-premises.md) shows why identity
matters by distributing the argument between two speakers. A supplies
the child’s birth and B the Word’s divinity. When B adds personal identity
on a trial basis, neither speaker alone has grounds for the title, yet
pooling their premises yields `SUPPORTED` at
[line 11](../../sources/10-premises/dialogue.txt). Intersecting their
separate conclusions would miss the result, which disappears again
when `pop` withdraws the temporary premise.

The [supplier criterion](../research/theory.md#one-theorem-about-all-selections)
helps locate the first step that needs both contributions. On the
anticipatory reading of Samlai, each answer already has a witness
in one reply. Only the conjunction requires both replies. In case 10
even a premise of the argument for the title requires both speakers.
Neither can establish alone that Mary bore the Word.

### Route 3 What does the Latin count

```sh
python3.12 -B -m casaubon catalog 'unum principium'
python3.12 -B -m casaubon source Quicumque 'proceeds(spirit,word)'
python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'
python3.12 -B -m casaubon run 13
```

In [Procession](13-procession.md), both the Quicumque and Augustine
support the claim that the Spirit proceeds from the Son. The
[Quicumque Spirit clause](../../sources/13-procession/case.json)
supplies `proceeds(spirit,word)` directly, while the words indexed as
`augustine-principle` specify “one principle” in relation to the Spirit.
For Augustine5, V.14.15, the editor identifies Father and Son from the
preceding argument. This supplies `jointorigin(spirit,father,word)`,
from which `jointson` derives the relation in question. Taking only the
numerical claim would remove the premise on which that derivation rests.

The agreement on procession is therefore compatible with different
answers about number. In the [replay](../../sources/13-procession/dialogue.txt),
lines 12 and 18, two principles are `OPEN` for Q and `OPPOSED` for A.
Q’s later commitment to two principles belongs to a hypothetical trial.

## Tools by task

The [research guides](../README.md) group the tools by the questions
they answer. The [Python map](../../casaubon/README.md) connects each
investigation to its implementation. The [Agda guide](../../agda/README.md)
explains which steps have certificates.
