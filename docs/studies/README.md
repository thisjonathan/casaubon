# Studies and tools

[Theological glossary](../glossary/theology.md) · [Historical sequence](../history.md) · [The type system](../language.md) · [Tools by task](../README.md#tools-by-task)

The studies begin with a difficulty familiar to anyone who has
tried to quote an ancient author fairly. Before we can say what a
sentence commits its author to, we need to know who is speaking,
what the words mean in that exchange, and how much of the exchange
belongs in the quotation.

The distinction between speakers matters even in a two-verse story.
In [Genesis 1:26–27](../history/README.md#why-would-one-maker-say-let-us)
God says “let us make a human being,” yet the narrator says “and he
created.” At [Babel](../history/babel.md#which-verb-does-the-reader-choose)
the narrator has already said “he descended” when God says “let us
descend” (Genesis 11:5–7). In either order, the plural belongs to
an invitation and the singular to an account of what happened.
Can we count those who acted by counting those invited?

**Whose claim is it?** In Genesis we can tell when the narrator
speaks and when God does. In [the dispute at Nicaea](01-nicaea.md#the-voice-in-the-anathema),
Arius and the bishops use the very same words, *οὐκ ἦν* (“he was not”).
Whether the bishops agree with Arius depends on what they do with
the words they quote. The [worked proof](#route-1-from-greek-to-a-certificate)
takes up a difficulty that remains even when the bishops speak for
themselves. What do they deny by saying “not made”?

**What does the plural count?** At [Alexandria](02-hypostasis.md#362--athanasius-and-the-alexandrian-synod)
the bishops could ask the speakers. According to Athanasius, those
who spoke of “one” *hypostasis* meant the divine essence shared by
Father, Son, and Spirit. Those who spoke of “three” counted the persons
themselves. Had both counted essences, their answers would have
conflicted. On this reading we need the second group’s explanation
to learn how many persons there are.

**What did the visitors hear?** In [*Genesis Rabbah* 8.9](../history/divine-plurals.md#what-did-the-visitors-hear),
Rabbi Samlai answers the suggestion of several gods by pointing to
the singular verb and possessive in Genesis 1:27. Why, then, “let us
make”? Only after the visitors leave does he tell his students that
a man, a woman, and the divine presence share in the generation of
Adam and Eve’s descendants. Unless the invitation looks ahead to
those births, the plural at the creation of the first pair still
needs explaining.

Even if the invitation does look ahead, a reader who puts the two
replies together has an explanation the visitors never heard.
In [Case 10](10-premises.md#where-the-speakers-need-each-other)
two speakers each supply part of an argument for calling Mary
Mother of God. What can they prove together that neither could
prove alone?

## Studies by question

Each study can be read on its own. Most pair selected passages with
a constructed dialogue in which speakers try out competing readings.
A speaker may have good reason to leave a question unanswered. We
record the answer as `OPEN` when neither the claim nor its denial
follows from the premises and rules in use.

### Who speaks, and what follows from the words?

* [01 Nicaea and Arius](01-nicaea.md) · Arius places the Son before the ages yet says he did not exist before his generation. Nicaea rejects the latter claim.
* [03 Constantinople](03-constantinople.md) · Shared worship in the creed leaves open whether the Spirit was created. The letter of 382 denies it.
* [12 Gregory](12-gregory.md) · Even if we grant that the intellect is healed, Gregory’s maxim leaves open whether Christ had a human mind. Letter 101 affirms it separately.

### What does unity exclude?

* [02 Hypostasis](02-hypostasis.md) · Tertullian’s one substance leaves the number of personal subsistences open. The Alexandrian reading gives three.
* [05 Chalcedon](05-chalcedon.md) · Vincent and the Definition both exclude fusion. Only the Definition also excludes division in these readings.
* [06 One nature](06-one-nature.md) · “One incarnate nature” finds support as a claim of union. Read as fusion or as a count of one nature, it meets opposition.
* [07 Wills](07-wills.md) · Constantinople III counts two natural wills. Cairo adds one personal will without changing the natural count.

### To whom does the predicate belong?

* [04 Ephesus](04-ephesus.md) · Whom did Mary bear? By identifying her child with the Word, Cyril can attribute human birth and suffering to the Word while denying that he suffered in his divinity.
* [08 Images](08-images.md) · Honour reaches the prototype, the person depicted. Substituting the Word for the icon in the permission to venerate makes the question ill-typed because it requires an image.

### Who proceeds from whom, and how many principles are there?

* [09 Florence](09-florence.md) · “From the Father” in the creed need not mean “from the Father alone”. Florence excludes “alone” by naming Father and Son together as the Spirit’s origin.
* [13 Procession](13-procession.md) · John 15:26 names the Father. Although the Quicumque names both Father and Son, it leaves the number of principles open. Augustine counts one.

### What is restored?

* [14 Universal return](14-restoration.md) · Does restoration of nature imply enjoyment for every person? This exploratory comparison uses translated excerpts and a constructed position outside the thirteen registered dialogues.

### Constructed dialogues

* [10 Distributed premises](10-premises.md) · Working without documents, two invented speakers can prove Mary’s title *Theotokos* (Mother of God) only together. At which step do they first need each other?
* [11 Counterpositions](11-counterpositions.md) · Ten trial objections produce clashes with earlier witnesses. Only Prior’s objection draws on a mapped rival letter. A clash alone cannot establish attribution.

## Three reading routes

How far can a phrase take us? In **Route 1** the editor reads
“not made” at Nicaea as a denial that the Son was created. What
can a proof check once we accept that reading?

**Route 2** follows Cyril’s argument for calling Mary Mother of
God. Dividing the premises between two speakers reveals the first
step neither can take alone.

**Route 3** asks how far two Latin accounts of the Spirit’s origin
agree. On the editor’s reading we can infer from Augustine what
the Quicumque says directly about the Son. Only Augustine gives
the number of principles.

### Reproduction

The examples run offline from the [repository root](../../README.md)
with Python 3.10+ and the standard library. The commands use `python3.12`.
The [source directory](../../sources/README.md) lists cases and document keys.
The [catalog](../../sources/catalog.json) links each transcription to
its edition for attribution. The examples use the local records.

The first search finds “he was not” on both sides of the dispute
at Nicaea. The two answers show why the editor’s English gloss
and premises sometimes draw on more than the words retrieved.

```sh
python3.12 -B -m casaubon catalog 'οὐκ ἦν'
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

In §4 of his letter
([arius-before](../../sources/catalog.json#L17-L31)), Arius lists several
alternatives. On the first, the Son did not exist before the Father
begot him. Taking “he was not” with that first alternative gives
the claim Casaubon calls `priorabsence(word)`. Arius affirms it
(`SUPPORTED`).

The same words occur in the second proposition quoted in Nicaea’s
closing anathemas ([nicaea-before](../../sources/catalog.json#L64-L78)).
Quotation alone would leave the bishops’ view uncertain. The
[frame of condemnation](../../sources/01-nicaea/README.md#read-the-witnesses),
absent from the short excerpt, warrants recording their denial as
`!priorabsence(word)`. For `325` the answer is therefore `OPPOSED`.

### Route 1 From Greek to a certificate

In the profession of faith at [Nicaea](01-nicaea.md) the bishops
speak for themselves. The local gloss renders *οὐ ποιηθέντα* in
the clause on the Son (`nicaea-son`) as “not made”. The editor
takes “made” to mean “created” and records the denial `!created(word)`
directly under [325, Profession §1](../../sources/01-nicaea/case.json).
The Latin parallel shares this reading. Without the identification
of making with creation, the grounds for `OPPOSED` disappear.

When Defender asks whether the Son was created, finding a denial
still leaves one possibility to check. Could the same premises
give Defender grounds for both answers? The
[crosswalk](../crosswalk/README.md) connects
[Defender’s question on line 10](../../sources/01-nicaea/dialogue.txt)
to the certificate
[Scope-2.answer-6](../../agda/Sessions.agda#L75) in
[Sessions.agda](../../agda/Sessions.agda). Agda checks that the
certificate derives the denial and rules out a proof of the
affirmation from the same premises. Whether “made” means “created”
here remains a question for the reader of the creed.

```sh
python3.12 -B -m casaubon catalog 'οὐ ποιηθέντα'
python3.12 -B -m casaubon source 325 'created(word)'
python3.12 -B -m casaubon.crosswalk --case 01
```

### Route 2 Who can prove the title

How can Cyril call Mary *Theotokos*, Mother of God, if he denies
that she gave divinity its beginning? The [Ephesus study](04-ephesus.md)
traces the argument through Cyril’s second letter to Nestorius.
The excerpt `cyril-birth` supplies just the denial,
`!originates(mary,divine)`. The premises for the title come from
the wider account of whom Mary bore.

In the [431 mapping, Cyril II, union and birth](../../sources/04-ephesus/case.json)
the editor takes Mary’s child to be the Word, the Son of God.
Given the child’s human birth, the rule `birth` then lets us say
that Mary bore the Word in his humanity. Since the Word is divine,
the rule `title` gives `theotokos(mary)` (`SUPPORTED`). The selected
reply attributed to Nestorius leaves the title `OPEN` under these
rules.

The [constructed dialogue](10-premises.md) asks who can make that
argument when the premises are divided. A grants the child’s human
birth and B the Word’s divinity. Even together they lack a reason
to say that Mary bore the Word. When B provisionally identifies
the child with the Word, pooling their premises yields `SUPPORTED`
for the title at [line 11](../../sources/10-premises/dialogue.txt).
Neither can prove it alone, so comparing their separate conclusions
misses the title.

The [supplier criterion](../research/theory.md#one-theorem-about-all-selections)
helps locate the first step neither speaker can take alone. At
`birth`, A needs B’s identification and B needs A’s account of the
birth. If B also granted that birth, B could prove the title alone
without changing what the pair could prove together.

In the dialogue A goes on to deny the title. Since the pair still
have all the premises for affirming it, they now have grounds for
both answers. Then `pop` withdraws both the denial and the trial
identification, leaving the pooled question `OPEN` again.

Here two speakers contribute to one conclusion. Rabbi Samlai’s
two replies answer different questions. The singular answers the
visitors’ objection about several gods, while the reply to his
students explains the plural if “let us make” looks ahead to
later births.

```sh
python3.12 -B -m casaubon catalog 'τῆς θεότητος'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

### Route 3 What does the Latin count

Augustine and the Latin creed known as the Quicumque agree that
the Holy Spirit proceeds from Father and Son. How much does that
agreement settle? In [Procession](13-procession.md) we ask whether
naming two persons means counting two principles, or sources of
the Spirit’s eternal origin.

The [Quicumque Spirit clause](../../sources/13-procession/case.json)
names Father and Son, so the editor records procession from the
Son directly as `proceeds(spirit,word)`. Augustine’s *unum principium*
(`augustine-principle`) gives a count, “one principle” in relation
to the Spirit.

To learn who constitutes that one principle in `Augustine5`,
V.14.15, the editor looks back to the preceding argument and
identifies Father and Son together. From that identification,
`jointorigin(spirit,father,word)`, the rule `jointson` lets us infer
what the creed says directly about the Son. The count alone would
leave us unable to make that inference.

Conversely, the two names alone leave the number of principles
unsettled. In the [replay](../../sources/13-procession/dialogue.txt),
lines 12 and 18, the claim that there are two principles is `OPEN`
for Q (the Quicumque). For A (Augustine) the explicit count of one
rules out two (`OPPOSED`). Q’s later commitment to two principles
belongs to a hypothetical trial.

```sh
python3.12 -B -m casaubon catalog 'unum principium'
python3.12 -B -m casaubon source Quicumque 'proceeds(spirit,word)'
python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'
python3.12 -B -m casaubon run 13
```

## Tools by task

The [research guides](../README.md) group the tools by the questions
they answer. The [Python map](../../casaubon/README.md) connects each
investigation to its implementation. The [Agda guide](../../agda/README.md)
explains which steps have certificates.
