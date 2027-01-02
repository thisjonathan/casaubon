# What counts as one? From Nicaea to Cairo

[Research guides](README.md) · [The type system](language.md) · [Studies by question](studies/README.md)

At Alexandria in 362, bishops heard some Christians confess one
*hypostasis* and others three. Those who said *one* meant the
divine essence, or nature. Those who said *three* counted the
persons who share it, the Father, the Son, and the Holy Spirit.
If both parties had been counting the same thing, one would have
had to give way. According to Athanasius, each accepted the
other’s explanation.

Could the distinction between nature and person also reconcile
one will in Christ with two? The Cairo agreement of 2014 speaks
of one personal will in Christ and two natural wills, one human
and one divine. How much of that distinction can we attribute
to the bishops who met at Constantinople in 680–681?

Before we credit a council with an argument, we need to know
which claims the bishops endorsed. At Nicaea, for instance,
the bishops included in their creed a claim they rejected.

The dates follow the [local source notes](../sources/README.md#reading-order).
Case numbers identify studies we can replay in Casaubon. Neither
sequence tells us who read whom.

## 325–382 · Who affirms the words?

The creed of [Nicaea in 325](studies/01-nicaea.md) contains the
words *οὐκ ἦν*, “he was not,” which also occur in
[Arius to Eusebius of Nicomedia, §4](../sources/catalog.json#L18-L31).
Arius says the Son did not exist before the Father begot him.
The bishops quote that claim to condemn it. In case 01 the name
`word` stands for the Son. We record `priorabsence(word)` for
`Arius`. For [`325`, Closing anathemas §2](../sources/01-nicaea/case.json#L14-L16),
we prefix the claim with `!` to mark the council’s denial,
`!priorabsence(word)`.

To identify the sender of a letter quoted in *De decretis*,
we have to read past the heading. The Greek and Latin editions
both name Athanasius and give chapters 41 and 42.
The greeting to [the church at Nicomedia](history/nicomedia.md) in
[Greek 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
and [Latin 1.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
identifies Constantine as the sender. Whether the word for
*divided* in 1.3 describes the will or creation turns on
[a disputed Greek ending](history/textual-limits.md).
After his farewell,
[Latin 1.17](../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
closes with a notice about the transmission of two letters. The
notice leaves their original recipients unnamed.

Only the Greek continues to [2.1](../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378),
where Constantine invokes conciliar agreement in a warning to
Theodotus. Since the warning leaves the content of that agreement
unstated, case 01 draws the claim that the Word, God’s Son,
shares the Father’s essence, `sameessence(word,father)`, from the Nicene
[profession §1](../sources/01-nicaea/case.json#L8-L13).

When Athanasius himself repeats the words about the Son’s prior
absence, [whose claim is he reporting?](history/countervoice.md) In
[*Against the Arians* I §11](../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
he introduces the claim with *γράφοντες εἰρήκατε*
(“you said in writing”). The plural assigns the claim to his
opponents without identifying his source as Arius’s letter.

A critic can also tell us how to read the words he quotes.
[Eusebius of Caesarea](history/two-speakers.md) claims to refute
Marcellus by quotation alone. Yet it is Eusebius who tells us
that Marcellus meant to disprove the claim that the Son came
to be before the ages.

In the second oration of *Against the Arians*, Athanasius
distinguishes [what Wisdom says about herself](history/made-and-begotten.md)
in Proverbs from what a reader might infer. In his view, to say
that the Lord created her need not mean that she is a creature.
In the third oration the difficulty concerns
[what “one” means in the Son’s prayer](history/oneness.md).
If the Son asks that believers be one as he and the Father are one,
must they too share the Father’s essence? Athanasius distinguishes
the unity believers can acquire in disposition from the unity the
Son has by nature.

At [Alexandria in 362](studies/02-hypostasis.md) the speakers
themselves explained what they counted. Accepting that the three
persons, or personal subsistences, share one essence did not
require them to use *hypostasis* in the same sense.

How much of that distinction can we find in Tertullian’s earlier
Latin? His *tres unum sunt* (the three are one) puts both numbers
side by side. His gloss on John 10:30 gives us reason to take
*unum* as unity of substance. Does *tres* give us equal reason
to supply the noun *persons*?

| Reading of “three hypostases” | Claim | Tertullian (`Tert25`) | Alexandria (`362`) |
| --- | --- | --- | --- |
| Three essences | `count(essences,three)` | OPPOSED | OPPOSED |
| Three personal subsistences | `count(hypostases,three)` | OPEN | SUPPORTED |

We take both passages to affirm one essence. That exact count
rules out three essences (OPPOSED) without telling us how many
persons share it. The Alexandrian account supplies the count of
three personal subsistences (SUPPORTED). OPEN in Tertullian’s
column means that the selected passage and rules warrant neither
that claim nor its denial. Taking *tres* itself to count personal
subsistences would turn OPEN into SUPPORTED.
Tertullian’s views beyond the excerpt remain a separate question.

```sh
python3 -m casaubon.readings 'three hypostases' Tert25 362
```

On the Alexandrian account the Spirit shares the one divine
essence. What reason does Gregory of Nazianzus give for excluding
the Spirit from the ranks of creatures? In
[Oration 31 §8](../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744)
he quotes the Saviour on the Spirit’s procession from the Father.
Where [John 15:26](../sources/_texts/john-wh.txt#L681)
goes on to speak of testimony, Gregory argues that because the
Spirit proceeds from the Father, the Spirit is
*οὐ κτίσμα* (“no creature”).
The printed text repeats the verb of procession just where Gregory
passes from quotation to inference, though the apparatus records
the omission of the second occurrence in *f*.

Does the creed of [Constantinople in 381](studies/03-constantinople.md)
give us Gregory’s conclusion along with the clause he quotes?
We can compare the oration and the creed even though the passages
leave their relative order uncertain and establish no borrowing.
In case 03 the [`381` Spirit clause](../sources/03-constantinople/case.json#L15-L18)
grants procession from the Father, `proceeds(spirit,father)`, and
worship with Father and Son, `coworship(spirit)`. Even together
these premises leave `created(spirit)` `OPEN` under the present rules.
The answer changes to `OPPOSED` when we add the synodal letter
of the following year. Our paraphrase of the
[letter’s Trinitarian confession (`382`)](../sources/03-constantinople/case.json#L21-L31)
supplies the denial `!created(spirit)` directly.

In Oration 31 §12 Gregory concedes that *if* the Spirit came into
being, it was through Christ. As in
[Athanasius on “all things” in John 1:3](history/quotation-john.md),
the question is who belongs among the things that came into being.

In §29 Gregory argues for the Spirit’s divinity from the names
the Spirit shares with God. To see [why the Spirit is called Lord](history/spirit-names.md),
we need to distinguish *Spirit of the Lord* from *itself Lord*.
In Oration 29 Gregory asks [what the name “Father” implies](history/relational-language.md)
about the Son. In Oration 30 we can compare two
of the Son’s titles by asking [whom the Son brings back](history/names.md)
as Resurrection and whom he brings back as Shepherd.

How much can we learn about God from such language?
In the opening orations Gregory sets limits to the inquiry.
Oration 27 considers
[who may reason about God, and when](history/reasoning-about-god.md)
and Oration 28 [what lies beyond our grasp](history/negative-language.md).
Those limits come into play when Gregory asks in Oration 29
[when the Son was begotten](history/generation.md)
and at the close of Oration 31
[how far an image can take the argument](history/image-model.md).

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
*De decretis*, Bright (1884) for Athanasius, and Mason (1899) for
Gregory. The two short oration excerpts are unchanged from Open
Greek and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The English renderings are tentative local glosses. Only local
files were consulted.

## 431–553 · Who was born, and in what respect?

At Alexandria in 362 the speakers distinguished the three persons
from the one essence they share. In Cyril of Alexandria’s letter
accepted at [Ephesus in 431](studies/04-ephesus.md), the difficulty
lies in recognising one person under two names. Mary’s child is
the Word, the divine Son. If Cyril calls Mary *Theotokos*, Mother
of God, must he concede that she gave divinity its beginning?

On our reading of Cyril, changing the name of the person Mary
bore leaves the manner of his birth untouched. She bore the child
in his humanity, so she bore the Word in his humanity. His divinity
explains the title. Cyril can deny that Mary brought that divinity
into being.

The same distinction lets Cyril say that the Word suffered in his
humanity if the child suffered in his humanity. Two earlier
passages show why we might hesitate over such an attribution.
In [Athanasius’s account of the offering](history/incarnation-agency.md)
the body dies, yet Athanasius names the Word as the sufferer.
In [Gregory’s Letter 101](studies/12-gregory.md) the question is
whether the words we cite establish that Christ suffered at all.
The passage the catalog singles out describes a capacity to suffer
in the flesh. The editor relies on the wider letter for the claim
that Christ did suffer.

Gregory’s maxim about healing poses a similar problem. Whatever
the Word does not take on remains unhealed. Under the dialogue’s rules
this maxim alone leaves open whether the Word took on a human mind.
Elsewhere in the letter Gregory affirms that he did.

Even if we grant that Christ took on a complete human nature,
we still have to explain how humanity and divinity belong to
one person. [Chalcedon in 451](studies/05-chalcedon.md) counts
one subject and two natures. Under Casaubon’s rule for exact
counts, one subject rules out two subjects, and two natures
rule out one nature.

Does counting one Son already exclude division? In Casaubon
we distinguish claims about how the natures are united from
claims about their number or the number of subjects. The counts
alone leave both division and fusion open. We can deny both
because the council’s final confession expressly excludes
dividing the Son and blending the natures beyond distinction.

In the [anathemas of Constantinople II in 553](studies/06-one-nature.md)
those same exclusions help us decide whether “one incarnate nature” can
stand alongside two natures. Of the [three readings](language.md),
only one makes the numeral decisive. An exact count of one nature
conflicts with two. If *one* describes how the natures are united,
we can cite the council’s affirmation of union together with its
rejection of fusion and division. If the phrase means fusion itself,
the council expressly rules it out.

How would we recognise both natures in a single gesture?
That question takes us back to a story Cyril told his readers
for quite a different reason.

## What happened to Cyril’s argument about the Eucharist?

In his *Commentary on John* (book IV, on John 6:53), Cyril recalls
how Christ took a dead girl by the hand and commanded her to rise.
The English translation excerpted here (pp. 418–419) reads
“He shews that there was one kindred operation through both.”
By saying *both*, Cyril gives the touch a share in restoring life.
The girl’s recovery can thus illustrate the power of the very
flesh that communicants receive in the Eucharist.

Seventh-century readers debated how many activities to ascribe
to Christ. What authority could they find for a particular
number in earlier writers? Cyrus of Phasis reports that he
found two activities in Leo’s letter to Flavian. In the English
translation Leo says that each form does what is proper to it
in cooperation with the other. Even if we take the two forms to
be Christ’s humanity and divinity, we still need a reason to
count a distinct source of action for each. Could
[Leo’s wording authorize a formula of faith](history/reception.md)
that said “two” when the translated clause does not?

Cyril gives a number. *One* qualifies the operation, or activity,
at work through command and touch. What did his seventh-century
reader Maximus the Confessor take that operation to include?
The [dispute over whether Maximus changed his reading of Cyril](history/command-and-touch.md)
turns on four works attributed to him.

On Hans van Loon’s account, Maximus at first took Cyril to
include the human act of reaching for the girl along with
the divine activity of giving life. Later he understood Cyril to
mean the divine power alone, exercised through both command and
touch. On the rival reading Maximus understood him that way all
along. Both accounts allow that Maximus recognised a human act
in the movement of the hand. To establish a change of mind we
would need to show that in his early works he understood Cyril’s
*one* to include that act.

## 680–787 · Whose act is it?

On either reading of Maximus the same person commands the girl
to rise and reaches for her hand. Does it follow that he has
one will? At Alexandria the speakers distinguished the persons
from the nature they share. Here we begin with one person and
ask how many capacities for willing he has by virtue of his
two natures.

In the [Exposition of Constantinople III](../sources/07-wills/README.md)
(680–681) the bishops count two natural activities. They give a separate
count of two natural wills, one human and one divine. In saying
that the human will follows the divine they distinguish the very
wills whose agreement they affirm. To infer that the one person
who acts has one *personal* will would take a further premise
under the rules used here.

We can put the council’s question about natural wills to a much
earlier passage. In [Gregory’s reading of the prayer about the cup](history/speech-and-will.md)
the Son asks to be spared, yet asks that the Father’s will prevail.
The prayer distinguishes the speaker from the Father he addresses
without settling how many capacities for willing the Son himself has.

At [Nicaea II in 787](studies/08-images.md) the question shifts from
the agent to the recipient of honour. Honour paid to an image reaches
the person it depicts. Could we then exchange their names as we
exchanged the names of Mary’s child and the Word in Cyril’s argument?
Representation gives us no such identity. Asking whether the image
suffered in the flesh puts an image where Casaubon requires a
person, so the question fails the type check before we can consult
the council.

## 1439 · How many principles?

In Cyril’s argument two names belong to one person. At
[Florence in 1439](studies/09-florence.md) the Father and the Son
are distinct persons, yet together they form one principle of
the Spirit’s eternal origin. How much of this account can we
recover from the [Latin witnesses](studies/13-procession.md)
if we read each on its own?

Gregory asked what the Spirit’s procession from the Father tells
us about the Spirit. If we turn to the Latin of John 15:26 to
ask who the source is, we find the Father named. To say the
Father alone would take a further premise.
Even the Latin creed known as the Quicumque, which names both
Father and Son, leaves the number of principles undecided.

Augustine’s *unum principium* gives the same count as the later
Florentine formula. Can we recover the names from the number? In the
[worked example](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
the Son’s participation stays open as long as we have only
*one principle*. It takes the surrounding argument in Augustine
to identify Father and Son together as that one principle.

## 1994–2014 · What does a later agreement add?

A later agreement can make an earlier argument hard to see. The
[1994 declaration in the Ephesus comparison](../sources/04-ephesus/README.md)
gives Mary both titles directly, *Theotokos* (Mother of God) and
*Christotokos* (Mother of Christ). Cyril’s argument for *Theotokos*
turned on whom Mary bore. The selected reply attributed
to Nestorius accepts *Christotokos* but leaves *Theotokos* open.
It lacks the premise that Mary bore the Word in his humanity.

The [Cairo statement of 2014](studies/07-wills.md) brings us
back to the distinction between natural and personal wills.
Constantinople III says that Christ’s human will follows his
divine will. Does that agreement entitle us to speak of “one will”?
We try each sense of the phrase against each document separately.

| Reading of “one will” | Claim | Constantinople III (`681`) | Cairo (`2014`) |
| --- | --- | --- | --- |
| Natural faculty | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| Will of the acting subject | `count(personalwills,one)` | OPEN | SUPPORTED |

Both documents count two natural wills, one for each nature.
Cairo §8 goes further by attributing one personal will to the
acting subject. The selected council clauses tell us that one
person acts, yet leave the number of personal wills open.

```sh
python3 -m casaubon.readings 'one will' 681 2014
```

At Alexandria the parties themselves explained how one and three
could stand together. If we credited Constantinople III with
reconciling one will and two, we would be giving the council
a premise that only Cairo supplies in this comparison.

## Two experiments outside the chronology

What happens when we let one speaker supply a premise another
lacks? In the [distributed proof](studies/10-premises.md) two invented
speakers supply different parts of the argument for *Theotokos*.
Only by pooling their premises can they show that Mary bore the
Word in his humanity and so establish the title.

In the [counterpositions](studies/11-counterpositions.md) we
introduce one objection at a time to isolate the claim that
provokes each clash. Only in the case of Arius do we take the
objection directly from an opponent’s letter.

Had we simply combined the two replies at Alexandria, we could
have shown how one essence and three persons fit together. To say
that the speakers agreed, we need the detail Athanasius preserves.
Each heard the other’s explanation and accepted it.
