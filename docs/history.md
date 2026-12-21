# What counts as one? From Nicaea to Cairo

[Research guides](README.md) · [The type system](language.md) · [Studies by question](studies/README.md)

At Alexandria the defenders of one *hypostasis* could accept
the account given by those who confessed three. One was the number
of essences, three the number of personal subsistences. Could a
distinction of senses also reconcile one will with two? The clauses
selected from Constantinople III count two natural wills. Even after
we distinguish the will of the acting subject from a natural faculty,
we still lack a count of personal wills. The Cairo agreement supplies
the missing count of one.

The difference matters whenever a later witness makes an earlier
argument easier to understand. We can learn from Cairo how someone
could affirm both counts without learning that the council affirmed
both. To tell how far the evidence takes us, we need to know **who is
speaking, what is being counted and to whom a predicate belongs**.

The dates below follow the [local source notes](../sources/README.md#reading-order).
Each council or agreement gives us a question to put to witnesses
both earlier and later. The case numbers identify reproducible studies
and imply no order of composition or historical influence.

## 325–382 · Who affirms the words?

The first difficulty in reading [Nicaea in 325](studies/01-nicaea.md)
is that the creed preserves words one might expect to find only on
the other side of the dispute. In case 01 the words *οὐκ ἦν*,
“he was not,” express a position that
[Arius to Eusebius of Nicomedia, §4](../sources/catalog.json#L18-L31)
affirms and the council quotes to condemn. The same claim
about the Son’s absence before generation therefore carries opposite
signs in the two readings, `priorabsence(word)` for `Arius` and
`!priorabsence(word)` for [`325`, Closing anathemas §2](../sources/01-nicaea/case.json#L14-L16).

Even the name at the head of a work can mislead us about the voice
we hear. Both *De decretis* headers name Athanasius and chapters 41
and 42. Yet the sender who addresses
[the church at Nicomedia](history/nicomedia.md) in
[Greek 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
and [Latin 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
is Constantine. After his farewell,
[Latin 1.17](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
ends with a notice about two letters that leaves their original
recipients unnamed.
Only the Greek continues to [2.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378),
where Constantine invokes conciliar agreement in a warning to Theodotus.
An appeal to agreement leaves us to ask what the council agreed to.
For the claim that the Word shares the Father’s essence,
`sameessence(word,father)`, case 01 depends on the
[profession §1](../sources/01-nicaea/case.json#L8-L13).

Where Athanasius does speak in his own name, [whose claim follows?](history/countervoice.md)
In [*Against the Arians* I §11](../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
he introduces the Son’s prior absence with *γράφοντες εἰρήκατε*
(“you said in writing”). Mistaking the report for assent would put
Athanasius on Arius’s side. The plural assigns the claim to his
opponents, though it cannot by itself identify his source as Arius’s
letter.

At [Alexandria in 362](studies/02-hypostasis.md) the difficulty runs
the other way. Where identical words concealed disagreement at Nicaea,
the difference between one and three *hypostases* seems to preclude
agreement. The speakers themselves explain how they can accept both
counts. Those who say one mean the essence that Father, Son and Spirit
share. Those who say three distinguish personal subsistences.

How much of that explanation can we recover from Tertullian’s earlier
Latin *tres unum sunt*? The local reading takes the unity he describes
as one essence. In Casaubon an exact count rules out every other
number for the same thing, so both passages rule out three essences.
The force of *tres* is another matter.

| Reading of “three hypostases” | Claim | Tertullian (`Tert25`) | Alexandria (`362`) |
| --- | --- | --- | --- |
| Three essences | `count(essences,three)` | OPPOSED | OPPOSED |
| Three personal subsistences | `count(hypostases,three)` | OPEN | SUPPORTED |

The second row shows what we would lose by supplying a technical noun
for *tres*. Alexandria expressly counts three personal subsistences.
The selected Latin, as read here, neither establishes that count nor
rules it out. This is what OPEN means throughout these comparisons.
It marks a limit of the selected passages and rules, leaving Tertullian’s
views beyond the excerpt undecided.

```sh
python3 -m casaubon.readings 'three hypostases' Tert25 362
```

A quotation can present much the same difficulty even when the
speaker endorses it. Where does the quotation end and the speaker’s
own inference begin?
In [Oration 31 §8](../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744)
Gregory of Nazianzus appeals to the Saviour’s words about procession
from the Father. Where [John 15:26](../sources/_texts/john-wh.txt#L681)
goes on to testimony, Gregory draws a conclusion about the Spirit from
the source of procession, *οὐ κτίσμα* (“no creature”). The printed text
repeats the verb of procession just where Gregory turns from quotation
to inference, though the apparatus records its omission in *f*.

Reading Gregory’s inference into the creed would settle the question
of the Spirit’s createdness a step too soon at
[Constantinople, case 03](studies/03-constantinople.md).
The [`381` Spirit clause](../sources/03-constantinople/case.json#L15-L18)
grants procession from the Father, `proceeds(spirit,father)`, and
worship with Father and Son, `coworship(spirit)`. Even together they
leave `created(spirit)` `OPEN` under these rules. Adding
[`382`, the letter’s Trinitarian confession](../sources/03-constantinople/case.json#L21-L31)
makes the answer `OPPOSED` because the editorial paraphrase of the
letter supplies the denial `!created(spirit)` directly. These passages
leave the sequence of the oration and the creed uncertain and establish
no borrowing.

Gregory also asks about the speaker’s qualifications. In Oration 27,
[who may reason about God, and when?](history/reasoning-about-god.md)

### Reading the passages offline

The [reader keys](../sources/_texts/first1k/README.md) open local divisions
without adding documents or grants. The last command replays the change
of evidence in [the dialogue](../sources/03-constantinople/dialogue.txt).

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.17
python3.12 -B -m casaubon.patristics decrees-grc 2.1
python3.12 -B -m casaubon.patristics arians-1 11
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon run 03
```

The [local editions](../sources/_texts/first1k/README.md#editions-and-reuse)
follow Loeschke and Heinemann (1918) for the pair, Bright (1884) for
Athanasius and Mason (1899) for Gregory. The two short oration excerpts
are unchanged from Open Greek and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The English renderings are tentative local glosses. Only local files
were consulted.

## 431–553 · Who was born, and in what respect?

At Alexandria one essence was common to three. At
[Ephesus](studies/04-ephesus.md) it is the person who is one.
For Cyril the child Mary bore is the Word. If she bore the Word and
the Word is divine, does calling her *Theotokos* commit Cyril to
saying that Mary gave divinity its beginning?

In the model, identifying the child with the Word allows us to change
the name of the subject while keeping fixed the respect in which he
was born. The birth we can now attribute to the Word is human. Together
with the Word’s divinity it establishes the title. The origin of
divinity calls for a different predicate, so Cyril can deny that Mary
gave divinity its beginning while affirming the title.

The same identification allows Cyril to attribute suffering to the Word
in his humanity. Here an earlier witness brings out a further condition
of the argument. Even if we know who can suffer in the flesh, we still
need grounds for saying that he did suffer. The catalog draws this
distinction between capacity and event in its reading of
[Gregory’s Letter 101](studies/12-gregory.md). Likewise, a reader who
isolates Gregory’s maxim about healing leaves open in the dialogue
whether the Word assumed a human mind. Gregory’s affirmation has its
own grounds elsewhere in the letter.

How much does the unity of the subject tell us about the union of
natures? [Chalcedon in 451](studies/05-chalcedon.md) counts one subject
and two natures, but it also excludes fusion and division. The counts
alone leave both questions open under these rules. We can see why the
exclusions matter in the [anathemas of 553](studies/06-one-nature.md),
where “one incarnate nature” admits [three readings](language.md).
Taken as a count of natures, one conflicts with two. On the second
reading the phrase means union
without fusion or division. The very denial of fusion that helps
establish this reading defeats the third, on which the phrase means
fusion itself.

## 680–787 · Whose act is it?

If one subject acts in two natures, what do we count when we count
wills? In the [Exposition of Constantinople III](../sources/07-wills/README.md)
the human will follows the divine. Their agreement presupposes the
distinction between the two natural wills. A reader might now reason
from the unity of the acting subject to one personal will. Under the
rules used here that step needs further warrant. This is the point
at which the comparison with Cairo will matter.

At [Nicaea II in 787](studies/08-images.md) the question shifts from
the agent to the recipient of honour. An act of veneration concerns
an image, yet the honour reaches the person it represents.
Can we then speak of the image and the person
as Cyril spoke of the child and the Word? Representation gives us no
such identity. Substituting the image for the person in a predicate
of suffering would fail the type check before we could even ask what
the council affirmed.

## 1439 · How many principles?

Two names can belong to one subject, as in Cyril’s argument about
the child and the Word. Can two distinct persons count as one
principle? The [Latin witnesses](studies/13-procession.md) bring the
question at [Florence](studies/09-florence.md) into focus by taking us
back to John 15:26. Where Gregory drew a conclusion about the Spirit,
we are asking what we can infer about the source of procession.
The selected clause names the Father. To take him as the exclusive
source would require a further
premise. The Quicumque names Father and Son, yet the two names leave
the number of principles undecided.

Augustine’s *unum principium* and the Florentine formula give us the
count of one. Can we reason back from that count to the names? In the
[worked example](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
the Son’s participation stays open as long as we have only
*one principle*. It is our reading of the wider passage in Augustine
that identifies Father and Son together as that one principle.

## 1994–2014 · What does a later agreement add?

Reading back from an agreement to the grounds for it poses a similar
difficulty. The mapping of the
[1994 declaration in the Ephesus comparison](../sources/04-ephesus/README.md)
grants both Marian titles, *Theotokos* and *Christotokos*, directly.
If we began with that agreement, we would miss the difference
between Cyril and the reply attributed to Nestorius. Cyril’s
identification of the child with the Word lets
us derive *Theotokos*. The selected reply leaves that title open
because it does not establish that Mary bore the Word in his humanity.

The [Cairo statement of 2014](studies/07-wills.md) affirms two natural
wills and one personal will. How much of that account could we already
justify from Constantinople III? Each column gives the answers from
one document read on its own.

| Reading of “one will” | Claim | Constantinople III (`681`) | Cairo (`2014`) |
| --- | --- | --- | --- |
| Natural faculty | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| Will of the acting subject | `count(personalwills,one)` | OPEN | SUPPORTED |

Both witnesses rule out a single natural will because both count two
natural faculties. Moving down the council’s column, we can ask
instead about the will of the acting subject. That change of sense
takes us only as far as OPEN. To reach SUPPORTED we have to move
across the row, keeping the sense fixed. The Cairo statement supplies
the count of one personal will directly.

```sh
python3 -m casaubon.readings 'one will' 681 2014
```

The two tables look alike. In each, the witnesses agree in excluding
one proposed count, and only the later witness supplies the other.
Yet at Alexandria we have the parties’ own explanation of how one
and three can agree. Cairo shows how one and two can agree in a
single account of the will. To attribute that whole account to
Constantinople III would give the council credit for a premise we
obtained from Cairo.

## Two experiments outside the chronology

What would disappear if we simply gathered all the premises into one
argument? In the [distributed proof](studies/10-premises.md) two
speakers supply between them the grounds for *Theotokos*. Once they
pool those grounds they can establish a title that neither can prove
alone. The [counterpositions](studies/11-counterpositions.md) turn
the question around by introducing individual objections and tracing
the clashes they produce.

These constructed exchanges let us isolate the premise on which an
argument turns. To say who held it we have to return to the witnesses.
That is why Cairo can help us understand the question left open at
Constantinople III even where it cannot speak for the council.
