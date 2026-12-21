# What counts as one? From Nicaea to Cairo

[Research guides](README.md) · [The type system](language.md) · [Studies by question](studies/README.md)

Two passages can share a string of words and disagree. They can also
use different numbers and agree. The distance between these two
possibilities is easiest to see in a series of disputes over **who is
speaking, what is being counted and to whom a predicate belongs**.

The dates below follow the [local source notes](../sources/README.md#reading-order).
Each stage takes a council or agreement as its point of reference.
Earlier witnesses and later comparisons enter where they illuminate
the question. The case numbers identify reproducible studies. They
carry no claim about the order of composition or historical influence.

## 325–382 · Who affirms the words?

Who speaks for [Nicaea in 325](studies/01-nicaea.md)? In case 01 the
words *οὐκ ἦν*, “he was not,” belong to two different acts of speech.
[Arius to Eusebius of Nicomedia, §4](../sources/catalog.json#L18-L31)
affirms the Son’s absence before generation. The council condemns the
position it quotes. Hence `priorabsence(word)` for `Arius` and
`!priorabsence(word)` for [`325`, Closing anathemas §2](../sources/01-nicaea/case.json#L14-L16).

Who addresses [the church at Nicomedia](history/nicomedia.md)?
Both *De decretis* headers name Athanasius and chapters 41 and 42.
The divisions inside the files tell a different story. In
[Greek 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
and [Latin 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
the sender is Constantine. After his farewell,
[Latin 1.17](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
ends with a notice about two letters. It leaves their recipients unnamed.
Only the Greek continues to [2.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378),
where Constantine invokes conciliar agreement in a warning to Theodotus.
What did the council agree to? For `sameessence(word,father)` case 01
depends on the [profession §1](../sources/01-nicaea/case.json#L8-L13).

Even where Athanasius speaks in his own name, [whose claim follows?](history/countervoice.md)
In [*Against the Arians* I §11](../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
he introduces the Son’s prior absence with *γράφοντες εἰρήκατε*
(“you said in writing”). The plural assigns the claim to his opponents.
Mistaking the report for assent would put Athanasius on Arius’s side.
The plural alone cannot identify his source as Arius’s letter.

At [Alexandria in 362](studies/02-hypostasis.md) the difficulty runs the
other way. The speakers can account for the difference between one and
three *hypostases* by distinguishing essence from personal subsistence.
Tertullian’s earlier Latin *tres unum sunt* sharpens the problem. The
local reading grants one essence. Supplying a technical noun for *tres*
would already decide a further question.

| Reading of “three hypostases” | Claim | Tertullian (`Tert25`) | Alexandria (`362`) |
| --- | --- | --- | --- |
| Three essences | `count(essences,three)` | OPPOSED | OPPOSED |
| Three personal subsistences | `count(hypostases,three)` | OPEN | SUPPORTED |

```sh
python3 -m casaubon.readings 'three hypostases' Tert25 362
```

Can a speaker endorse a quotation and still say more than it does?
In [Oration 31 §8](../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744)
Gregory of Nazianzus appeals to the Saviour’s words about procession
from the Father. Where [John 15:26](../sources/_texts/john-wh.txt#L681)
goes on to testimony, Gregory draws a conclusion from the source of
procession, *οὐ κτίσμα* (“no creature”). The printed text repeats the
verb of procession at that turn. The apparatus records its omission in *f*.

That boundary matters for [Constantinople, case 03](studies/03-constantinople.md).
The [`381` Spirit clause](../sources/03-constantinople/case.json#L15-L18)
grants `proceeds(spirit,father)` and `coworship(spirit)`. Neither yields
Gregory’s conclusion under these rules. In this fragment `created(spirit)`
is `OPEN`. Adding [`382`, the letter’s Trinitarian confession](../sources/03-constantinople/case.json#L21-L31)
makes it `OPPOSED` through the direct grant `!created(spirit)` in the
editorial paraphrase. Reading Gregory’s inference into the creed would
give that answer a step too soon. These passages leave the sequence of
the oration and the creed uncertain and establish no borrowing.

In Oration 27, [who may reason about God, and when?](history/reasoning-about-god.md)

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

At [Ephesus](studies/04-ephesus.md) the dispute over *Theotokos* turns
on the identity of the child. Cyril can affirm the title and deny that
Mary gave divinity its beginning. The model attributes human birth to
the Word through the identification of the child with the Word. The
question of divinity’s origin has a different predicate.

Cyril’s argument also attributes suffering to the Word in his humanity.
An earlier witness illustrates how much depends on the passage chosen.
In [Gregory’s Letter 101](studies/12-gregory.md) the catalog distinguishes
the capacity to suffer in flesh from the claim that suffering occurred.
The same care is needed in reading Gregory’s maxim about healing. The
claim that the Word assumed a human mind has its own grounds in the
letter. The maxim alone leaves that question open in the dialogue.

[Chalcedon in 451](studies/05-chalcedon.md) counts one subject and two
natures. Its exclusions give the union more content than the counts
alone could supply. That difference makes the next case intelligible.
In the [anathemas of 553](studies/06-one-nature.md), the denial of
fusion helps support one reading of “one incarnate nature” and defeats
another. The [three readings](language.md) can be tested separately.

## 680–787 · Whose act is it?

The [Exposition of Constantinople III](../sources/07-wills/README.md)
distinguishes two natural wills and describes their agreement. A count
of faculties leaves a further question about the acting subject. The
modern comparison below returns to that gap.

At [Nicaea II in 787](studies/08-images.md), the question of the
recipient of honour reveals another distinction. An act of veneration
concerns an image. The honour reaches the person it represents.
Substituting the image for the person in a predicate of suffering would
fail the type check. This is a limit of the vocabulary itself.

## 1439 · How many principles?

The [Latin witnesses](studies/13-procession.md) make the question at
[Florence](studies/09-florence.md) more precise. In the selected clause
of John 15:26 the Father is named. Exclusivity would require a further
premise. The Quicumque names Father and Son. Counting the two names
does not determine the number of principles. Augustine’s *unum
principium* and the Florentine formula bring that count into view.

The [worked example](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
isolates a limit of the inference. With *one principle* alone the
Son’s participation stays open. The wider interpretation of Augustine
specifies whom that one principle includes.

## 1994–2014 · What does a later agreement add?

The [1994 declaration in the Ephesus comparison](../sources/04-ephesus/README.md)
grants both Marian titles directly in its mapping. Reading backward
from that agreement would conceal why Cyril and the reply attributed
to Nestorius reach different results in the earlier exercise.

The [Cairo statement of 2014](studies/07-wills.md) also changes the
question a reader can answer. It keeps the two natural wills and adds
one personal will. The earlier fragment left that count open.

| Reading of “one will” | Claim | Constantinople III (`681`) | Cairo (`2014`) |
| --- | --- | --- | --- |
| Natural faculty | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| Will of the acting subject | `count(personalwills,one)` | OPEN | SUPPORTED |

```sh
python3 -m casaubon.readings 'one will' 681 2014
```

Alexandria and Cairo thus give two different answers to the opening
problem. In the Alexandrian account the speakers explain a difference
in usage. In the comparison with Cairo the later document also supplies
evidence that the earlier selection lacked.

## Two experiments outside the chronology

The [distributed proof](studies/10-premises.md) divides the grounds for
the title *Theotokos* between two speakers. The [counterpositions](studies/11-counterpositions.md)
introduce individual objections and trace the resulting clashes.
These constructed exchanges help identify which premise carries an
argument. Historical attribution still depends on the witnesses.
