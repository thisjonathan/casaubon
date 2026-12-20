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

The words *οὐκ ἦν*, “he was not,” appear both in the letter of Arius and
in the anathema at [Nicaea in 325](studies/01-nicaea.md).
In the letter they belong to the writer’s claim about the Son before
generation. In the anathema the council quotes a position it condemns.
The mapping therefore gives the same proposition opposite signs.
Even a perfect concordance would leave the speaker’s attitude to be explained.

[Who speaks to Nicomedia in *De decretis*?](history/nicomedia.md)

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

What if the term seems clear but the passage remains silent?
[Constantinople in 381 and the letter of 382](studies/03-constantinople.md)
provide a control. The creed’s shared worship does not, under these rules,
settle whether the Spirit is created. The letter supplies the denial.
Here it takes another witness to change the answer.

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
