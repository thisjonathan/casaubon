# What counts as one? From Nicaea to Cairo

[Research guides](README.md) · [The type system](language.md) · [Studies by question](studies/README.md)

At Alexandria in 362, bishops heard some Christians confess one
*hypostasis* and others three. According to Athanasius, each party
accepted the other’s explanation. If both had been counting the
same thing, one of them would have had to give way.

Could a distinction of senses also reconcile one will in Christ
with two? The Cairo agreement of 2014 shows how both counts can stand.
Whether the bishops at Constantinople III had already given that
answer depends on what we can attribute to them. Even the presence
of a few familiar words in a creed can mislead us.

The dates follow the [local source notes](../sources/README.md#reading-order).
Case numbers identify studies we can replay in Casaubon. Neither
sequence tells us who read whom.

## 325–382 · Who affirms the words?

To find what the bishops at [Nicaea in 325](studies/01-nicaea.md)
affirmed about the Son, we have to distinguish two voices in their
creed. The words *οὐκ ἦν*, “he was not,” occur also in
[Arius to Eusebius of Nicomedia, §4](../sources/catalog.json#L18-L31).
Arius says the Son did not exist before the Father begot him.
The bishops quote that claim to condemn it. Case 01 records
`priorabsence(word)` for `Arius` and marks the denial with
`!` in `!priorabsence(word)` for
[`325`, Closing anathemas §2](../sources/01-nicaea/case.json#L14-L16).

Even the name at the head of a work can mislead us. Both *De decretis*
headers name Athanasius and give chapters 41 and 42, yet the sender
who addresses [the church at Nicomedia](history/nicomedia.md) in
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
unstated, case 01 draws the claim that the Word, God’s Son,
shares the Father’s essence, `sameessence(word,father)`, from the
[profession §1](../sources/01-nicaea/case.json#L8-L13).

Even when Athanasius writes in his own name,
[whose claim follows?](history/countervoice.md) In
[*Against the Arians* I §11](../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
he introduces the claim of the Son’s prior absence with *γράφοντες εἰρήκατε*
(“you said in writing”). The plural assigns the claim to his
opponents without identifying his source as Arius’s letter.
[Eusebius of Caesarea](history/two-speakers.md) claims to refute
Marcellus by quotation alone, yet his introduction tells us what
Marcellus meant to disprove.

In his second oration Athanasius disputes
[what Wisdom says about herself](history/made-and-begotten.md).
In the third, even knowing who speaks leaves a difficulty about
[what “one” means in the Son’s prayer](history/oneness.md).
If the Son asks that believers be one as he and the Father are one,
must they too share the Father’s essence? Athanasius distinguishes
the unity believers can acquire in disposition from the unity the
Son has by nature.

At [Alexandria in 362](studies/02-hypostasis.md) the speakers
themselves distinguish two senses of *hypostasis*. Those who say
one mean what Father, Son and Spirit share, the divine essence.
Those who say three count the persons themselves, or personal
subsistences. Accepting the other party’s explanation need not mean
adopting its vocabulary.

Tertullian’s earlier Latin *tres unum sunt* puts both numbers
side by side. His gloss on John 10:30 gives us reason to take
*unum* as unity of substance. Does *tres* give us equal reason
to supply the noun *persons*?

| Reading of “three hypostases” | Claim | Tertullian (`Tert25`) | Alexandria (`362`) |
| --- | --- | --- | --- |
| Three essences | `count(essences,three)` | OPPOSED | OPPOSED |
| Three personal subsistences | `count(hypostases,three)` | OPEN | SUPPORTED |

Both passages as read here give one essence. Since Casaubon treats
these counts as exact, one essence rules out three essences
without telling us how many persons share it. At Alexandria the
speakers supply that second count. For Tertullian the count of
three persons remains OPEN. Here and throughout,
OPEN means that the selected passages and rules warrant neither
the claim nor its denial. Taking *tres* itself to count personal
subsistences would turn OPEN into SUPPORTED. Tertullian’s views
beyond the excerpt remain a separate question.

```sh
python3 -m casaubon.readings 'three hypostases' Tert25 362
```

On the Alexandrian account the Spirit shares the one divine
essence. What reason does Gregory of Nazianzus give for excluding
the Spirit from the ranks of creatures? In
[Oration 31 §8](../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L744)
he quotes the Saviour on the Spirit’s procession from the Father.
Where [John 15:26](../sources/_texts/john-wh.txt#L681)
goes on to speak of testimony, Gregory draws a conclusion about the
Spirit from the source of procession, *οὐ κτίσμα* (“no creature”).
The printed text repeats the verb of procession just where Gregory
passes from quotation to inference, though the apparatus records
the omission of the second occurrence in *f*.

Does the creed of [Constantinople, case 03](studies/03-constantinople.md),
give us Gregory’s conclusion along with the clause he quotes?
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

In Oration 31 §12 Gregory concedes that *if* the Spirit came into
being, it was through Christ. As in
[Athanasius on “all things” in John 1:3](history/quotation-john.md),
the question is who belongs among the things that came into being.
In §29 Gregory argues from the names the Spirit shares with God
as he explains [why the Spirit is called Lord](history/spirit-names.md).

Elsewhere Gregory asks [what the name “Father” implies](history/relational-language.md)
in Oration 29 and distinguishes the Son’s titles in Oration 30 by
asking [whom the Son brings back](history/names.md). His opening
orations set limits to the inquiry. Oration 27 considers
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
*De decretis*, Bright (1884) for Athanasius and Mason (1899) for
Gregory. The two short oration excerpts are unchanged from Open
Greek and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The English renderings are tentative local glosses. Only local
files were consulted.

## 431–553 · Who was born, and in what respect?

At Alexandria in 362 the speakers distinguished the three persons
from the one essence they share. For Cyril of Alexandria at
[Ephesus](studies/04-ephesus.md) the difficulty lies in recognising
one person under two names. Mary’s child is the Word, the divine
Son. If Cyril calls Mary *Theotokos*, Mother of God, must he
concede that she gave divinity its beginning?

On our reading of Cyril, changing the name of the person Mary
bore leaves the manner of his birth untouched. She bore the child
in his humanity, so she bore the Word in his humanity. His divinity
explains the title. Cyril can deny that Mary brought that divinity
into being.

The same distinction lets Cyril say that the Word suffered in his
humanity if the child suffered in his humanity. The question of who
suffered also arises in
[Athanasius’s account of the offering](history/incarnation-agency.md).
But what establishes the event? In [Gregory’s Letter 101](studies/12-gregory.md)
the words the catalog singles out describe a capacity to suffer in
the flesh. The editor relies on the wider letter for the claim that
Christ did suffer.

Gregory’s maxim about healing poses a similar problem. Whatever
the Word does not take on remains unhealed. Under the dialogue’s rules
this maxim alone leaves open whether the Word took on a human mind.
Elsewhere in the letter Gregory affirms that he did.

Even a full account of what happened to one person leaves us
to explain how humanity and divinity belong to him.
[Chalcedon in 451](studies/05-chalcedon.md) counts one subject and
two natures. Under the rules used here those counts alone leave
open whether the natures blend beyond distinction or Christ divides
into two subjects. The council expressly excludes both fusion and
division.

In the [anathemas of 553](studies/06-one-nature.md) those same
exclusions help us decide whether “one incarnate nature” can
stand alongside two natures. Of the [three readings](language.md),
only one makes the numeral decisive. An exact count of one nature
conflicts with two. If *one* describes how the natures are united,
the council’s rejection of fusion helps us make the case for union
without fusion or division. If the phrase means fusion itself,
the very same rejection defeats it.

It is one thing to distinguish the two natures in a confession
of faith. How would we recognise both in a single gesture?

## What happened to Cyril’s argument about the Eucharist?

Christ takes a dead girl by the hand and commands her to rise.
“He shews that there was one kindred operation through both.”
So reads the English translation of Cyril’s *Commentary on John*
excerpted in the local collection (book IV, on John 6:53,
pp. 418–419).
For his argument about the Eucharist, much depends on *both*.
If the command alone raised the girl, what could her recovery
tell us about the flesh the communicant receives? If even a touch
of Christ’s hand gives life, what might one expect from receiving
his body?

Seventh-century readers had a different reason to scrutinise
the wording. Could Leo’s words
[authorize a formula of faith](history/reception.md) that counted
two activities when the passage itself never said “two”? Cyril
does give a number. While *both* refers to command and touch,
*one* qualifies the operation, or activity, at work through them.

[Command and touch](history/command-and-touch.md) traces the use
of Cyril’s words in four works attributed to Maximus the Confessor.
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

On either reading the same person commands the girl to rise and
reaches for her hand. Does it follow that he has one will?
At Alexandria we began with one essence and had to ask how many
persons share it. Here we begin with one person and ask how many
capacities for willing he has by virtue of his two natures.

In the [Exposition of Constantinople III](../sources/07-wills/README.md)
the bishops count two natural activities. They also give a separate
count of two natural wills, one human and one divine. In saying
that the human will follows the divine they distinguish the very
wills whose agreement they affirm. To infer that the one person
who acts has one *personal* will would take a further premise
under the rules used here.

In [Gregory’s reading of the prayer about the cup](history/speech-and-will.md)
the Son asks to be spared, yet asks that the Father’s will prevail.
The prayer distinguishes the speaker from the Father he addresses
without settling how many capacities for willing the Son himself has.

At [Nicaea II in 787](studies/08-images.md) the question shifts from
the agent to the recipient of honour. Honour paid to an image reaches
the person it depicts. Could we then exchange their names as Cyril
exchanged the names of Mary’s child and the Word? Representation gives us
no such identity. Asking whether the image suffered in the flesh
puts an image where Casaubon requires a person, so the question
fails the type check before we can consult the council.

## 1439 · How many principles?

Two names can belong to one person, as Cyril argued. Could two
distinct persons count as one source? At [Florence](studies/09-florence.md)
Father and Son together form one principle of the Spirit’s eternal
origin. The [Latin witnesses](studies/13-procession.md) help us
separate the names from the count.

Where Gregory asked what John 15:26 tells us about the Spirit,
we can ask what it tells us about his source. The clause names
the Father. To say the Father alone would take a further premise.
Even the Latin creed known as the Quicumque, which names both
Father and Son, leaves the number of principles undecided.

Augustine’s *unum principium* gives the same count as the Florentine
formula. Can we recover the names from the number? In the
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

When the bishops at Constantinople III say that Christ’s human
will follows his divine will, can we take that agreement to mean
“one will”? To see what the [Cairo statement of 2014](studies/07-wills.md)
adds, we can try both senses of the phrase against each document
on its own.

| Reading of “one will” | Claim | Constantinople III (`681`) | Cairo (`2014`) |
| --- | --- | --- | --- |
| Natural faculty | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| Will of the acting subject | `count(personalwills,one)` | OPEN | SUPPORTED |

Both witnesses exclude one natural will because each counts two,
one for each nature. In the council’s column that objection falls
away as soon as we ask about the will of the acting subject.
The selected clauses tell us that one person acts, yet leave
the number of personal wills open. Cairo §8 supplies that count
directly, attributing one personal will to the person who acts.

```sh
python3 -m casaubon.readings 'one will' 681 2014
```

In both tables only the later witness supplies the count in the
second row. At Alexandria the parties themselves explain how one
and three can stand together. Cairo reconciles one and two within
its own account of Christ’s will. Reading that reconciliation back
into Constantinople III would give the council a premise we owe
to Cairo.

## Two experiments outside the chronology

In the [distributed proof](studies/10-premises.md) two invented
speakers supply different parts of the argument for *Theotokos*.
Only by pooling their premises can they show that Mary bore the
Word in his humanity and so establish the title. The
[counterpositions](studies/11-counterpositions.md) introduce one
objection at a time to isolate the claim that provokes each clash.

Had we simply combined the two replies at Alexandria, we could
have shown how one essence and three persons fit together. To say
that the speakers agreed, we need the detail Athanasius preserves.
Each heard the other’s explanation and accepted it.
