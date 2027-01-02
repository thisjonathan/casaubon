# Ephesus · Whom did Mary bear, and who suffered?

At the close of his second letter to Nestorius, Cyril of Alexandria
explains why Mary is [*Theotokos*](../glossary/theology.md#theotokos),
Mother of God. One clause of his explanation sounds almost like an
objection to the title. If the Son’s divinity took no beginning
from Mary, in what sense is she the mother of God?

Cyril calls the Son of God the Word. On the reading we examine,
Mary can be called Mother of God because her child is the Word,
and **the Word was born of Mary as a human being**.

In reply, Nestorius prefers *Christotokos*, Mother of Christ.
Does he deny what Cyril affirms? We follow Cyril’s argument for
the title and ask which steps Nestorius’s reply warrants.

The identity of Mary’s child matters again at the passion, the
suffering and death of Jesus. If Cyril says only that the child
suffered, we need to know that the child is the Word before we
can say that the Word suffered in the flesh. How much of Cyril’s
letter must we cite to attribute [both events](#does-the-same-subject-carry-over-to-the-passion)
to the Word? We then ask when two witnesses who agree that the
Word suffered also share an argument for saying so.

The [case notes](../../sources/04-ephesus/README.md#L3-L10) distinguish
the two letters in the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm).
The council received Cyril’s letter and condemned Nestorius’s reply.
We can read four short excerpts with English glosses in the local
catalog and the Greek of Athanasius in the local XML. For the wider
arguments we rely on the notes and the [case mapping](../../sources/04-ephesus/case.json),
which records the premises an editor takes from each passage.
External links identify editions we have not consulted.

## 431 · Cyril’s second letter to Nestorius

[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)  
**Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local gloss** · Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

What does this clause contribute to Cyril’s defense of the title
Mother of God? With ἤτοι τῆς θεότητος αὐτοῦ, “that is, his divinity”, Cyril
specifies what he means by the Word’s nature. He denies that
this nature took its beginning (τὴν ἀρχὴν τοῦ εἶναι) from Mary.
The clause names the Word without identifying him as the child
Mary bore.

In Casaubon a *grant* is a premise an editor accepts directly from
a passage. The catalog reports access only to this indexed excerpt and
links it to one signed grant, `!originates(mary,divine)`. The initial
`!` marks a denial. An affirmation and its denial are the two signs
of a claim. To see what would warrant the title Cyril defends,
the [editorial reconstruction](../../sources/README.md#where-the-interpretation-enters)
leaves the title itself out of the grants.

The [wider reading of Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
supplies the three premises we need. Mary bore a child in his
humanity, that child is the Word, and the Word is God. In the
[rules for birth and title](../../casaubon/corpus.py#L68-L77),
the three places in `born(Person,Person,Nature)` name the child,
the mother, and the respect in which the child was born.

1. **birth** combines `born(child,mary,human)` with
   `sameperson(child,word)` to give `born(word,mary,human)`.
   Only the name in the child’s place changes.
2. **title** combines that human birth with `god(word)` to give
   `theotokos(mary)`. We call Mary Mother of God because the one
   she bore is God.

Neither step uses a denial. Cyril’s closing clause rules out Mary
as the source of divinity. The further denial that she bore the
Word in his divinity, `!born(word,mary,divine)`, concerns the birth
itself. The editor takes it separately from the wider reading.

The identification that allowed us to change the name of the
child at the birth matters again in §2. Since the local excerpt
does not include that passage, we rely on the [editor’s reading
of Cyril II, suffering](../../sources/04-ephesus/case.json#L16-L19).
The two places in [`suffered(Person,Nature)`](../../casaubon/corpus.py#L37-L43)
tell us who suffered and in what respect. In `suffered(child,human)`
the editor names the sufferer as the child Mary bore.

To call him the Word we need the identification from the birth
passage. With it, **passion** lets us say that the Word suffered
in the flesh, `suffered(word,human)`. As at the birth, the respect
remains human. The editor separately records the denial that the
Word suffered in his divinity, `!suffered(word,divine)`.

Only **birth** and **passion** use the identification here, and
neither works backwards from the Word to the child. There is another
way to explain why we can speak of the Word’s suffering. Athanasius
begins with the body that suffered.

## Athanasius · Why speak of the Word’s birth if the body was born?

In [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
Athanasius of Alexandria reports that theologians speak of the Word
eating, drinking, and being born. At first his own distinction seems to
make their language harder to defend. It was the body that was born
and nourished as a body, while the Word orders all things. His
explanation turns on whose body it was.

> λέγεται δὲ περὶ αὐτοῦ ταῦτα, ἐπειδὴ καὶ τὸ σῶμα ἐσθίον καὶ τικτόμενον καὶ πάσχον, οὐχ ἑτέρου τινός, ἀλλὰ τοῦ Κυρίου ἦν·

**Tentative local gloss** · These things are said of him because the body
that ate, was born and suffered belonged to no one else but the Lord.

Suffering enters the list when Athanasius turns from reporting what
theologians say to explaining why they say it. Perhaps naming the
Word is shorthand for what happened to the body alone. Yet §18.1
closes by explaining why such speech became fitting once the Word
became human. To speak of him this way shows that he truly had a
body. On this reading we can name the Word as sufferer because the
body was his, and the body tells us in what respect he suffered.

Does the fact that the body was the Word’s give us grounds for
calling Mary Mother of God? Athanasius names no mother in §18.1.
In our reading of Cyril’s second letter to Nestorius, Mary’s child
and the Word are two names for one person, `sameperson(child,word)`.
The body cannot serve as another personal name for the child in
these rules. Even if we grant that the Word suffered in his humanity,
`suffered(word,human)`, and that he is God, `god(word)`, we still
lack the human birth from Mary that the rule **title** requires.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`incarnation` only as a key for looking up the text. It contributes
no grants to the case. A hypothetical reader T can try supplying
the missing birth. In the dialogue, `+` adds a premise and `?` asks
what follows from the premises so far.

**Reproduction** · T begins in a fresh `python3.12 -B dialogue.py`
session with no documents, commitments, or readings.

```
T + god(word)
T + suffered(word,human)
T ? sameperson(child,word)
T ? born(word,mary,human)
T ? theotokos(mary)
T + born(word,mary,human)
T ? theotokos(mary)
```

T’s first three questions return `OPEN`. Neither the identity, the
birth from Mary, nor the title can be affirmed or denied on these
premises under these rules. Once T grants the Word’s human birth
from Mary, the title is `SUPPORTED`. T has supplied directly what
Cyril’s reader inferred by **birth**, so **title** can now use the
Word’s divinity. The comparison establishes no dependence between
the authors.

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

Does Nestorius deny that the Son suffered in the flesh?
Both πρόσφατον and δεκτικήν qualify θεότητα, the Son’s divinity.
Nestorius warns against thinking that this divinity began recently
or that it could undergo bodily suffering. The second warning
concerns a capacity. The editor identifies the Son with the Word
and reads the warning as a denial of suffering in the divine respect, `!suffered(word,divine)`.
Extending the denial to the human respect would make the claim that
the Word suffered in the flesh `OPPOSED`, meaning that only its
denial follows. On the narrower reading neither sign follows
from the selected reply. The question stays `OPEN`. We lack
both the child’s suffering and his identity with the Word for
**passion**. We also lack the crucifixion from which a second rule,
**cross**, would allow us to infer suffering.

In the wider [Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L36),
Nestorius prefers *Christotokos*, Mother of Christ. The editor adds
`christotokos(mary)` and two premises we also found in Cyril,
`god(word)` and `!born(word,mary,divine)`. How much of that
agreement can we read back into the warning?

“The divinity of the Son” presupposes a divine Son. To use that
premise in the argument for Mary’s title we must identify the Son
with the Word. And although the warning rules out a recent beginning
for his divinity, it names no woman. On the wider reading of the
[surrounding reply](https://ldysinger.com/@magist/0431_Ephes_ec3/02_ephes-txts.htm),
Nestorius approves Cyril’s denial that God the Word needed a second
generation from a woman. That account connects the Word both with
divinity and with the question of birth from a woman. A reader
relying only on what the quoted warning expressly forbids could
withhold both premises.

Even on the wider reading, **title** lacks `born(word,mary,human)`.
To infer it by **birth** we would need the child’s human birth from
Mary and his identity with the Word. The selected reply supplies
neither. Preferring *Christotokos* implies neither that there are
two subjects nor that *Theotokos* is false. The latter title remains
`OPEN` here, so the comparison cannot establish that Nestorius
rejected it.

The missing birth matters even if we leave the origin of divinity
entirely undecided. In the [reduced dialogue in case 10](10-premises.md#reduce-the-proof-by-deletion),
A grants the child’s human birth and B supplies his identity with
the Word and the Word’s divinity. Neither hypothetical reader can
prove the title alone. Pooling their premises for one question
recovers both steps of Cyril’s argument while the origin of divinity
stays `OPEN`.

## Does the same subject carry over to the passion?

On our reading, Cyril’s second letter to Nestorius and Nestorius’s
reply both deny that the Word suffered in his divinity. Only Cyril’s
letter gives us grounds to say that he suffered in his humanity.
How much of that difference depends on the way we record whom
Mary bore?

In our reconstruction, identifying Mary’s child with the Word lets
us say that she bore the Word in his humanity. Since the Word is
God, we can call her Mother of God. When we
[withhold the child’s identity](../research/hidden-bridges.md#three-premises-in-one-fragment),
we lose the argument for Mary’s title. An editor might object that
the test takes away more than it should. We keep the name `child`
at the birth, yet the [case notes](../../sources/04-ephesus/README.md#L3-L10)
already attribute the human birth to the Word. Why not name the Word
directly at the birth, `born(word,mary,human)`?

That would settle whom Mary bore. But suppose we keep the editor’s
reading of §2 of Cyril’s letter, where the sufferer is `child`.
If we replace the
identification with a statement about the Word’s birth, what
entitles us to call the sufferer the Word? Perhaps Cyril names
the Word directly in §2 as well. Neither catalog excerpt settles
this. In `cyril-birth`, τὴν ἀρχὴν τοῦ εἶναι falls under the denial
that divinity began with Mary. In `nestorius-passion`, πάθους σωματικοῦ δεκτικήν
concerns susceptibility to bodily suffering.

The first four readings vary how we name the subject of each event.
We keep six premises from Cyril’s letter (`431`) fixed. The catalog
gives us the denial that Mary gave divinity its beginning,
`!originates(mary,divine)`. The initial `!` marks a denial. The wider
reading supplies the Word’s divinity (**D**, `god(word)`), `union`,
`count(subjects,one)`, `!born(word,mary,divine)`, and `!suffered(word,divine)`.

For comparison, the last row uses only Nestorius’s reply. It shares
D and the denials of divine birth and suffering with Cyril’s letter
and adds the title Mother of Christ. The program
[`assess`](../research/observations.md#a-family-of-mappings-for-augustine)
draws the consequences of each reading separately. Here `SUPPORTED`
means that only the affirmation follows and `OPEN` that neither
affirmation nor denial follows.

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

The first three readings all warrant Mary’s title (T). To see
what turns on the choice of name, we need the last column.
In *Explicit identity*, the registered reading `431`, the same
identification (I) lets us attribute both the child’s birth (C)
and his suffering (H) to the Word. *Birth alone* gives us the Word’s
birth (W) directly. We still know that the child suffered, but
we have lost the reason for saying this of the Word. *Both events*
restores that conclusion (P) by naming the Word directly in §2 as
well. The editor now has two independent choices of name to justify.

Even the identical answers in the last two rows conceal a difference.
The reply supplies neither event under the name `child`. *Unresolved*
retains both, along with union and a count of one subject. Knowing
how many subjects there are still gives us no rule for identifying
these two names. Withholding I asserts neither distinct persons nor
a denial of the title.

### Could we cite §2 alone?

In Cyril’s second letter to Nestorius, the [passage on union and birth](../../sources/04-ephesus/case.json#L8-L22)
suffices to establish Mary’s title on the *Explicit identity* reading.
For the Word’s suffering (P) we need that passage and §2 together.
Only the birth passage identifies the child with the Word (I),
and only §2 supplies the child’s suffering (H). The passage on
one Son supplies neither.
Here the [supplier theorem](../research/theory.md#one-theorem-about-all-selections)
explains why joining passages makes a difference. Each premise
of **passion** comes from a passage that cannot establish P on
its own. P is the only conclusion in the letter that requires us
to read across passages.

We can now cite two works by Cyril for the same conclusion. In
[Anathema XII](#cyril12--cyril-of-alexandria-twelve-anathemas) he
names the Word as sufferer outright, whereas our reading of the
letter starts from the suffering of the child. To share a proof,
both texts would have to supply the same starting premises.

Three other texts, as the editor reads them, also bear witness to
the Word’s suffering. In [Gregory’s Letter 101](../../sources/catalog.json#L175-L189)
the editor takes the wider argument to affirm the event directly,
though the adjective παθητὸν alone describes only a capacity for suffering.
Leo’s Letter 28 and
[Constantinople II, Anathema 10](../../sources/06-one-nature/case.json#L31-L34)
allow us to infer suffering from crucifixion, a premise absent from
the registered reading of Cyril’s letter.

None of the four supplies both the child’s identity (I) and his
suffering (H). Together these form the
only [minimal set of premises](../research/common-ground.md#when-can-an-editor-use-the-old-groups-alone)
requiring two passages of Cyril’s letter. Removing either premise
breaks the argument. Joining the passages thus adds four agreements
but **no new proof in common**. All 37 previously shared minimal sets
survive, counting each partner and each affirmation or denial separately.

Perhaps §2 itself identifies the child with the Word (I) or names
the Word as sufferer (P). We can test what that would mean for
citation without giving up the argument from the birth passage.
Where the first table replaced premises, the
[comparison with all 21 other witnesses](../../tests/test_warrant_scope_431.py)
keeps every premise of the letter and adds I or P to §2 alone.

| Premises for the passion in §2 | P from §2 alone | Agreements gained by joining passages | Witnesses sharing a proof of P with the letter |
| --- | --- | --- | --- |
| H | `OPEN` | 4 | None |
| H and I | `SUPPORTED` | 0 | None |
| H and P | `SUPPORTED` | 0 | Cyril12, Gregory101 |

Either addition lets us cite §2 alone for all four agreements
without changing what follows from the whole letter. But if §2
repeats the identification, the proof still needs the child’s
suffering (H), which the anathema lacks. Only a direct attribution
to the Word gives us the same assertion to cite in both works by
Cyril and, on the stronger reading, in Gregory. Leo and the council
still rely on crucifixion.

To choose among these readings we would need the words of §2.
How does Cyril name the sufferer there, and does he rely on the
earlier identification?

### How much of the letter must we cite for the whole comparison?

Suppose we want to preserve everything we can prove from premises
common to Cyril’s second letter and [Nestorius’s reply](../../sources/04-ephesus/case.json#L25-L36).
We need two passages from Cyril. His discussion of union and birth
(B) covers two points the letters share. The Word is God, and Mary
did not bear him in his divinity. To include their shared denial
of suffering in his divinity, we also need §2 (S).
**The shortest citation is BS.**

When we compare Cyril’s letter with the [Definition of Chalcedon](../../sources/05-chalcedon/case.json#L8-L24),
we need a third passage. Both texts identify Mary’s child with
the Word, affirm the child’s human birth, and call the Word God.
Together these premises from B warrant the title Mother of God.
S supplies the shared denial of divine suffering. Only the
passage on one Son (O) gives Cyril’s count of one subject. The
shortest citation is now **BOS**.

Why couldn’t we take the identification from Chalcedon and cite
just §2 for the child’s suffering? That would let us infer that the
Word suffered in the flesh by pooling the texts. Here we want to
know what each can establish on the same grounds. Chalcedon supplies
no premise about suffering under the name `child`, and Cyril’s
passage on suffering alone supplies no identification.

What makes O indispensable here is that no inference from the other
common premises yields the count. The [least basis theorem](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable)
extends this test to the whole comparison. We begin with what both
witnesses grant directly and draw all the conclusions those grants
license. A claim in this set is a **root** if no rule can derive it
from premises in the set. A shorter citation must supply each
root directly, since it can draw on no premises outside the set.
Since no chain of rules leads back to its own starting point, we can
recover every other claim from the roots in order of dependence.

We can therefore [find the minimal citations](../../casaubon/agreement.py#L503)
by choosing a passage for each root and discarding any selection that
contains a smaller sufficient one. The roots depend on the witness.
Suppose, for the sake of comparison, that an editor can quote the
identity of the child with the Word (I), the child’s suffering (H),
and the Word’s suffering (P) separately. With a reader who grants
all three, omitting the direct assertion of P costs us one proof
but preserves every conclusion,
since **passion** takes us from I and H to P. With a reader who
grants only P, that very assertion becomes a root. Quoting I and H
alone would leave us with no common ground for P.

### Which differences can another question reveal?

If we ask only about Mary’s title, the child’s suffering never
enters the argument. The theorem [WordBirthObservations.reconstruct](../../agda/Pooling.agda#L215-L275)
covers speakers who pool their premises and may grant only the
child’s human birth (C), his identity with the Word (I), the Word’s
divinity (D), and his human birth (W). Setting aside grants irrelevant
to the title brings the first three readings under this theorem.

Since no one can grant the title directly here, the last step must
be **title**, which requires W and D. Only **birth** can supply a
missing W, from I and C. Thus *Explicit identity* needs C, I, and D,
while *Birth alone* and *Both events* need W and D. Dropping D
defeats either route. The editor’s reading of the Catholic–Assyrian
declaration of `1994` shows why the restriction matters. There the
title is a premise in its own right.

What else could distinguish two accounts that are
[equivalent for the title](../research/minimal-pool.md#which-private-states-can-share-a-message)?
We can compare the [whole closure](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
all the affirmations and denials that follow. Two editors begin with
any common background of signed grants. One adds C and I, the other
W. Apart from the affirmations C and I themselves, **only the Word’s
human suffering (P) can differ**.

Both editors have W, so they can use **title** on exactly the same
terms. Among the [rules](../../casaubon/corpus.py#L68-L77), only
**birth** uses C. The one remaining use of I is **passion**. If the
background gives us the child’s suffering (H), the first editor can
therefore prove P. The second needs I to do the same, unless the
background already gives P or supplies `crucified(word,human)`,
from which **cross** yields P.

This exhausts the possibilities because no rule produces H, I, or
crucifixion, and none uses P as a premise. P differs exactly when
the background contains H but none of I, P, or the crucifixion.
Even a shared denial leaves this reasoning intact, though it may
change a verdict to `BOTH`, meaning the claim and its denial both
follow. Both signs of the title agree under every common addition.

For agreement on **all** the remaining signs to hold now and under
every future common addition, the background must already supply I,
P, or the crucifixion. Any one suffices as grants accumulate. If none
is present, adding H alone exposes the difference. The registered
reading of §2 gives us just that test by naming the child as sufferer.

**Reproduction** · The [offline test](../../tests/test_foundations_birth.py)
checks the five readings, deletes each grant in turn from the successful
rows, and tries all 16 subsets of the four background signs above.
The general claim rests on the rule argument. The checked-in transcript
certificates do not cover these alternative assignments.

```sh
python3.12 -B -m unittest tests.test_foundations_birth
```

## Cyril12 and Leo28 · Two routes from crucifixion

### Cyril12 · Cyril of Alexandria, Twelve Anathemas

[cyril-cross](../../sources/catalog.json#L125-L140) · [Early Church Texts · Greek text](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)  
**Anathema 12, object of the required confession**

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

**Local gloss** · The Word of God having suffered in flesh and been crucified in flesh.

An anathema is a formal condemnation. Does Cyril leave readers to
infer suffering from crucifixion? Both participles name the Word
of God as their subject. The editor’s reading of
[Twelve Anathemas, 12](../../sources/04-ephesus/case.json#L51-L60)
takes each occurrence of σαρκὶ to specify the human respect. On that
reading the content of the required confession supplies **both** direct
grants, `suffered(word,human)` and `crucified(word,human)`. A narrower
sense of bodily tissue would require a distinction the vocabulary
lacks. Withholding both grants would leave suffering open.

In our reading of Cyril’s second letter to Nestorius, we needed
the birth passage to identify the child who suffered. Here we
can cite παθόντα σαρκὶ directly. Even without those words, the
rule **cross** lets us infer that the Word suffered in the flesh
because he was crucified in the flesh. Since [the program keeps the direct proof](../../casaubon/dialogue.py#L110-L132),
we can see the inference at work more easily in Leo’s letter to
Flavian, where the editor records only the crucifixion.

### Leo28 · Leo I, Letter 28 to Flavian

[leo-cross](../../sources/catalog.json#L141-L155) · [Latin Wikisource · Letter 28](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)  
**V, opening paragraph**

> Et rursum Filius Dei crucifixus dicitur ac sepultus

**Local gloss** · And again the Son of God is said to have been crucified and buried.

May we infer that the Word suffered in the flesh from what Leo
says about the Son of God? In the [reading of Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L69),
the editor identifies the Son with the Word (`word`) and takes
*dicitur* to license saying of the Son himself that he was
crucified. Burial has no predicate here.

Where does the qualification *in his humanity* come from? The
quoted Latin leaves the matter unstated. According to the
[case notes on the English excerpts](../../sources/04-ephesus/README.md#L16-L21),
[Leo’s letter](https://www.newadvent.org/fathers/3604028.htm) goes on
to contrast the Son’s humanity with his divinity. The editor uses
that account of suffering to specify in what respect the Son was
crucified. The sole grant is `crucified(word,human)`, so **cross** supplies
suffering in that same respect, `suffered(word,human)`.

If *dicitur* merely reports what others say, the grant falls away
and suffering remains `OPEN`. Neither the claim nor its denial
follows from this excerpt on that reading. If we keep the grant
and also take Leo’s words about suffering as a direct assertion,
the verdict stays `SUPPORTED`, but we can now cite the suffering
itself, just as we can in Cyril’s Twelfth Anathema. Neither excerpt
supplies a denial of divine suffering in these readings. We keep
both separate from Cyril’s second letter to Nestorius (`431`).

### Which clause can a summary leave to inference?

Cyril’s Twelfth Anathema asks readers to confess that the Word
suffered in the flesh and was crucified in the flesh. The second
clause supplies the one premise we take from Leo’s letter to Flavian.
If we keep just that clause of the anathema, we can still infer
suffering from either text by **cross**.
We lose no conclusion from the anathema itself. Keeping only the
first clause would cost us the crucifixion, since no rule derives it.

Can we still spare παθόντα σαρκὶ when the other witness gives us
no grounds for inferring suffering from crucifixion?

The [test for a shorter citation](#how-much-of-the-letter-must-we-cite-for-the-whole-comparison)
applies even to a single clause. If the remaining common premises
recover it, we can repeat every argument that used it. Among
[the 21 other witnesses](../../tests/test_warrant_warrant_Cyril12.py),
only Gregory’s Letter 101 loses a common proof with Cyril when we
omit the first clause. On the wider reading, Gregory affirms the
Word’s suffering but supplies no premise for **cross**. Each text
still supports the event independently. If we grant only the
capacity expressed by [παθητὸν σαρκί](../../sources/catalog.json#L175-L189),
there was no common assertion of the event to lose.

If we keep only Cyril’s first clause, we lose agreement on the
crucifixion with Leo and [Constantinople II in 553](../../sources/06-one-nature/case.json).
All three still support the Word’s suffering. Cyril names it
directly, while Leo and the council each give us grounds to infer
it. Yet the crucifixion was the only premise the anathema shared
with either witness. Without it **both conclusions** disappear
from what each pair can prove on common grounds.

Suppose we also credit the council with a direct affirmation of
suffering. That requires us to identify the Word as the one who
willingly suffered in the flesh in [Anathema 3](../research/agreement-topology.md#what-did-the-council-itself-say).
The crucifixion in Anathema 10 remains a premise. Now either
omission from Cyril’s confession costs us a shared premise with
two witnesses. Gregory and the council share suffering with Cyril,
while Leo and the council share crucifixion.

The council appears in both lists. Yet if we keep only Cyril’s
second clause, he and the council can still establish suffering
from crucifixion. If we keep only his first, they now lose just
the crucifixion. Counting partners whose conclusions on common
grounds change still gives **one for suffering and two for crucifixion**.

Can we use Cyril’s confession to settle whom Mary bore? Even in
full it names the Word at the passion without identifying Mary’s
child. Both human and divine birth of the Word from Mary remain
`OPEN` in all three records of this excerpt. It is the [second letter](../../sources/04-ephesus/case.json#L8-L19)
that identifies the child with the Word, allowing us to attribute
the human birth to him while expressly denying birth in his divinity.

## Can two readers agree on every premise and still lack a common proof?

Two readers of Cyril of Alexandria agree that the Word suffered
in the flesh. One appeals to the identity of Mary’s child and the
other to the crucifixion. To see whether they can make either
argument together, we give them the same premises and vary only
the inferences they accept.

From Cyril’s second letter to Nestorius (`431`) both take the
identity of the child with the Word (I) and the child’s human
suffering (H). As in the [earlier comparison](../research/theory.md#what-if-the-inference-itself-is-in-dispute),
we shorten the confession in the Twelfth Anathema (`Cyril12`).
We keep the Word’s crucifixion in the flesh (K),
`crucified(word,human)`, and omit the explicit statement that he
suffered in the flesh.

Reader A allows only **passion**, the step from the child’s
identity and suffering to the Word’s suffering. Reader B allows
only **cross**, the inference from crucifixion to suffering.
These are hypothetical choices about which texts to combine and
which rules to accept. We attribute neither choice to Cyril or Leo I.

For P, the Word’s suffering in his humanity, the
[rules](../../casaubon/corpus.py#L70-L73) give exactly two minimal
arguments on these grants. Each is minimal in the sense that removing
any premise or rule it uses breaks that argument. The last two
columns show what each reader would still have to accept.

| Direct grants | Required rule | A lacks | B lacks |
| --- | --- | --- | --- |
| I and H | passion | nothing | passion |
| K | cross | cross | nothing |

Both readers can affirm exactly the same four claims, I, H, K, and P.
An editor allowing both rules can prove P on their common grants.
Pooling the readers’ permissions would likewise authorize both
arguments. But each row shows a step one reader declines to take.
With only the grants and rules they share, P remains `OPEN`.
They can neither affirm nor deny it on those terms.

Restoring παθόντα σαρκὶ as a direct grant of P changes **neither
reader’s closure**, the set of claims and denials each can establish.
It gives them a third minimal argument, P alone, which survives
even if both withhold every rule. If both add `!suffered(word,human)` to the abbreviated record, their
shared premises and rules yield only the denial (`OPPOSED`), while
each reader separately can prove both the claim and its denial (`BOTH`).
That hypothetical denial concerns the human respect. Cyril’s denial
in §2 of his second letter concerns the divine respect.

### When must agreement survive a dispute over rules?

With the premises fixed, when must two readers who reach the same
conclusion share a way of reaching it?
The [least support criterion](../research/common-ground.md#why-do-all-the-denials-survive)
applies if every subset of permissions is allowed. For each minimal
argument on these grants, we keep only the rules it requires. We discard
duplicates and any set containing a smaller sufficient set. Every
proof uses finitely many inputs, so we can always narrow them down
to a minimal argument. Conversely, anyone who permits its rules can
replay it on the fixed grants.

For a reachable affirmation or denial, **every pair of successful
readers has a common proof exactly when one minimal permission set
remains**. A unique set must lie in both readers’ permissions. If
at least two remain, we can give the readers different minimal
sets. Each succeeds, but the permissions they share form a proper
subset of each minimal set and so cannot suffice.

On I, H, and K we saw the two sets, **passion** alone and **cross**
alone. Restoring P leaves only the empty permission set after
minimization, since a direct assertion needs no rule. There are
still three minimal arguments if grants too may vary. This applies
the finite support argument to permissions. The [Agda proof](../../agda/EvidenceLattice.agda#L31-L53)
concerns grant contexts under fixed rules.

### Reproducing the comparison

Can two readers of Cyril’s second letter to Nestorius and Cyril’s
Twelfth Anathema share a proof of the Word’s human suffering (P)?
We give A and B the same three premises but different rules.
A allows only the step from the child’s identity with the Word (I)
and the child’s suffering (H) to P, the rule **passion**. B allows
only the step from the Word’s crucifixion (K) to P, the rule **cross**.

The [Python audit](../../casaubon/standpoints.py) uses `ground_gaps` to
find what each reader lacks for each possible proof. It searches
the union of their direct grants and makes every registered rule
explicit, even one neither reader permits. Each key in the result
is a minimal pair of grants and permissions returned by `grounds`.
Its value gives the missing inputs for A and B in order. Two empty
differences on the **same** key establish a common argument. The
audit covers one sign at a time and may have exponentially many
minimal arguments. The four verdicts from `compare` check both signs
for the editor on the common grants, each reader separately, and
the readers on their shared grants and permissions.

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
grants and two permissions. Of the two arguments for suffering,
only **passion** uses the identification of Mary’s child with the
Word. That premise can also help establish Mary’s title.

### What would give the readers common grounds for both claims?

What if the readers differ over the premises themselves? This time
we want a common argument for calling Mary Mother of God as well
as one for the Word’s suffering in the flesh.

Suppose A and B agree that Mary bore the child in his humanity (C),
that the Word is God (D), and that the child suffered in his
humanity (H). A follows
the [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L19)
in identifying the child with the Word (I). B instead names the Word
directly at the birth (W) and takes only the crucifixion (K) from
Anathema XII. These are the readers’ entire hypothetical records.
In particular, B’s abbreviation leaves out the very affirmation of
suffering that the registered reading of `Cyril12` supplies.

Both readers initially permit **birth**, **title**, **passion**, and
**cross**. Each can defend Mary’s title (T) and the Word’s human
suffering (P), yet both questions remain `OPEN` on their common
premises. Pooling their records would conceal what each would have
to concede. For a common proof of T, either B must accept I or A
must accept W. For P, either B must accept I or A must accept K.

**B can meet both requests by accepting I once.** The readers could
then name the Word as the subject of both events while keeping the
human respect fixed. If B withholds I, A must accept both W and K.
Both solutions are minimal. Although the second asks for more grants,
neither of its two grants can be spared.

Suppose B still accepts **birth** but withholds **passion**. B can
still argue from crucifixion, so each reader keeps both conclusions.
Now accepting I would give B a proof of the title in common with A
while leaving them divided over §2. For a common proof of suffering
B could also accept **passion**, or A could accept K. Together with
the option of A accepting W and K without any change on B’s side,
that makes three minimal solutions. Withholding **passion** supplies
no denial of suffering.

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

For Mary’s title (T) and the Word’s human suffering (P),
`joint_ground_gaps` finds the minimal additions that would let
readers A and B share a proof of each claim. Like `ground_gaps`,
it considers the union of their direct grants and all registered
rule permissions. Each pair in `additions` gives A’s and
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

In his second letter to Nestorius, Cyril defends calling Mary
Mother of God so explicitly that an editor might record the title
as a premise. Our reading leaves it to inference. Would a historian
citing Cyril alongside another witness notice the difference?

Adding the title to the letter’s nine grants (`431`) and then withdrawing it
leaves all fourteen affirmations and denials intact. The letter still
agrees on exactly the same conclusions with each of the other 21
witnesses read separately. A **common argument**, however, must
start from premises both witnesses grant. By the [fixed witness test](../research/theory.md#when-is-a-particular-comparison-safe),
removing a premise changes what the pair can prove together on those
grounds precisely when the partner grants it and the remaining common
premises cannot recover it. If the partner omits it, the common
premises never change. If a common proof survives, it can replace
the premise wherever it was used.

Four witnesses lose a common argument with Cyril for just one
claim, Mary’s title. Two show why it matters whom we name at the
birth. The [Catholic–Assyrian declaration of 1994](../../sources/04-ephesus/case.json#L37-L50)
and [Constantinople II in 553](../../sources/06-one-nature/case.json#L12-L34)
both name the Word as born of Mary in his humanity and affirm his
divinity. Neither mapping grants the child’s birth under the name
`child`, the starting point for **birth** in our reading of Cyril.
If we also grant the Word’s human birth directly in `431` and
leave it in place when we withdraw the title, both comparisons retain
the argument from birth and divinity.

Even that addition cannot help [Constantinople III in 681](../../sources/07-wills/case.json#L8-L15)
or [Gregory’s Letter 101](../../sources/12-gregory/case.json#L12-L16).
Neither selection grants the Word’s human birth from Mary.
[Chalcedon in 451](../../sources/05-chalcedon/case.json#L11-L18)
keeps a common proof throughout because it shares even the longer
route through the child’s birth and identity with the Word.

Withdrawing the identity from the original nine grants has a more
radical effect. Even a reader of Cyril alone loses the identification
and all three claims that depend on it, the Word’s human birth, Mary’s
title, and the Word’s suffering in the flesh.

The [`trial_grant_losses` comparison](../../casaubon/supports.py) and
its [test](../../tests/test_warrant_warrant_431.py)
allow an editor to record the title and the birth independently. The
indexed denial about the origin of divinity stays fixed throughout.
Deciding whether Cyril himself states the Word’s human birth independently
of the identification would require the positive wording of the birth
passage beyond that excerpt.

### In 1994, whose title is it?

According to the [local account of the Catholic–Assyrian declaration](../history/where-to-begin.md),
the paragraph on Mary’s titles opens with “That is the reason why”.
What are the two churches explaining? They might be saying why
both call Mary *Theotokos*, Mother of God, or why each can accept
the other’s way of naming her. On either reading, the preceding
paragraph supplies a reason. As the editors understand it, Mary
bore the Word in his humanity, and the Word is God. Both churches
could therefore understand whom the title names even if only one
used it.

The [1994 mapping, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
grants *Theotokos* directly alongside *Christotokos*, Mother of
Christ. To test the more cautious reading, we withhold only
*Theotokos*. The editor’s **title** rule lets us infer it from
the account of the birth and the Word’s divinity. All eight
affirmations and denials we could derive from the declaration still
follow. Every witness that agreed with it when read separately
still does.

Yet of the three other witnesses that grant the title directly,
only [Constantinople II](../../sources/06-one-nature/case.json#L12-L34)
can still establish it from premises shared with the declaration.
In the mapping, Anathemas 2–3 supply the Word’s human birth from Mary
and Anathema 10 his divinity. Together these suffice even without
the title in Anathema 6. For [Gregory’s Letter 101](../../sources/12-gregory/case.json#L12-L16)
the title was the sole common premise. [Constantinople III](../../sources/07-wills/case.json#L8-L15)
still shares the Word’s divinity, the union, and the confession of
one subject. None of these tells us that Mary bore him. The same
test thus explains why Gregory and the council of 681 alone lose
the common argument despite the difference in how much they share.

Would keeping the title allow us to dispense with the sentence about
the birth instead? The title identifies the one born as God without
specifying in what respect he was born. The editor gives us no rule
to recover that respect from the title, and the declaration lacks
the two premises we use in reading Cyril’s second letter to
Nestorius. There we start from the child’s human birth from Mary
and his identity with the Word. If we withhold the Word’s
human birth alone from the declaration, we can no longer establish
it from the rest of that document. Cyril and Chalcedon both reach it by way
of the child’s identity, so we lose agreement with them as well as
with Constantinople II in 553. Only with the council of 553 had the
birth itself been a common premise.

The distinction matters for attribution. On the reading that the
churches recognize one another’s usage, a historian could still
reconstruct a reason for the title while declining to cite both
churches as directly professing it. To decide between the readings
we would need the wording that identifies who uses each title and
what the churches jointly affirm about that use. The connective
alone cannot settle this, and the local catalog has no transcription
of the [declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html).

## Try the readings side by side

Does it matter for the title Mother of God whether we record
the Word’s birth directly? The [interactive proof](../visualize.md#how-the-same-answers-can-conceal-different-premises)
compares two readings of Cyril’s second letter to Nestorius.
In both, we infer that Mary bore the Word in his humanity because
she bore the child in his humanity and the child is the Word.
The second reading also grants the Word’s human birth directly.

The Catholic–Assyrian declaration of 1994 and the Definition of
Chalcedon agree with both readings of Cyril’s letter that the Word
is God. To warrant the title on common grounds, each pair must
also establish that Mary bore the Word in his humanity.

The declaration grants that birth directly. In the editor’s
mapping it supplies neither premise from which we infer that birth
in Cyril’s letter. Only the second reading therefore shares an
argument for the title with the declaration. Chalcedon shares both
the child’s human birth and his identity with the Word, so both
readings succeed. Each claim in the diagram opens its evidence
and a certificate for the selected premises.

```sh
python3.12 -B -m casaubon visualize proof -o ephesus.html
```

### Reproduction from the repository root

The [1994 comparison](../../tests/test_warrant_warrant_1994.py)
checks what happens when we omit either Mary’s title or the Word’s
human birth from the declaration, comparing it with all 21 other
witnesses. To isolate the direction of the inference, start a
separate empty dialogue session. Both readers grant the Word’s
divinity. A adds the human birth and B the title, each for that
reader alone.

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
show how far Cyril’s letter and Nestorius’s reply each take the
argument for the title.

```sh
python3.12 -B -m casaubon catalog --case 04
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
```

In a [fresh session](../dialogues/README.md) opened with
`python3.12 -B dialogue.py`, the hypothetical readers start without
shared grants, commitments, or readings. Each selects one document
independently. C reads Cyril’s second letter and N reads Nestorius’s
reply. A reads Cyril’s Twelfth Anathema, L reads Leo’s letter to
Flavian, and R reads the Catholic–Assyrian declaration. The comments
give the expected answers. A successful `by` prints `APPLIES`
followed by the judgment.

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

“God suffered” seems to draw opposite answers from C, who reads
Cyril’s letter, and N, who reads Nestorius’s reply. Although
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
fragment, local commitments, and rules.

R can affirm both titles without any such addition because the
[1994 reading](#in-1994-whose-title-is-it) grants both directly.
R’s selection adds neither title to the earlier letters.

## Check the original exchange

Can C, reading Cyril’s second letter, and N, reading Nestorius’s
reply, each establish that Mary is Mother of God? The [original 12 judgments](../../sources/04-ephesus/dialogue.txt)
can be replayed from the repository root with `python3.12 -B -m casaubon run 04`.
The contrast survives when only lines 2, 3, 8, and 10 remain in a
fresh session with no readings, documents, or commitments.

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
the 1994 omissions, the extended Python dialogue with the two excerpt
keys, or the historical readings.

Cyril’s closing denial sets a limit on what *Theotokos* can mean.
Mary gave birth to the Word in his humanity without giving his
divinity a beginning. A summary that names the Word as her son
preserves the title, but it can hide the reason for using that
name. If §2 names only the child as sufferer, we need that reason
again. It is because the child is the Word that we can say the
Word suffered in the flesh.
