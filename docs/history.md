# What counts as one? From Nicaea to Cairo

[Research guides](README.md) · [The type system](language.md) · [Studies by question](studies/README.md)

How could those who confessed one *hypostasis* at Alexandria accept
the account of those who confessed three? Once the parties explained
what they counted, one proved to be the number of essences and three
the number of personal subsistences. Could a distinction of senses
also reconcile one will with two?

The Cairo agreement ascribes one personal will to the acting subject
while counting two natural wills. The clauses selected from
Constantinople III likewise count two natural wills, but even when
we distinguish a personal will from a natural faculty, those clauses
leave the personal count undecided. Cairo thus shows us how someone
could affirm both counts without telling us that the council did.

How far we can carry an argument from one passage to another depends
on **who is speaking, what is being counted and to whom a predicate
belongs**.

The dates follow the [local source notes](../sources/README.md#reading-order). Each council or
agreement gives us a question to put to earlier and later witnesses
alike. The case numbers identify reproducible studies and imply no
order of composition or historical influence.

## 325–382 · Who affirms the words?

Why do we find *οὐκ ἦν*, “he was not,” in the creed of
[Nicaea in 325](studies/01-nicaea.md)? In case 01 these words express a claim
about the Son’s absence before generation that
[Arius to Eusebius of Nicomedia, §4](../sources/catalog.json#L18-L31)
affirms and the council quotes to condemn. Casaubon therefore
records the affirmation as `priorabsence(word)` for `Arius` and
the denial as `!priorabsence(word)` for
[`325`, Closing anathemas §2](../sources/01-nicaea/case.json#L14-L16).

Even the name at the head of a work can mislead us about the voice
we hear. Both *De decretis* headers name Athanasius and give chapters
41 and 42. Yet the sender who addresses
[the church at Nicomedia](history/nicomedia.md) in
[Greek 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
and [Latin 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
is Constantine. His account of the will in 1.3 turns on
[a disputed Greek ending](history/textual-limits.md).
After his farewell,
[Latin 1.17](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
closes with a notice about the transmission of two letters. The
notice leaves their original recipients unnamed.

Only the Greek continues to [2.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378),
where Constantine invokes conciliar agreement in a warning to
Theodotus. Since the warning leaves the content of that agreement
unstated, case 01 draws the claim that the Word shares the Father’s
essence, `sameessence(word,father)`, from the
[profession §1](../sources/01-nicaea/case.json#L8-L13).

When Athanasius does speak in his own name,
[whose claim follows?](history/countervoice.md) In
[*Against the Arians* I §11](../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
he introduces the claim of the Son’s prior absence with
*γράφοντες εἰρήκατε* (“you said in writing”). To take the report
for assent would put Athanasius on Arius’s side. The plural assigns
the claim to his opponents, though it cannot by itself identify his source
as Arius’s letter. In the second oration Athanasius disputes
[what Wisdom says about herself](history/made-and-begotten.md)
and in the third [what “one” means in the Son’s prayer](history/oneness.md).

How much can [Eusebius of Caesarea say by quotation alone](history/two-speakers.md)?

At [Alexandria in 362](studies/02-hypostasis.md) the difficulty runs
the other way. Where the same words concealed disagreement at Nicaea,
the difference between one and three *hypostases* seems to preclude
agreement. Yet each party accepts the other’s explanation. Those who
say one mean the essence that Father, Son and Spirit share, while
those who say three distinguish personal subsistences.

How much of that explanation can we recover from Tertullian’s
earlier Latin *tres unum sunt*? The local reading takes the unity
Tertullian describes as one essence. In Casaubon an exact count
excludes any other number for the same thing, so both passages
rule out three essences. The force of *tres* is another matter.

| Reading of “three hypostases” | Claim | Tertullian (`Tert25`) | Alexandria (`362`) |
| --- | --- | --- | --- |
| Three essences | `count(essences,three)` | OPPOSED | OPPOSED |
| Three personal subsistences | `count(hypostases,three)` | OPEN | SUPPORTED |

The speakers’ own explanation at Alexandria warrants our reading
of three *hypostases* as three personal subsistences. To supply the
same technical sense for *tres* would conceal the difference in the
second row. The selected Latin, as read here, neither establishes
that count nor rules it out. This is the force of OPEN throughout
these comparisons. It marks the limit of the selected passages and
rules, leaving Tertullian’s views beyond the excerpt undecided.

```sh
python3 -m casaubon.readings 'three hypostases' Tert25 362
```

Even when a speaker endorses the words he quotes, we have to ask
where the quotation ends and his own inference begins. In
[Oration 31 §8](../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744)
Gregory of Nazianzus appeals to the Saviour’s words about procession
from the Father. Where [John 15:26](../sources/_texts/john-wh.txt#L681)
goes on to speak of testimony, Gregory draws a conclusion about the
Spirit from the source of procession, *οὐ κτίσμα* (“no creature”).
The printed text repeats the verb of procession just where Gregory
passes from quotation to inference, though the apparatus records
the omission of the second occurrence in *f*.

If we took Gregory’s conclusion to follow wherever the procession
clause occurs, we would settle the question of the Spirit’s
createdness too soon at
[Constantinople, case 03](studies/03-constantinople.md).
The [`381` Spirit clause](../sources/03-constantinople/case.json#L15-L18)
grants procession from the Father, `proceeds(spirit,father)`, and
worship with Father and Son, `coworship(spirit)`. Even together
these premises leave `created(spirit)` `OPEN` under the present rules.
Adding
[`382`, the letter’s Trinitarian confession](../sources/03-constantinople/case.json#L21-L31)
changes the answer to `OPPOSED` because the editorial paraphrase
of the letter supplies the denial `!created(spirit)` directly. The
passages leave the relative order of the oration and the creed
uncertain and establish no borrowing.

Gregory explores the limits of such arguments across the orations.
Oration 27 asks [who may reason about God, and when](history/reasoning-about-god.md),
Oration 28 [what lies beyond our grasp](history/negative-language.md),
Oration 29 [when the Son was begotten](history/generation.md)
and [what the name “Father” implies](history/relational-language.md),
Oration 30 [whom the Son brings back](history/names.md)
and Oration 31 §29 [why the Spirit is called Lord](history/spirit-names.md).
Gregory’s argument in §12 invites comparison with
[Athanasius on “all things” in John 1:3](history/quotation-john.md).
At the close of Oration 31, [how far can an image take the argument?](history/image-model.md)

### Reading the passages offline

The [reader keys](../sources/_texts/first1k/README.md) open the
divisions of each local edition without adding documents or grants.
The last command replays the change of evidence in
[the dialogue](../sources/03-constantinople/dialogue.txt).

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
follow Loeschke and Heinemann (1918) for the Greek and Latin
*De decretis*, Bright (1884) for Athanasius and Mason (1899) for
Gregory. The two short oration excerpts are unchanged from Open
Greek and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The English renderings are tentative local glosses. Only local
files were consulted.

## 431–553 · Who was born, and in what respect?

At Alexandria one essence was common to three. For Cyril at
[Ephesus](studies/04-ephesus.md) it is the person who is one. The child
Mary bore is the Word. Since the Word is divine, does calling Mary
*Theotokos* commit Cyril to saying that she gave divinity its
beginning?

In Cyril’s argument as we reconstruct it, we can change the name
of the subject without changing the respect in which he was born.
If Mary bore the child in his humanity and the child is the Word,
then she bore the Word in his humanity. That human birth, together
with the Word’s divinity, establishes the title. Whether Mary gave
divinity its beginning calls for a different predicate. Cyril can
deny that she did and still call her *Theotokos*.

Who suffered? The question arises also in
[Athanasius’s account of the offering](history/incarnation-agency.md).
For Cyril, identifying the child with the Word allows him to attribute the child’s
suffering to the Word in his humanity, provided we have grounds
for saying that the child suffered. An earlier witness brings out
the force of that proviso. In its reading of
[Gregory’s Letter 101](studies/12-gregory.md)
the catalog distinguishes the capacity to suffer in the flesh
from the event itself. Knowing who could suffer still leaves us
to establish that he did.

What we can infer from Gregory’s maxim about healing likewise falls
short of what he himself affirms. A reader who isolates the maxim
in the dialogue leaves open whether the Word assumed a human mind,
a point Gregory expressly affirms elsewhere in the letter.

If we know who was born and who suffered, how much do we know
about the union of natures? [Chalcedon in 451](studies/05-chalcedon.md)
counts one subject and two natures. Under the present rules those
counts alone leave open both fusion and division, each of which
the council expressly excludes.

The force of the exclusions becomes clear in the
[anathemas of 553](studies/06-one-nature.md), where
“one incarnate nature” admits [three readings](language.md).
As a count of natures, one conflicts with two. On the second reading,
the phrase describes the union of the natures without fusion or division.
The very denial of fusion that helps establish this reading defeats
the third, on which the phrase means fusion itself.

## What happened to Cyril’s argument about the Eucharist?

Why did Christ take a child’s hand if his command could raise her?
For Cyril the touch helps explain the Eucharist. In the seventh century
Maximus the Confessor uses the same passage to discuss the number of
Christ’s activities. [Command and touch](history/command-and-touch.md)
traces the argument across four texts. The [reception of the Fathers](history/reception.md)
also asks when Leo’s words could authorize a formula of faith.

## 680–787 · Whose act is it?

When one subject acts in two natures, do we count wills by the
subject or by the natures? In the
[Exposition of Constantinople III](../sources/07-wills/README.md)
the human will follows the divine. The agreement of the two natural
wills presupposes their distinction. It is tempting to reason that
since the acting subject is one, his personal will must also be one.
Under the rules used here that inference needs a further premise.
What, then, can we hear in [Gregory’s reading of the prayer about the cup](history/speech-and-will.md)?

At [Nicaea II in 787](studies/08-images.md) the question shifts from
the agent to the recipient of honour. When someone venerates an
image, the honour reaches the person represented. Does that allow
us to speak of the image and the person as Cyril spoke of the child
and the Word? Cyril could change the name of the subject because
the child and the Word are one person. Representation gives us no
such identity. Substituting the image for the person in a predicate
of suffering would fail the type check before we could even ask what
the council affirmed.

## 1439 · How many principles?

For Cyril, the child and the Word are two names for one person.
Can two distinct persons count as one principle? The
[Latin witnesses](studies/13-procession.md) bring that question at
[Florence](studies/09-florence.md) into focus by taking us back to
John 15:26. Where Gregory drew a conclusion about the Spirit,
we are asking what follows about the source of procession.

The selected clause names the Father, but to take him as the
exclusive source would require a further premise. Even the
Quicumque, which names both Father and Son, leaves the number of
principles undecided.

Augustine’s *unum principium* and the Florentine formula give us
the count of one. Can we reason back from the count to the names?
In the
[worked example](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
the Son’s participation stays open as long as we have only
*one principle*. Our reading of the wider passage in Augustine
identifies Father and Son together as that one principle.

## 1994–2014 · What does a later agreement add?

Agreement on a title can likewise leave its grounds in doubt.
Our reading of the
[1994 declaration in the Ephesus comparison](../sources/04-ephesus/README.md)
grants both Marian titles, *Theotokos* and *Christotokos*, directly.
Beginning there would obscure the difference between Cyril and the
reply attributed to Nestorius. For Cyril, identifying the child
with the Word makes it possible to derive *Theotokos*. The selected
reply leaves the title open because it does not establish that Mary
bore the Word in his humanity.

The [Cairo statement of 2014](studies/07-wills.md) affirms two natural
wills and one personal will. How much of that account could we
already justify from Constantinople III? Each column gives the
answers from one document read on its own.

| Reading of “one will” | Claim | Constantinople III (`681`) | Cairo (`2014`) |
| --- | --- | --- | --- |
| Natural faculty | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| Will of the acting subject | `count(personalwills,one)` | OPEN | SUPPORTED |

Both witnesses count two natural faculties and so rule out a single
natural will. Moving down the council’s column changes only the
question. Once we ask about the will of the acting subject, the
answer is OPEN. To reach SUPPORTED we have to move across the row,
keeping the question fixed while changing the evidence. Cairo
supplies the count of one personal will directly.

```sh
python3 -m casaubon.readings 'one will' 681 2014
```

The two tables look alike. In each, the witnesses agree in excluding
one proposed count and only the later witness supplies the other.
At Alexandria, though, the parties themselves explain how one and
three can agree. Cairo shows how one and two can agree within its
own account of the will. Reading the whole account back into
Constantinople III would attribute to the council a premise that
we owe to Cairo.

## Two experiments outside the chronology

What difference does it make to keep track of who supplied each
premise? In the [distributed proof](studies/10-premises.md) the grounds for
*Theotokos* are divided between two speakers. By pooling their
premises they can establish a title that neither can prove alone. The
[counterpositions](studies/11-counterpositions.md) turn the question around.
By introducing one objection at a time we can trace each clash
to the particular claim that provokes it.

These constructed exchanges let us isolate the premise on which an
argument turns. To say who held it we have to return to the witnesses.
Cairo can show us how to affirm one personal will alongside two
natural wills. It cannot speak for Constantinople III.
