# Ephesus · Whom did Mary bear, and who suffered?

In the closing lines of his second letter to Nestorius, Cyril of
Alexandria defends a title for Mary that seems to invite the very
conclusion he rules out. He calls her [*Theotokos*](../glossary/theology.md#theotokos),
Mother of God. If a mother gives her child life, how can Cyril deny
that the Son of God owes his divinity to Mary?

In this letter the Word is a name for the Son of God. Suppose we
agree that the Word is God and that Mary bore a child. Nothing so
far connects the two statements. On the reading examined here,
Cyril supplies the missing premise when he identifies Mary’s child
with the Word. If the child was born of Mary as a human being, we
can now say that **the Word was born of Mary as a human being**.
Since the one she bore is God, the title Mother of God identifies
her son without making her the source of his divinity.

We can see how much depends on that identification by trying to do
without it. An editor who names the Word directly as the one born of
Mary can still account for her title. Yet if the account of the
passion, the suffering and death of Jesus, names only the child as
sufferer, the editor has lost the reason for saying that the Word
suffered in the flesh. One identification warrants [both conclusions](#does-the-same-subject-carry-over-to-the-passion).

Nestorius’s reply illustrates the limits of agreement about the
Word’s divinity. The premises selected from the reply leave Mary’s
title undecided because they supply neither the child’s human birth
from Mary nor his identity with the Word.

The local catalog supplies four excerpts with English glosses. For
the wider arguments we rely on the [case notes](../../sources/04-ephesus/README.md#L3-L10)
and the [case mapping](../../sources/04-ephesus/case.json) that records
the premises an editor takes from each passage. The notes distinguish
Cyril’s second letter, which the council received, from the condemned
reply in the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm).
For the comparison with Athanasius we can read the Greek directly in
the local XML. External links identify sources. No external edition
was consulted for this study.

## 431 · Cyril’s second letter to Nestorius

[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)  
**Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local gloss** · Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

If *Theotokos* meant that Mary brought divinity into existence,
Cyril’s explanation would count against the title. In the clause
containing τὴν ἀρχὴν τοῦ εἶναι he denies that the Word’s divinity
took its beginning from Mary. Reading the title as a statement about
whom she bore avoids that objection, but the clause alone gives us
no reason to affirm it.

Casaubon calls a premise that the editor accepts directly from a
reading a *grant*. A grant can affirm a claim or deny it. The catalog
reports access only to the indexed passage and links it to one signed
grant, `!originates(mary,divine)`. The initial `!` marks the denial.

Although Cyril discusses the title, the
[editorial reconstruction](../../sources/README.md#where-the-interpretation-enters)
leaves it out of the grants so that we can see what would warrant it.
The wider reading of [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
supplies the child’s human birth from Mary, his identity with the Word
and the Word’s divinity. To follow the argument, distinguish the person
who was born from the respect in which he was born, here his humanity.
In `born(Person,Person,Nature)` the three places give the child, the
mother and that respect, in order. Of the two
[rules](../../casaubon/corpus.py#L68-L77) we need, the first changes
the name in the child’s place while leaving the other two places alone.

1. **birth** combines `sameperson(child,word)` with `born(child,mary,human)`
   to obtain `born(word,mary,human)`. We can now name the Word as the
   one born of Mary while keeping the birth human.
2. **title** combines that birth with `god(word)` to obtain
   `theotokos(mary)`. The divinity of the one born warrants the title
   even as the separate denial `!born(word,mary,divine)` remains in force.

The second use of the identification comes in §2,
[Cyril II, suffering](../../sources/04-ephesus/case.json#L16-L19).
Here the editor starts from the child’s human suffering,
`suffered(child,human)`. As at the birth, we can change the name
without changing the respect. In
[`suffered(Person,Nature)`](../../casaubon/corpus.py#L37-L43) the first
place names the sufferer and the second tells us in what respect he
suffered. The rule **passion** thus gives us `suffered(word,human)`,
that the Word suffered in the flesh. The editor separately grants
`!suffered(word,divine)`, denying that he suffered in his divinity.
These two rules for birth and suffering exhaust the uses of the
identification here. Neither lets us reason backwards from the Word
to the child.

Another way to explain why the Word can be said to suffer starts
with the body that suffered. How far would that argument take us
towards Mary’s title?

## Athanasius · Why speak of the Word’s birth if the body was born?

In [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
Athanasius of Alexandria reports that theologians speak of the Word
eating, drinking and being born. At first his own distinction seems to
make their language harder to defend. It was the body that was born
and nourished as a body, while the Word orders all things. His
explanation turns on whose body it was.

> λέγεται δὲ περὶ αὐτοῦ ταῦτα, ἐπειδὴ καὶ τὸ σῶμα ἐσθίον καὶ τικτόμενον καὶ πάσχον, οὐχ ἑτέρου τινός, ἀλλὰ τοῦ Κυρίου ἦν·

**Tentative local gloss** · These things are said of him because the body
that ate, was born and suffered belonged to no one else but the Lord.

Suffering enters the list just as Athanasius passes from reporting
what theologians say to giving his own reason for saying it. We might
take their personal language as shorthand for what happened to the body
alone. Yet at the close of §18.1 Athanasius explains why it became
fitting to speak this way once the Word became human. Such speech
shows that he truly had a body. On this reading we can name the Word
as sufferer because the body was his, and the body accounts for the
respect in which he suffered.

Athanasius tells us whose body suffered, but §18.1 names no mother.
Nor can we simply carry his argument over to Mary’s title. In the
reading of Cyril, `sameperson(child,word)` identifies two personal
names. The body is no second name for Mary’s child in the calculus.
Even if we grant `suffered(word,human)` directly alongside `god(word)`,
the mother’s place in `born` remains unfilled.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`incarnation` only as a reader key, so the passage adds no case grant.
The following hypothetical trial shows what a reader T would still
need to infer the title.

**Reproduction** · T begins in a fresh `python3.12 -B dialogue.py`
session with no documents, commitments or readings.

```
T + god(word)
T + suffered(word,human)
T ? sameperson(child,word)
T ? born(word,mary,human)
T ? theotokos(mary)
T + born(word,mary,human)
T ? theotokos(mary)
```

The first three questions return `OPEN`. Within this fragment neither
an affirmation nor a denial follows for the identity, the birth from
Mary or the title. When T supplies the Word’s human birth from Mary
directly, the answer about the title changes to `SUPPORTED`. T has
granted what the reading of Cyril derives by **birth**, and **title**
needs only that birth and the Word’s divinity. The comparison
establishes no dependence between the authors.

**Edition** · `python3.12 -B -m casaubon.patristics incarnation 18.1`
opens *De Incarnatione Verbi*. The [XML header](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L6-L51)
dates Archibald Robertson’s second edition to 1893 and the digital
publication to 2021-07-01. Neither dates the treatise. The Greek clause
is unchanged from Open Greek and Latin’s [First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Nestorius · Second letter to Cyril

[nestorius-passion](../../sources/catalog.json#L110-L124) · [Early Church Texts · Greek text](https://earlychurchtexts.com/main/nestorius/second_letter_to_cyril.shtml)  
**After the citations on Christ suffering in the flesh**

> μὴ τὴν τοῦ Υἱοῦ νομίζειν θεότητα πρόσφατον, ἢ πάθους σωματικοῦ δεκτικήν

**Local gloss** · Do not think the divinity of the Son recent or susceptible to bodily suffering.

The warning concerns the susceptibility of the Son’s divinity to
bodily suffering. The mapping takes it as a denial of suffering in
the divine respect, `!suffered(word,divine)`. If we extended the denial
to the human respect, the question whether the Word suffered in the
flesh would be `OPPOSED`, meaning that only its denial follows.
On the narrower reading it stays `OPEN`. To establish that the Word
suffered in the flesh by **passion** we would need the child’s
suffering and his identity with the Word. The reply as mapped here
supplies neither. It also leaves us without the premise for a second
argument, **cross**, which infers suffering from crucifixion.

The same caution applies to Mary’s title. In the wider reading of
the [Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L36),
Nestorius prefers *Christotokos*, Mother of Christ. Alongside the
denial of suffering in the divine nature, the editor records
`god(word)`, `!born(word,mary,divine)` and `christotokos(mary)`.
On these readings both letters affirm that the Word is God and deny
that he was born of Mary in his divinity. The difference lies in what
we can say about his human birth.

How much of this can the short warning bear? “The divinity of the
Son” presupposes a divine Son. To use that presupposition in the
rule about Mary we must identify this Son with the Word. And a
warning against making divinity recent leaves Mary unnamed. The
[surrounding reply](https://ldysinger.com/@magist/0431_Ephes_ec3/02_ephes-txts.htm)
helps on both points when Nestorius approves Cyril’s denial that
God the Word needed a second generation from a woman. A reader
restricting the evidence to what the warning expressly forbids has
a reason to withhold both extra premises.

For **title** we need just one more premise, `born(word,mary,human)`.
To reach it by **birth** we would need two, the child’s human birth
from Mary and his identity with the Word. The selected premises of
the reply supply neither. Nor does a preference for *Christotokos*
imply that there are two subjects or that *Theotokos* is false.
The latter title remains `OPEN` in this fragment, which cannot
establish that Nestorius rejected it.

Cyril also denies that Mary gave divinity its beginning. How much of
his argument for the title would survive without that denial? In the
[reduced dialogue in case 10](10-premises.md#reduce-the-proof-by-deletion),
A grants the child’s human birth while B supplies the identification
and the Word’s divinity. Neither hypothetical reader can prove the
title alone. Pooling their premises for one question recovers both
steps of Cyril’s argument while the origin question stays `OPEN`.
The denial limits what Cyril can mean by the title. The proof turns
on whom Mary bore.

## Does the same subject carry over to the passion?

The [earlier deletion test](../research/hidden-bridges.md#three-premises-in-one-fragment)
kept the name `child` at the birth but withheld the premise identifying
the child with the Word. An editor might object that this leaves out
something Cyril has already told us. If the letter speaks throughout
the birth passage of the Word, we could put `word` in the first place
of `born` from the outset. Mary would still have her title. The test
of this abbreviation comes in §2, where we must decide how to name
the sufferer.

The [case notes](../../sources/04-ephesus/README.md#L3-L10) attribute
the human birth to the Word and so give grounds for either way of
recording it. An editor who names the Word directly at the birth might
do so again in §2 or retain `child` there until the passage itself
warrants a transfer. The indexed words cannot decide between these
policies. In `cyril-birth`, τὴν ἀρχὴν τοῦ εἶναι falls under the denial
about divinity and gives no positive account of whom Mary bore. Nor
does the phrase πάθους σωματικοῦ δεκτικήν in `nestorius-passion`, about
susceptibility to bodily suffering, offer a competing identification
of the child.

To isolate the effect of naming the subject, the first four readings
keep six grants from `431` fixed. Alongside the one catalog grant
`!originates(mary,divine)` stand **D** (`god(word)`), `union`,
`count(subjects,one)`, `!born(word,mary,divine)` and `!suffered(word,divine)`.
The last reading uses the four reply grants alone. Each row specifies
a complete assignment of premises from which
[`assess`](../research/observations.md#a-family-of-mappings-for-augustine)
draws the consequences separately.

At the birth **C** names the child, `born(child,mary,human)`, and
**W** names the Word, `born(word,mary,human)`. At the passion the
corresponding pair is **H** (`suffered(child,human)`) and **P**
(`suffered(word,human)`). **I** stands for the identification
`sameperson(child,word)` and **T** for the title `theotokos(mary)`.

| Reading | Variable grants | I | W | T | P |
| --- | --- | --- | --- | --- | --- |
| Explicit identity | C I H | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| Birth alone | W H | OPEN | SUPPORTED | SUPPORTED | OPEN |
| Both events | W P | OPEN | SUPPORTED | SUPPORTED | SUPPORTED |
| Unresolved | C H | OPEN | OPEN | OPEN | OPEN |
| Reply | Nestorius | OPEN | OPEN | OPEN | OPEN |

The first two readings agree about Mary even though they give
different reasons for naming the Word as her son. In *Explicit
identity*, which reproduces `431`, the Word’s human birth (W) follows
from the child’s birth (C) and the identification (I). *Birth alone*
takes W for granted in place of C and I. The cost of that substitution
becomes clear when we turn to the child’s suffering. Although both
readings grant it, only the first retains the premise that lets us
say of the Word what the passage says of the child.

In *Both events* the editor names the Word directly a second time,
replacing the child’s suffering (H) with the Word’s suffering (P).
This restores agreement with the first row about who suffered, at
the cost of a separate decision about §2. What the first reading
proves, the third grants.

The last two rows give identical answers to all four questions for
different reasons. The reply supplies neither event under the name
`child`, whereas *Unresolved* retains both. This fourth reading lets
us see how far the wider account of Cyril takes us without I. Even
union and a count of one subject together cannot identify the two
names. Withholding I asserts neither distinct persons nor a denial
of the title.

### Could we cite §2 alone?

A reader who accepts every premise in *Explicit identity* may still
ask how much of the letter to quote. The [passage on union and
birth](../../sources/04-ephesus/case.json#L8-L22) suffices for Mary’s
title. For the passion it supplies only the identification of the child
with the Word (I). The account of suffering in §2 supplies the child’s
suffering (H), while the passage on one Son supplies neither premise.
This is an instance of the [supplier theorem](../research/theory.md#one-theorem-about-all-selections).
Each premise of **passion** comes from a passage that cannot establish
the conclusion by itself. Reading the three together adds just one
conclusion to what they establish separately, the Word’s human suffering (P).

That one step brings the letter into agreement on P with four other
witnesses. Cyril’s Anathema XII and Gregory’s Letter 101 grant P on
our readings, while Leo’s Letter 28 and [Constantinople II, Anathema
10](../../sources/06-one-nature/case.json#L31-L34) supply the crucifixion
from which we infer it. None grants both I and H. Since this pair is
the only minimal set of premises that requires two passages, joining
the passages gives the letter **no new proof in common** with another
witness. All 37 shared [minimal sets of premises](../research/common-ground.md#when-can-an-editor-use-the-old-groups-alone)
survive, counting each partner and signed conclusion separately.

Suppose §2 itself identifies the child with the Word, or goes so far
as to name the Word as the sufferer. To distinguish these readings we
keep all the letter’s premises and add I or P to §2 alone. In the
[comparison with all 21 other witnesses](../../tests/test_warrant_scope_431.py),
an agreement counts as new if no single passage already establishes
the point. A shared proof requires that both texts independently
supply the same sufficient premises.

| Premises for the passion in §2 | P from §2 alone | Agreements gained by joining passages | Witnesses sharing a proof of P with the letter |
| --- | --- | --- | --- |
| H | `OPEN` | 4 | None |
| H and I | `SUPPORTED` | 0 | None |
| H and P | `SUPPORTED` | 0 | Cyril12, Gregory101 |

Both additions shorten the citation without changing anything the
whole letter establishes. Repeating I moves the argument into §2,
but a reader of [Anathema XII](#cyril12--cyril-of-alexandria-twelve-anathemas)
still lacks H. Only in the last row can that reader point to the same
direct attribution in both texts. Gregory joins Cyril here only if
we take [Letter 101](../../sources/catalog.json#L175-L189) to affirm
the event. The adjective alone describes a capacity for suffering.
Leo and the council still reach P through crucifixion, a premise
absent from all three readings of the letter.

To decide which row fits Cyril we would need to see how §2 names
the sufferer and whether the identification depends on an earlier
passage. The catalog excerpt from the closing explanation of Mary’s
title concerns the origin of divinity and cannot settle that question.

### How much of the letter must we cite for the whole comparison?

Even when every common argument can be traced to one passage, the
passage may change as we move from one claim to another. Consider
[Nestorius’s reply](../../sources/04-ephesus/case.json#L25-L36).
To show where the two letters agree that the Word is God and deny
that he was born in his divinity, we need only Cyril’s discussion of
union and birth (B). To include their shared denial of suffering in
his divinity, we also need §2 (S). **The comparison requires BS even
though each point of agreement can be cited to one passage.**

With [Chalcedon](../../sources/05-chalcedon/case.json#L8-L24) the
shortest citation grows to **BOS**. B supplies, among other things,
the premises of the common argument for Mary’s title, and S again
supplies the denial of divine suffering. Only the passage on one
Son (O) supplies the count of one subject. Although Chalcedon also
identifies the child with the Word, borrowing that premise to complete
Cyril’s argument in §2 would answer a different question about what
the two texts can establish together.

What makes O indispensable here is that no inference from the other
common premises yields the count. The [least basis theorem](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable)
extends this test to the whole comparison. Start with what both
witnesses grant directly and draw all the conclusions those grants
license. A claim in this set is a **root** if no rule can derive it
from premises in the set. A shorter citation must supply each
root directly, since it can draw on no premises outside the set.
Conversely, because the rules are acyclic, we can recover every other
claim from the roots in order of dependence.

We can therefore [find the minimal citations](../../casaubon/agreement.py#L503)
by choosing a passage for each root and discarding any selection that
contains a smaller sufficient one. The roots depend on the witness.
Suppose, for the sake of comparison, that an editor can quote the
identity (I), the child’s suffering (H) and the Word’s suffering (P)
separately. With a reader who grants all three, omitting the direct
assertion of P costs us one proof but preserves every conclusion,
since **passion** takes us from I and H to P. With a reader who
grants only P, that very assertion becomes a root. Quoting I and H
alone would leave us with no common ground for P.

### Which differences can another question reveal?

Neither route to Mary’s title requires us to decide who suffered.
The theorem [WordBirthObservations.reconstruct](../../agda/Pooling.agda#L215-L275)
describes exactly when speakers who combine their premises can prove
the title, provided they may grant only C, I, D and W. Once we set
aside grants irrelevant to the title, the arguments for it in
*Explicit identity*, *Birth alone* and *Both events* are instances
of that result.

Without a direct grant of the title, the last step must be **title**,
which requires the Word’s human birth (W) and divinity (D). If W
itself needs proof, only **birth** can supply it, from I and C. Thus
C, I and D are indispensable in *Explicit identity*, W and D in the
other two readings. Dropping D defeats either route. The direct grant
of the title in `1994` shows why the restriction matters.

The [equivalence for the title](../research/minimal-pool.md#which-private-states-can-share-a-message)
invites a stronger comparison. Instead of asking about Mary alone, we
can inspect the [whole closure](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
the set of all affirmations and denials that follow. Suppose two
editors start with any common background of signed grants. One adds C
and I, the other W. Apart from the positive signs C and I themselves,
**only P can differ**. It differs exactly when the background contains
H but none of I, P or `crucified(word,human)`.

Both editors have W, so every use of **title** is available to both.
Among the [rules](../../casaubon/corpus.py#L68-L77), only **birth**
uses C, and the only other use of I is **passion**. For the first
editor, who already has I, the child’s suffering H suffices to establish
P by **passion**. The second editor can make that inference only if the
common background supplies I. Yet both editors have P regardless of
I if the background supplies P directly or the crucifixion from which
**cross** yields P. No rule produces H, I or crucifixion, and none
uses P as a premise. This exhausts the possibilities even if a shared
denial changes a verdict to `BOTH`, meaning that the claim and its
denial both follow. In particular the editors agree on both signs
of the title under every common addition.

Agreement on **all** the remaining signs holds now and persists under
every future common addition exactly when the background already
supplies I, P or the crucifixion. Any one of the three keeps the two
routes in agreement as grants accumulate. If none is present, adding
H alone exposes the difference. The registered reading of §2 supplies
just that test, for it names the child as the one who suffered.

**Reproduction** · The [offline test](../../tests/test_foundations_birth.py)
checks the five readings of the birth and passion, deletes each grant
in turn from the successful rows
and tests all 16 subsets of the four background signs in the condition
above. The general claim rests on the rule argument. The alternative
assignments lie outside the checked-in transcript certificates.

```sh
python3.12 -B -m unittest tests.test_foundations_birth
```

## Cyril12 and Leo28 · Two routes from crucifixion

### Cyril12 · Cyril of Alexandria, Twelve Anathemas

[cyril-cross](../../sources/catalog.json#L125-L140) · [Early Church Texts · Greek text](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)  
**Anathema 12, object of the required confession**

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

**Local gloss** · The Word of God having suffered in flesh and been crucified in flesh.

An anathema is a formal condemnation. Here the confession Cyril
requires already names the Word as the sufferer. The reading of
[Twelve Anathemas, 12](../../sources/04-ephesus/case.json#L51-L60)
takes each occurrence of σαρκὶ to specify the human respect. On that
reading the content of the required confession supplies **both** direct
grants, `suffered(word,human)` and `crucified(word,human)`. A narrower
sense of bodily tissue would require a distinction the vocabulary
lacks. Withholding both grants would leave suffering open.

Here we can attribute human suffering to the Word on two grounds,
neither of which depends on the identity of Mary’s child. Although
**cross** could infer suffering from crucifixion,
[closure keeps the direct proof](../../casaubon/dialogue.py#L110-L132).
We can see what the inference contributes in a letter for which the
reading grants only the crucifixion.

### Leo28 · Leo I, Letter 28 to Flavian

[leo-cross](../../sources/catalog.json#L141-L155) · [Latin Wikisource · Letter 28](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)  
**V, opening paragraph**

> Et rursum Filius Dei crucifixus dicitur ac sepultus

**Local gloss** · And again the Son of God is said to have been crucified and buried.

In this later comparison with [Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L69),
the Latin names the Son of God without saying in what respect he was
crucified. For that we depend on the
[case notes on the English excerpts](../../sources/04-ephesus/README.md#L16-L21),
which describe the contrast that follows in [Leo’s letter](https://www.newadvent.org/fathers/3604028.htm).
The mapping takes the human respect from that description, identifies
the Son with `word` and reads *dicitur* as licensing personal attribution.
Since burial has no predicate here, it adds nothing to the argument.
The sole grant is `crucified(word,human)`, so **cross** supplies
`suffered(word,human)`.

If *dicitur* merely reports what others say, the grant falls away
and suffering remains `OPEN`. Taking the following language of suffering
as a direct assertion, on the other hand, would leave the answer
`SUPPORTED` but change the proof. We would then see the same direct
attribution as in the anathema. Neither excerpt key grants a denial
of divine suffering, and both remain separate from `431`.

### Which clause can a summary leave to inference?

Leo’s example suggests a way to shorten Cyril. Keep the crucifixion
and let **cross** supply the suffering. The reverse edit would lose
the crucifixion altogether, since no rule derives it. Only the first
edit is an abbreviation that preserves Cyril’s whole closure. Even
then, a reader who could once cite παθόντα σαρκὶ alongside another
text may have to defend the attribution on different grounds.

The [test for a shorter citation](#how-much-of-the-letter-must-we-cite-for-the-whole-comparison)
applies to a single clause too. If the remaining common premises
recover the omitted one, we can repeat every argument that used it.
Otherwise we have lost at least that conclusion on common premises.
Among [the 21 other witnesses](../../tests/test_warrant_warrant_Cyril12.py),
only Gregory’s Letter 101 loses a common proof when we abbreviate
Cyril. On the registered reading Gregory affirms the suffering but
supplies no crucifixion from which both texts could establish it.
Each still supports the event independently. If we grant only the
capacity expressed by [παθητὸν σαρκί](../../sources/catalog.json#L175-L189),
there was no common assertion of the event to lose.

Removing the crucifixion instead costs Cyril agreement on that event
with Leo and [Constantinople II in 553](../../sources/06-one-nature/case.json).
Both still agree with Cyril about suffering. Yet each had shared
only the crucifixion with him as a premise, so **both conclusions**
disappear from what each pair can prove on common grounds.

The difference is easiest to miss if we widen the council’s record.
Suppose we count the sufferings the Word willingly endured in the
flesh in [Anathema 3](../research/agreement-topology.md#what-did-the-council-itself-say)
as a direct affirmation alongside the crucifixion in Anathema 10.
Now either deletion costs two witnesses a common premise. Gregory
and the council share suffering with Cyril, while Leo and the
council share crucifixion.
But the council and Cyril can recover suffering together from the
crucifixion, whereas they cannot reason backwards. Counting partners
whose conclusions on common premises change still gives **one for
suffering and two for crucifixion**. When Cyril retains suffering
alone, the pair now loses only the crucifixion on common grounds.

Neither edit changes who was born of Mary. Even the full confession
names the Word at the passion without identifying Mary’s child.
Both human and divine birth of the Word from Mary remain `OPEN` in
all three records of this excerpt. It is the [second letter](../../sources/04-ephesus/case.json#L8-L19)
that identifies the child with the Word, allowing us to attribute
the human birth to him while expressly denying birth in his divinity.

## Can two readers agree on every premise and still lack a common proof?

So far we have allowed every reader to infer suffering from crucifixion.
What if the readers dispute that very step? The
[earlier comparison](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
shows that a reader who withholds **cross** loses the attribution
of suffering in the abbreviated confession. Yet a reader of the second
letter as well as the anathema could recover it by **passion**.
Even agreement on every consequence can now conceal what the
abbreviation cost.

Suppose two readers take just I and H from `431`, the identity of the
child with the Word and the child’s human suffering. Both also take K,
`crucified(word,human)`, from `Cyril12`. For this trial they leave
παθόντα σαρκὶ out of the record as redundant. A allows only **passion**,
B only **cross**. These are hypothetical permissions. Neither the
selection across texts nor the restriction on inference is attributed
to Cyril or Leo.

For P, the Word’s suffering in his humanity, the
[rules](../../casaubon/corpus.py#L70-L73) give exactly two minimal
arguments on these grants. Each is minimal in the sense that removing
any premise or rule it uses breaks that argument. The last two
columns show what each reader would still have to accept.

| Direct grants | Required rule | A lacks | B lacks |
| --- | --- | --- | --- |
| I and H | passion | nothing | passion |
| K | cross | cross | nothing |

In the first row A has everything needed to attribute the child’s
suffering to the Word, while B withholds the rule that allows the
change of name. In the second row it is A who withholds the inference,
this time from crucifixion. Each reader can therefore reach exactly
the same four signs, I, H, K and P, yet neither argument is available
to both.

An editor who permits both rules can prove P on the common grants.
Pooling the readers’ permissions would likewise authorize both
arguments. To find a proof that each reader accepts, however, we
must use only the grants and rules they share. On those terms P
remains `OPEN` in this fragment.

Restoring παθόντα σαρκὶ as a direct grant of P changes **neither
reader’s closure**. It gives them a third minimal argument, P alone,
which survives even if both withhold every rule. This is what the
explicit confession contributes to their agreement. By contrast, if
both add `!suffered(word,human)` to the abbreviated record, their
shared premises and rules yield only the denial (`OPPOSED`), while
each reader separately can prove both the claim and its denial (`BOTH`).
That hypothetical denial concerns the human respect. Cyril’s denial
in §2 concerns the divine respect.

### When must agreement survive a dispute over rules?

The [least support criterion](../research/common-ground.md#why-do-all-the-denials-survive)
applies once we fix the direct grants and let permissions vary. For
each minimal argument available on those grants, keep just its required
rules, then discard duplicates and proper supersets. A reader proves
the sign exactly when their permissions contain one of the remaining
sets. Indeed, a proof uses only its grants and the rules applied in
it, and any sufficient collection of these finite inputs contains a
minimal one. Conversely those inputs suffice to replay the argument.

For a reachable sign, **every pair of successful readers has a common
proof exactly when one minimal permission set remains**. If unique,
it lies in both readers’ permissions. If two remain, readers accepting
just those respective sets succeed separately but their intersection
is a proper subset of each and so cannot suffice. This assumes every
subset of permissions is admissible. With I, H and K the two singleton
sets witness the failure. With P restored, the empty permission set
alone remains after minimization, even though there are three minimal
arguments when grants too may vary. This is an instance of the finite
support argument. The [Agda proof](../../agda/EvidenceLattice.agda#L31-L53)
concerns grant contexts under fixed rules.

### Reproducing the comparison

The [Python audit](../../casaubon/standpoints.py) searches the union of
the two readers’ direct grants for candidate arguments. It makes every
registered rule explicit, even one neither reader permits. Each key
is a minimal pair of grants and permissions returned by `grounds`.
Its value gives the missing inputs for A and B in order. Two empty
differences on the **same** key establish a common argument. The
audit covers one sign at a time and may have exponentially many
minimal arguments. The four verdicts from `compare` check both signs.

```python
from casaubon.standpoints import Reader, compare, ground_gaps

I, H = "sameperson(child,word)", "suffered(child,human)"
K, P = "crucified(word,human)", "suffered(word,human)"
g = {I, H, K}
a, b = Reader(g, {"passion"}), Reader(g, {"cross"})
empty = Reader([], [])
assert a.closure() == b.closure() == g | {P}
assert ground_gaps(a, b, P) == {
    Reader({I, H}, {"passion"}): (empty, Reader([], {"passion"})),
    Reader({K}, {"cross"}): (Reader([], {"cross"}), empty),
}
assert compare(a, b, P) == dict(editor="supported", left="supported",
                                right="supported", shared="open")
for extra, shared in [(P, "supported"), ("!" + P, "opposed")]:
    x, y = Reader(g | {extra}, a.accepts), Reader(g | {extra}, b.accepts)
    assert compare(x, y, P)["shared"] == shared
```

The [regression test](../../tests/test_grounds_permission.py) compares
the audit with closure for all pairs of readers drawn from the three
grants and two permissions. But a reader of the second letter has a
reason to ask about more than suffering. The identity premise in one
of those arguments has already done work at the birth.

### What would give the readers common grounds for both claims?

Suppose A and B agree that Mary bore the child (C), that the Word is
God (D) and that the child suffered in his humanity (H). A follows
the [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L19)
in identifying the child with the Word (I). B instead names the Word
directly at the birth (W) and takes only the crucifixion (K) from
Anathema XII. These are the readers’ entire hypothetical records.
In particular, B’s abbreviation leaves out the very affirmation of
suffering that the registered reading of `Cyril12` supplies.

Both readers initially permit **birth**, **title**, **passion** and
**cross**. Each can defend Mary’s title (T) and the Word’s human
suffering (P), yet both questions remain `OPEN` on their common
premises. Pooling their records would obscure the choice they face.
For a common proof of T, either B must accept I or A must accept W.
For P, either B must accept I or A must accept K. **B can meet both
requests by accepting I once.** The readers can then name the Word
as the subject of both events while keeping the human respect fixed.
If B withholds I, A must accept both W and K. Neither of these two
alternatives contains the other, even though one asks for fewer grants.

Now suppose B still accepts **birth** but withholds **passion**.
Both readers retain both conclusions because B can still argue from
crucifixion. What changes is the force of the identification in §2.
If B accepts I, the readers can derive the title together, but to
attribute the child’s suffering to the Word they also need B’s assent
to **passion**. A can spare B that step by accepting K. This gives
three minimal ways forward, since A can still accept W and K together
without any change on B’s side. Withholding the transfer supplies no
denial of suffering.

The [residual support argument](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
explains both results for any finite list of signed conclusions.
Every successful extension of the common premises and permissions
contains a minimal ground for each sign. It must therefore supply
each reader with the union of that reader’s missing inputs for those
grounds. Conversely, those two unions suffice to replay every chosen
proof in common. A larger request can be discarded as soon as it
contains a smaller one on both sides, since adding the same further
requirements preserves inclusion. This assumes the readers may accept
inputs independently. A policy requiring the two clauses of XII to
travel together would exclude B’s starting record.

### Reproducing the joint comparison

`joint_ground_gaps` uses the same stock of direct grants and registered
permissions as `ground_gaps`. Each pair in `additions` gives A’s and
B’s additions in order. The comparison asks for derivations of the
listed signs, even if an opposite sign is also derivable.

```python
from casaubon.standpoints import Reader, joint_ground_gaps

C, D = "born(child,mary,human)", "god(word)"
I, H = "sameperson(child,word)", "suffered(child,human)"
W, K = "born(word,mary,human)", "crucified(word,human)"
T, P = "theotokos(mary)", "suffered(word,human)"
rules = {"birth", "title", "passion", "cross"}
a = Reader({C, D, H, I}, rules)
b = Reader({C, D, H, W, K}, rules)
empty = Reader([], [])
events = (Reader({W, K}, []), empty)
first = joint_ground_gaps(a, b, (T, P), max_checks=6)
assert not first.truncated
assert first.additions == {(empty, Reader({I}, [])), events}
b = Reader(b.grants, rules - {"passion"})
second = joint_ground_gaps(a, b, (T, P), max_checks=6)
assert not second.truncated
assert second.additions == {
    (empty, Reader({I}, {"passion"})),
    (Reader({K}, []), Reader({I}, [])),
    events,
}
```

The default budget allows 4,096 pairwise unions across distinct signs
in sorted order. Each example uses two unions from the empty request
and four for the next sign. If a round would exceed the budget,
`truncated` is true and the result omits provisional answers. The
count `checked` covers completed unions only. Individual ground searches
can still grow exponentially. On completion an empty family means a
sign is unreachable in this stock, whereas a pair of empty additions
means the proofs are already shared.

The [test](../../tests/test_grounds_permission.py) checks the second
result by closing the common inputs for all 16 choices of additions.
The [Agda translation](../../agda/Agreement.agda#L205-L217) explains
why a rule permission supplied only as input can serve as a premise.
It does not certify the Python minimization or these hypothetical
assignments. The original dialogue certificates cover their own
emitted contexts.

## What does Cyril share with another witness who calls Mary Theotokos?

An editor might reasonably record the title Cyril defends as a premise
in its own right. What would we lose by leaving it to inference again?
Adding the title to the nine grants of `431` and then withdrawing it
leaves all fourteen signed conclusions intact. When we read the letter
and each of the other 21 witnesses separately, the conclusions on which
they agree therefore stay the same.

To ask whether the two witnesses can give a **common argument**, keep
only the premises both grant before drawing any conclusions. This is
an instance of the [fixed witness test](../research/theory.md#when-is-a-particular-comparison-safe).
Removing a premise changes the common conclusions precisely when the
other witness grants it and the remaining common premises cannot prove
it. If the witness omits it, the common premises never change. If a
common proof survives, it can replace the premise wherever it was used.

On this test four witnesses lose just the title. Two show why it
matters whom we name at the birth. The [declaration of 1994](../../sources/04-ephesus/case.json#L37-L50)
and [Constantinople II in 553](../../sources/06-one-nature/case.json#L12-L34)
both name the Word as born of Mary in his humanity and affirm his
divinity. Neither mapping grants the child’s birth under the name
`child`, the starting point for **birth** in our reading of Cyril.
If we also grant the Word’s human birth directly in `431` and
leave it in place when we withdraw the title, both comparisons retain
the argument from birth and divinity.

That change still leaves [Constantinople III in 681](../../sources/07-wills/case.json#L8-L15)
and [Gregory’s Letter 101](../../sources/12-gregory/case.json#L12-L16)
without a common proof with Cyril. Neither selection grants the Word’s
human birth from Mary. [Chalcedon in 451](../../sources/05-chalcedon/case.json#L11-L18)
keeps a common proof throughout because it shares even the longer route
through the child’s birth and identity with the Word. Withdrawing that
identity from the original nine grants has a different effect. Even
within the letter we can no longer establish the identification or
any of the three claims that depend on it, the Word’s human birth,
Mary’s title and the Word’s suffering in the flesh.

The [`trial_grant_losses` comparison](../../casaubon/supports.py) and
its [test](../../tests/test_warrant_warrant_431.py)
allow an editor to record the title and the birth independently. The
indexed denial about the origin of divinity stays fixed throughout.
Deciding whether Cyril himself states the Word’s human birth independently
of the identification would require the positive wording of the birth
passage beyond that excerpt.

### In 1994, whose title is it?

“That is the reason why” could introduce an explanation of why two
churches call Mary *Theotokos*, or of why each can accept the other’s
way of naming her. The [local account of the Catholic–Assyrian declaration](../history/where-to-begin.md)
places those words at the start of the paragraph on the titles. The
preceding paragraph supplies a reason for either reading. Mary bore
the Word in his humanity, and the Word is God. Both churches could
therefore understand whom the title names even if only one used it.

The [1994 mapping, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
grants *Theotokos* directly alongside *Christotokos*. To test the
more cautious reading, withhold only *Theotokos* and let the editor’s
**title** rule do the work. All eight affirmations and denials we
could derive from the declaration still follow. Every witness that
agreed with it when read separately still does.

Yet of the three other witnesses that grant the title directly,
only [Constantinople II](../../sources/06-one-nature/case.json#L12-L34)
can still establish it from premises shared with the declaration.
In the mapping, Anathemas 2–3 supply the Word’s human birth from Mary
and Anathema 10 his divinity. Together these suffice even without
the title in Anathema 6. For [Gregory’s Letter 101](../../sources/12-gregory/case.json#L12-L16)
the title was the sole common premise. [Constantinople III](../../sources/07-wills/case.json#L8-L15)
still shares the Word’s divinity, the union and the confession of
one subject. None of these tells us that Mary bore him. The same
test thus explains why Gregory and the council of 681 alone lose
the common argument despite the difference in how much they share.

Would keeping the title allow us to dispense with the sentence about
the birth instead? The title identifies the one born as God without
specifying in what respect he was born. The editor gives us no rule
to recover that respect from the title, and the declaration lacks
the two premises from which Cyril’s reader infers the Word’s human
birth. Withhold that birth alone and we lose it even when reading
the declaration by itself. Cyril and Chalcedon both reach it by way
of the child’s identity, so we lose agreement with them as well as
with 553. Only with 553 had the birth itself been a common premise.

The distinction matters for attribution. On the reading that the
churches recognize one another’s usage, a historian could still
reconstruct a reason for the title while declining to cite both
churches as directly professing it. To decide between the readings
we would need the wording that identifies who uses each title and
what the churches jointly affirm about that use. The connective
alone cannot settle this, and the local catalog has no transcription
of the [declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html).

## Try the readings side by side

The [interactive proof](../visualize.md#how-the-same-answers-can-conceal-different-premises)
compares the letter’s registered premises with a reading that also
grants the Word’s human birth directly. The difference comes into view
when the editor keeps only what the reading shares with the declaration
of 1994. Chalcedon provides a second comparison in which both routes
to the title succeed. Each claim in the diagram opens its evidence
and a certificate for the selected premises.

```sh
python3.12 -B -m casaubon visualize proof -o ephesus.html
```

### Reproduction from the repository root

The [1994 comparison](../../tests/test_warrant_warrant_1994.py)
checks both omissions against all 21 other witnesses. To isolate the
direction of the inference, start a separate empty session. Both
readers grant the Word’s divinity. A adds the human birth and B the
title, each for that reader alone.

```dialogue
A + god(word)
A + born(word,mary,human)
A ? theotokos(mary)            # SUPPORTED
B + god(word)
B + theotokos(mary)
B ? born(word,mary,human)      # OPEN
```

Neither sign of the birth follows for B in this fragment. To compare
the two earlier letters, return to the registered sources.

The catalog query gives the four excerpts. The two source queries
show how far each letter on its own takes the argument for the title.

```sh
python3.12 -B -m casaubon catalog --case 04
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
```

In a [fresh session](../dialogues/README.md) opened with
`python3.12 -B dialogue.py`, the hypothetical readers start without
shared grants, commitments or readings. Each selects one document
independently. The comments give the expected answers. A successful
`by` prints `APPLIES` followed by the judgment.

```text
C uses 431
C ? originates(mary,divine)    # OPPOSED
C by birth                     # SUPPORTED
C by title                     # SUPPORTED
C ? God suffered               # AMBIGUOUS
C read suffering flesh
C ? God suffered               # SUPPORTED
C ? suffered(word,divine)      # OPPOSED
C ? crucified(word,human)      # OPEN

N uses Nestorius
N ? christotokos(mary)         # SUPPORTED
N ? count(subjects,two)        # OPEN
N by birth                     # BLOCKED
N by title                     # BLOCKED
N ? theotokos(mary)            # OPEN
N ? suffered(word,human)       # OPEN
N read suffering divinity
N ? God suffered               # OPPOSED

# Hypothetical premise for N only
push
N + born(word,mary,human)      # OPEN
N ? theotokos(mary)            # SUPPORTED
pop
N ? theotokos(mary)            # OPEN

A uses Cyril12
A ? crucified(word,human)      # SUPPORTED
A ? suffered(word,human)       # SUPPORTED
A ? suffered(word,divine)      # OPEN

L uses Leo28
L ? crucified(word,human)      # SUPPORTED
L ? suffered(word,human)       # SUPPORTED
L ? suffered(word,divine)      # OPEN

R uses 1994
R ? christotokos(mary)         # SUPPORTED
R ? theotokos(mary)            # SUPPORTED
```

### Reading the results

“God suffered” seems to draw opposite answers from C and N. Although
both name the Word, C’s `flesh` selects `suffered(word,human)` while
N’s `divinity` selects `suffered(word,divine)`. Once we ask the same
question of each letter, the apparent opposition disappears. Both
oppose divine suffering, whereas C supports human suffering and N
leaves it open. No speaker borrows another’s premises.

For N, `BLOCKED` tells us why a particular rule failed. The separate
question about the title tests both signs. To see what the missing
birth premise would change, N adds it temporarily. The `+` line reports
the status of the Word’s human birth **before** the addition. With
that birth granted, N can prove the title until `pop` restores the
earlier grants. Each `OPEN` means that neither sign follows from the selected
fragment, local commitments and rules.

R can affirm both titles without any such addition because the
[1994 reading](#in-1994-whose-title-is-it) grants both directly.
R’s selection adds neither title to the earlier letters.

## Check the original exchange

The [original 12 judgments](../../sources/04-ephesus/dialogue.txt)
can be replayed from the repository root with `python3.12 -B -m casaubon run 04`.
The contrast over the title survives when only lines 2, 3, 8 and 10
remain in a fresh session with no readings, documents or commitments.

```dialogue
C uses 431
N uses Nestorius
N by title
C by title
```

N gets `BLOCKED  title needs born(word,mary,human)`. We can identify
a single missing premise here precisely because N has selected the
reply. Without it `god(word)` would also be missing. C gets `APPLIES`
and `SUPPORTED` even after deletion of `C by birth`, since asking about
the intermediate step adds no premise to the argument.

In [Answers 28–32](../../agda/Sessions.agda#L377-L438) the proof
of the title already includes the derivation of the Word’s human
birth. The proof of the child’s identity does double duty. C uses
it once to attribute the birth to the Word and again to attribute
the passion to him.

For the reply,
[Answer 33](../../agda/Sessions.agda#L440-L490) distinguishes two
claims about divine suffering. The first proof derives the denial
from the reply. The second shows that any derivation of the affirmation
would lead to the empty type, a type with no members. This constructive
proof rules out a derivation of the affirmation from these premises
under these rules. Simply recording a denial would leave open the
possibility of a proof on each side.

The Python program works forwards from the grants to find all their
consequences and backwards from a claim to build a proof certificate.
Both searches use the same grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The blocked move has no judgment certificate, and the original answers
do not cover T’s hypothetical trial, the Cyril and 553 comparisons,
the 1994 omissions, the extended
Python dialogue with the two excerpt keys or the historical readings.

Cyril’s denial tells us what *Theotokos* cannot mean. Mary did not
give the Word’s divinity its beginning. To see why the title applies,
we need only know that the one she bore in his humanity is the Word
and that the Word is God. We could name him directly at the birth and
leave the argument for the title intact. But if §2 still names only
the child as sufferer, the identification that seemed dispensable at
the birth gives us reason to say that the Word suffered in the flesh.
