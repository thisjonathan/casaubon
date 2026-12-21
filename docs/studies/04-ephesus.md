# Ephesus · Whom did Mary bear, and who suffered?

In explaining why Mary may be called *Theotokos*, Cyril denies that
the Word’s divinity began with her. What, then, does the title say about
Mary? On the reading of his second letter examined here, it identifies
whom she bore. The child born of her in his humanity is the Word, and
the Word is God. Although the selected premises of Nestorius’s reply
also affirm the Word’s divinity, they leave the child’s identity open.
That is why we can derive the title from the reading of Cyril’s letter
while the question remains undecided in the reply.

The force of Cyril’s identification becomes clearest away from the
birth passage. It allows the reader to say of the Word that he suffered
in the flesh, just as it allows the reader to say that he was born of
Mary. An editor who names the Word directly at the birth can recover
the title. Whether that choice yields [both conclusions](#does-the-same-subject-carry-over-to-the-passion)
depends on what the editor does with the child in the account of the
passion.

The [case notes](../../sources/04-ephesus/README.md#L3-L10) and
[case mapping](../../sources/04-ephesus/case.json) supply the wider
readings behind the four excerpts and English glosses in the local
catalog. The notes distinguish Cyril’s received second letter from the
condemned reply in the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm).
The comparison with Athanasius draws directly on the local Greek XML.
External links identify sources. No external edition was consulted for
this study.

## 431 · Cyril’s second letter to Nestorius

[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)  
**Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local gloss** · Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

If *Theotokos* meant that Mary brought divinity into existence, Cyril’s
own explanation would count against the title. The phrase τὴν ἀρχὴν τοῦ εἶναι
concerns a beginning, and Cyril denies that the Word’s divinity took
its beginning from Mary. The catalog reports access only to the indexed
passage and links it to one signed grant, `!originates(mary,divine)`.
The initial `!` records what the reading denies.

To see how Cyril could nevertheless defend the title, the
[editorial reconstruction](../../sources/README.md#where-the-interpretation-enters)
leaves it out of the premises, or grants, even though Cyril discusses
it. The positive argument begins instead with the child. In the wider
reading of [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15),
Mary bore the child in his humanity, and that child is the Word.
The order of the terms in `born(Person,Person,Nature)` matters here.
They name the child, the mother and the respect in which the child was
born. Two [rules](../../casaubon/corpus.py#L68-L77) show what changes
when we identify the child.

1. **birth** combines `sameperson(child,word)` with `born(child,mary,human)`
   to obtain `born(word,mary,human)`. We can now name the Word as the
   one born of Mary while keeping the birth human.
2. **title** combines that birth with `god(word)` to obtain
   `theotokos(mary)`. The divinity of the one born warrants the title
   even as the separate denial `!born(word,mary,divine)` remains in force.

The distinction between the person and the respect governs the reading
of §2, [Cyril II, suffering](../../sources/04-ephesus/case.json#L16-L19).
In [`suffered(Person,Nature)`](../../casaubon/corpus.py#L37-L43) the
first place belongs to the sufferer and the second tells us in what
respect he suffered. Given `suffered(child,human)` directly, **passion**
uses the very identification that warranted **birth** to derive
`suffered(word,human)`. The mapping also grants `!suffered(word,divine)`.
Identity licenses just these two transfers, and neither runs backwards.
What reason might a writer give for speaking of the Word in this way?

## Athanasius · Why speak of the Word’s birth if the body was born?

In [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
Athanasius of Alexandria reports that theologians speak of the Word
eating, drinking and being born. His own distinction seems at first to
make their language harder to defend. It was the body that was born and
nourished as a body, while the Word orders all things. His explanation
turns on whose body it was.

> λέγεται δὲ περὶ αὐτοῦ ταῦτα, ἐπειδὴ καὶ τὸ σῶμα ἐσθίον καὶ τικτόμενον καὶ πάσχον, οὐχ ἑτέρου τινός, ἀλλὰ τοῦ Κυρίου ἦν·

**Tentative local gloss** · These things are said of him because the body
that ate, was born and suffered belonged to no one else but the Lord.

Suffering enters the list just as Athanasius passes from reporting
what theologians say to giving his own reason for saying it. We might
take their personal language as shorthand for what happened to the body
alone. Yet at the close of §18.1 Athanasius explains why such speech
became fitting once the Word became human. It shows that he truly had
a body. On this reading the Word can be named as sufferer because the
body was his, and the body accounts for the respect in which he suffered.

How far does that take us toward Cyril’s title? Athanasius tells us
whose body suffered, but §18.1 names no mother. And where Cyril’s
`sameperson(child,word)` identifies two personal names, the body is
no second name for Mary’s child in the calculus. Even if we grant
`suffered(word,human)` directly alongside `god(word)`, the mother’s
place in `born` remains unfilled.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`incarnation` as a reader key only. The passage adds no case grant.
The following hypothetical trial isolates what a reader T would still
need in order to infer the title.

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

The first three questions return `OPEN`. Neither an affirmation nor a
denial follows in this fragment for the identity, the birth from Mary
or the title. Once T supplies the human birth from Mary directly, the
last question returns `SUPPORTED`. T has supplied what Cyril’s reading
derives by **birth**, and **title** needs only that birth and the Word’s
divinity. The comparison establishes no dependence between the authors.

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

The caution about bodily suffering concerns the susceptibility of the
Son’s divinity. The mapping renders that caution as a denial of suffering
in the divine respect, `!suffered(word,divine)`. If we extended it to
the human respect, the question whether the Word suffered in the flesh
would be `OPPOSED`. On the narrower reading it stays `OPEN`. The reply
as mapped here supplies neither the child’s suffering and identity needed
by **passion** nor the crucifixion from which **cross** could infer
suffering.

The difficulty recurs at the birth. The wider reading of the
[Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L36)
also grants `god(word)`, `!born(word,mary,divine)` and `christotokos(mary)`.
Since the Word’s divinity is already granted, **title** lacks just
`born(word,mary,human)`. To establish it by **birth** we would need
both the child’s human birth and the identification of that child with
the Word. Neither is available. The preference for *Christotokos* gives
us no count of two subjects and no denial of *Theotokos*. The latter
title remains `OPEN` in this fragment, which cannot establish that
Nestorius rejected it.

Could the difference between the letters turn on Cyril’s denial about
the origin of divinity? The [reduced dialogue in case 10](10-premises.md#reduce-the-proof-by-deletion)
separates that denial from the proof. In this constructed exchange A
grants the child’s human birth while B supplies the identification and
the Word’s divinity. Comparing their individual conclusions would leave
us with two readers unable to prove the title. Pooling their premises
for one question recovers both steps of Cyril’s argument while the
origin question stays `OPEN`. The denial tells us how Cyril limits the
meaning of the title. The proof turns on whom Mary bore.

## Does the same subject carry over to the passion?

The [earlier deletion test](../research/hidden-bridges.md#three-premises-in-one-fragment)
left `child` at the birth and withheld the premise identifying the child
with the Word. But an editor who understands Cyril to be speaking of
the Word throughout the birth passage could write `word` in the first
place of `born` from the outset. The title would follow as before.
That choice settles the reference at the birth while leaving the
editor to decide whom `child` names in §2.

The [case notes](../../sources/04-ephesus/README.md#L3-L10) attribute
the human birth to the Word and so motivate either way of recording it.
An editor who names the Word directly might do so again in §2, or
retain `child` there until the passage itself warrants a transfer.
The indexed words cannot decide between these policies. In
`cyril-birth`, τὴν ἀρχὴν τοῦ εἶναι falls under the denial about divinity
and gives no positive account of whom Mary bore. Nor does the phrase
πάθους σωματικοῦ δεκτικήν in `nestorius-passion`, about susceptibility
to bodily suffering, offer a competing identification of the child.

The first four readings keep six grants from `431` fixed. Alongside
the one catalog grant `!originates(mary,divine)` stand **D**
(`god(word)`), `union`, `count(subjects,one)`, `!born(word,mary,divine)`
and `!suffered(word,divine)`. The last reading uses the four reply
grants alone. Each row gives a complete assignment of premises.
[`assess`](../research/observations.md#a-family-of-mappings-for-augustine)
draws the consequences of each assignment separately.

The initials distinguish the names given to the subject at the two
events. **C** and **W** mean `born(child,mary,human)` and
`born(word,mary,human)`. **H** and **P** mean `suffered(child,human)`
and `suffered(word,human)`. **I** is `sameperson(child,word)` and
**T** is `theotokos(mary)`.

| Reading | Variable grants | I | W | T | P |
| --- | --- | --- | --- | --- | --- |
| Explicit identity | C I H | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| Birth alone | W H | OPEN | SUPPORTED | SUPPORTED | OPEN |
| Both events | W P | OPEN | SUPPORTED | SUPPORTED | SUPPORTED |
| Unresolved | C H | OPEN | OPEN | OPEN | OPEN |
| Reply | Nestorius | OPEN | OPEN | OPEN | OPEN |

The first two readings agree about Mary even though only the first,
which reproduces `431`, can use the identity of her child to name the
sufferer. In the hypothetical *Birth alone* reading the editor replaces
C and I by W. That settles whom Mary bore but leaves H, the child’s
suffering, without a premise connecting it to the Word. In *Both events*
the editor makes the same hypothetical change at the birth and also
replaces H by P. The agreement with the first row on suffering owes
everything to this second decision about §2. What the first reading
proves, the third grants.

The last two rows look identical across all four questions. Yet
*Unresolved* retains both events under the name `child`, whereas the
reply supplies neither. The fourth row tests how much the wider reading
of Cyril can do without I. Even union and a count of one subject together
cannot identify these names. Withholding I asserts neither distinct
persons nor a denial of the title.

### Which differences can another question reveal?

Why can the title tell us so little about how the editor read §2?
[WordBirthObservations.reconstruct](../../agda/Pooling.agda#L215-L275)
characterizes the pooled title for speakers restricted to local grants
C, I, D and W. The positive argument in the table reduces to this result
once irrelevant grants are removed. In the absence of a direct grant of
the title, the last step must be **title**, which requires W and D.
If W itself needs proof, only **birth** can supply it, from I and C.
Hence C, I and D are indispensable in the first row, W and D in the
next two. Dropping D defeats either route. The direct title in `1994`
shows why the restriction matters.

The [equivalence for the title](../research/minimal-pool.md#which-private-states-can-share-a-message)
suggests a stronger question. If we could inspect the
[whole closure](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
every affirmation and denial that follows, how much more could we
learn? Suppose two editors start with any common background of signed
grants. One adds C and I, the other W. Apart from the positive signs
C and I themselves, **only P can differ**. It differs exactly when the
background contains H and contains none of I, P or `crucified(word,human)`.

Both editors have W, so every use of **title** is available to both.
The [rules](../../casaubon/corpus.py#L68-L77) use C only for **birth**,
and the only other use of I is **passion**. Here H suffices for the
first editor, who already has I. The second needs I from the common
background. If that background supplies P directly or crucifixion
from which **cross** yields P, the difference disappears. No rule
produces H, I or crucifixion, and none consumes P. This exhausts the
possibilities even if a shared denial changes a verdict to `BOTH`.
In particular the editors agree on both signs of the title under
every common addition.

Agreement today on **all** the remaining signs will persist under
every future common addition exactly when the background already
supplies I, P or the crucifixion. Any one of these keeps the two routes
in agreement as grants accumulate. If none is present, adding H alone
exposes the difference. The reading of §2 already supplies that test.
There we learn how far the identification travels.

**Reproduction** · The [offline test](../../tests/test_foundations_birth.py)
checks the table, deletes each grant in turn from the successful rows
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

The anathema names the Word in the confession itself. In the reading
of [Twelve Anathemas, 12](../../sources/04-ephesus/case.json#L51-L60),
each occurrence of σαρκὶ gives the human respect, so the content of
the required confession supplies **both** direct grants,
`suffered(word,human)` and `crucified(word,human)`. A narrower sense
of bodily tissue would require a distinction the vocabulary lacks.
Withholding both grants would leave suffering open.

Here both routes to the Word’s human suffering are available without
any premise about Mary’s child. Although **cross** could infer suffering
from crucifixion,
[closure keeps the direct proof](../../casaubon/dialogue.py#L110-L132).
The difference becomes visible in a letter where the reading grants
only the crucifixion.

### Leo28 · Leo I, Letter 28 to Flavian

[leo-cross](../../sources/catalog.json#L141-L155) · [Latin Wikisource · Letter 28](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)  
**V, opening paragraph**

> Et rursum Filius Dei crucifixus dicitur ac sepultus

**Local gloss** · And again the Son of God is said to have been crucified and buried.

The later comparison with [Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L69)
turns on what the quoted Latin leaves unstated. It names the Son of God
but leaves unsaid in what respect he was crucified. The
[case notes on the English excerpts](../../sources/04-ephesus/README.md#L16-L21)
describe the contrast that follows in [Leo’s letter](https://www.newadvent.org/fathers/3604028.htm).
The mapping draws the human respect from that description, identifies
the Son with `word` and takes *dicitur* as licensing personal attribution.
Burial has no predicate.
The sole grant is `crucified(word,human)`, so **cross** supplies
`suffered(word,human)`.

If *dicitur* merely reports what others say, the grant falls away
and suffering remains `OPEN`. If the following language of suffering
counts as a direct assertion, the answer stays `SUPPORTED` but the
trace changes. We would then see the same kind of direct proof as in
the anathema. Neither excerpt key grants a denial of divine suffering,
and both remain separate from `431`.

## Try the readings side by side

### Reproduction from the repository root

The four catalog records give the excerpts underlying the comparison.
The two source queries then show what each letter separately contributes
to the argument for the title.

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

“God suffered” seems to draw opposite answers from C and N. Both name
the Word, but C’s `flesh` selects `suffered(word,human)` while N’s
`divinity` selects `suffered(word,divine)`. Once the questions are
aligned, both letters oppose divine suffering. Only C supports human
suffering, which N leaves open. No speaker borrows another’s premises.

The temporary addition to N’s reading isolates the missing premise at
the birth. `BLOCKED` describes the failure of one rule, so the separate
question about the title tests both signs. The `+` line reports the
status of the birth **before** adding it. With that hypothetical birth
N can prove the title until `pop` restores the earlier grants. Each
`OPEN` means that neither sign follows from the selected fragment,
local commitments and rules.

R can affirm both titles without this experiment. In the
[1994 Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
the paragraphs on Christ’s birth and Marian titles furnish a later
comparison. The mapping [Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
grants both titles directly. The catalog gives no transcription for
this key, and the comparison adds neither title to the earlier letters.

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

N gets `BLOCKED  title needs born(word,mary,human)`. The precision of
that diagnosis depends on selecting the reply. Without it `god(word)`
would also be missing. C gets `APPLIES` and `SUPPORTED` even after
deletion of `C by birth`. Asking about the intermediate step adds no
premise to the argument.

In [Answers 28–32](../../agda/Sessions.agda#L377-L438) a single proof
of the child’s identity does double duty. It allows C to
attribute the birth to the Word, a step on the way to the title, and
to attribute the passion to him. For the reply,
[Answer 33](../../agda/Sessions.agda#L440-L490) distinguishes two
claims about divine suffering. Alongside a derivation of the signed
denial stands a separate constructive proof that any derivation of
the affirmation leads to the empty type.

Python forward closure and backward certificate search share grants
and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The blocked move has no judgment certificate. T’s hypothetical trial,
the extended Python dialogue with the two excerpt keys and the historical
readings lie outside those original answers.

Cyril’s denial about divine origin limits what the title can mean.
Given the Word’s divinity, naming him as the one born of Mary in his
humanity suffices to explain why the title applies. What that answer
alone cannot tell us is how to read §2. If the sufferer there is still
named only as the child, the very premise that seemed dispensable at
the birth gives us reason to say that the Word suffered in the flesh.
