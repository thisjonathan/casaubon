# Ephesus · Whom did Mary bear, and who suffered?

Why does *Theotokos* follow in Cyril’s second letter while the reply
leaves it open? Both letters, as mapped here, affirm the Word’s divinity.
Only the mapping of Cyril supplies an explicit identity premise. It lets
the reader attribute human birth and suffering to the Word while denying
that Mary gave divinity its beginning. Could an editor name the Word
directly at the birth and still recover [both conclusions](#does-the-same-subject-carry-over-to-the-passion)?

The local catalog supplies four excerpts and their English glosses.
The comparison with Athanasius uses the Greek XML directly.
The [case notes](../../sources/04-ephesus/README.md#L3-L10) and
[case mapping](../../sources/04-ephesus/case.json) supply the wider readings.
The notes distinguish Cyril’s received second letter from the condemned
reply in the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm).
External links identify sources. No external edition was consulted for this study.

## 431 · Cyril’s second letter to Nestorius

[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)  
**Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local gloss** · Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

The catalog reports access only to the indexed passage. The phrase
τὴν ἀρχὴν τοῦ εἶναι concerns a beginning. The catalog links the clause to
one signed grant, `!originates(mary,divine)`. If *Theotokos* meant that
Mary brought divinity into existence, Cyril’s own words would count
against it.

The [editorial reconstruction](../../sources/README.md#where-the-interpretation-enters)
takes the title to answer a different question. Whom did Mary bear?
Though Cyril discusses the title, the editors leave it out of the grants.
The positive premises come from the wider mapping of
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
In `born(Person,Person,Nature)` the arguments give child, mother and
respect in that order. Two [rules](../../casaubon/corpus.py#L68-L77)
carry the argument.

1. **birth** combines `sameperson(child,word)` with `born(child,mary,human)`
   to obtain `born(word,mary,human)`. The subject’s name changes. The
   respect stays human.
2. **title** combines that result with `god(word)` to obtain
   `theotokos(mary)`. The separate denial `!born(word,mary,divine)`
   remains in force.

In the reading of §2, [Cyril II, suffering](../../sources/04-ephesus/case.json#L16-L19),
**passion** combines that same identity premise with the direct grant
`suffered(child,human)` to yield `suffered(word,human)`. The mapping also grants
`!suffered(word,divine)`. In
[`suffered(Person,Nature)`](../../casaubon/corpus.py#L37-L43), the first
slot names the sufferer and the second gives the respect. Identity licenses
just these two transfers, **birth** and **passion**. Neither runs backwards.

## Athanasius · Why speak of the Word’s birth if the body was born?

In [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
Athanasius of Alexandria reports that theologians speak of the Word eating,
drinking and being born. Athanasius himself distinguishes the body, born
and nourished as a body, from the Word who orders all things. Why does
he then defend speaking this way about the Word?

> λέγεται δὲ περὶ αὐτοῦ ταῦτα, ἐπειδὴ καὶ τὸ σῶμα ἐσθίον καὶ τικτόμενον καὶ πάσχον, οὐχ ἑτέρου τινός, ἀλλὰ τοῦ Κυρίου ἦν·

**Tentative local gloss** · These things are said of him because the body
that ate, was born and suffered belonged to no one else but the Lord.

The explanation is Athanasius’s own. Suffering joins the list precisely
where he gives the reason. A reader might take the personal language as
shorthand for what happened to the body alone. Yet the close of §18.1
calls such speech fitting once he became human. It shows that he truly
had a body. On this reading the Word can be named as sufferer while the
body accounts for the respect in which he suffered.

How far does that take us toward Cyril’s title? The body belongs to
the Lord. Cyril’s mapped `sameperson(child,word)` identifies two personal
names. The body is no second name for Mary’s child in the calculus, and
§18.1 names no mother. Even granting `suffered(word,human)` directly
alongside `god(word)` leaves the mother’s place in `born` unfilled.

This hypothetical trial starts in a fresh `python3.12 -B dialogue.py`
session with no documents, commitments or readings. The [reader guide](../../sources/_texts/first1k/README.md)
gives `incarnation` as a reader key only. The passage adds no case grant.

```
T + god(word)
T + suffered(word,human)
T ? sameperson(child,word)
T ? born(word,mary,human)
T ? theotokos(mary)
T + born(word,mary,human)
T ? theotokos(mary)
```

The first three questions return `OPEN` in this fragment. Only the last
returns `SUPPORTED`. T supplies the human birth from Mary directly where
Cyril’s reconstruction derives it by **birth**. The **title** proof uses
that birth and divinity alone. The comparison establishes no dependence
between the authors.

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

The gloss speaks of susceptibility. The mapping represents this as a
denial of suffering in the divine respect, `!suffered(word,divine)`.
Extending that denial to the human respect would make the human question
`OPPOSED`. Here it stays `OPEN`. Neither the child’s suffering and identity
needed by `passion` nor the crucifixion needed by `cross` is available.

The wider [Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L36)
also grants `god(word)`, `!born(word,mary,divine)` and `christotokos(mary)`.
Thus **title** lacks just `born(word,mary,human)`. One step earlier,
**birth** lacks both the child’s human birth and the identification with
the Word. The preference for *Christotokos* supplies neither a count of
two subjects nor a denial of *Theotokos*. The title remains `OPEN` in
this fragment. The gap cannot establish that Nestorius rejected it.

The [reduced dialogue in case 10](10-premises.md#reduce-the-proof-by-deletion)
tests whether Cyril’s denial about origins does any work in the proof.
In this constructed example A grants the child’s human birth, B the
identity and the Word’s divinity. Neither can prove the title alone.
Pooling their premises for one question recovers both steps of Cyril’s
argument while the origin question stays `OPEN`. Comparing what each
can prove independently would miss that proof.

## Does the same subject carry over to the passion?

**The title survives a change in how the subject is named. The transfer
of suffering can fail.** The [earlier deletion test](../research/hidden-bridges.md#three-premises-in-one-fragment)
withheld the identity premise but kept the name `child` at the birth.
An editor who takes Cyril to be speaking of the Word throughout the
birth passage has another option. The editor can write `word` in the
first slot of `born` from the start. This resolves the reference there.
It supplies no premise for changing a name elsewhere.

What warrants that choice? In `cyril-birth`, τὴν ἀρχὴν τοῦ εἶναι falls
under the denial about divinity. The indexed clause gives no positive
description of whom Mary bore. The [case notes](../../sources/04-ephesus/README.md#L3-L10)
attribute the human birth to the Word and so motivate either encoding.
An editor might also apply that reading to §2, or keep the name
`child` there until the passage itself warrants a transfer. The indexed
words cannot adjudicate between those policies.
In `nestorius-passion`, πάθους σωματικοῦ δεκτικήν concerns susceptibility
to bodily suffering. It gives no competing identification of the child.

The first four rows keep six editorial grants from `431`. These are
**D** (`god(word)`), `union`, `count(subjects,one)`, `!born(word,mary,divine)`,
`!suffered(word,divine)` and the one catalog grant `!originates(mary,divine)`.
**C** and **W** mean `born(child,mary,human)` and `born(word,mary,human)`.
**H** and **P** mean `suffered(child,human)` and `suffered(word,human)`.
**I** is `sameperson(child,word)` and **T** is `theotokos(mary)`.
The last row uses the four reply grants alone. Each row is a complete
assignment closed separately by [`assess`](../research/observations.md#a-family-of-mappings-for-augustine).

| Reading | Variable grants | I | W | T | P |
| --- | --- | --- | --- | --- | --- |
| Explicit identity | C I H | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| Birth alone | W H | OPEN | SUPPORTED | SUPPORTED | OPEN |
| Both events | W P | OPEN | SUPPORTED | SUPPORTED | SUPPORTED |
| Unresolved | C H | OPEN | OPEN | OPEN | OPEN |
| Reply | Nestorius | OPEN | OPEN | OPEN | OPEN |

The first row reproduces `431`. The next two are hypothetical readings
with editorial co-reference. Both replace C and I by W. The third also
replaces H by P, a second decision about §2. Its agreement with the
first row on suffering owes everything to that extra grant. The fourth
is a stress test of the wider mapping. Even union and a count of one
subject together cannot identify these names. Withholding I asserts
neither distinct persons nor a denial of the title.

### Which differences can another question reveal?

[WordBirthObservations.reconstruct](../../agda/Pooling.agda#L215-L275)
characterizes the pooled title for speakers restricted to local grants
C, I, D and W. The positive argument here reduces to that result once
irrelevant grants are removed. With no direct title, the only last step
is **title**, requiring W and D. Only **birth** can derive W, from I
and C. Thus the indispensable leaves are C, I and D in the first row,
W and D in the next two. Dropping D defeats either route. The direct
title in `1994` shows why the restriction matters.

The [equivalence for the title](../research/minimal-pool.md#which-private-states-can-share-a-message)
extends to a sharper claim about the [whole closure](../research/theory.md#the-smallest-report-for-arbitrary-pooling).
For any common background of signed grants, one editor adds C and I,
the other W. Apart from the positive signs C and I themselves,
**only P can differ.** It differs exactly when the
background contains H and contains none of I, P or
`crucified(word,human)`.

Indeed, both sides have W. The [rules](../../casaubon/corpus.py#L68-L77)
use C only for **birth** and I only for **birth** and **passion**.
On the first side H suffices for **passion**. On the second it also
needs I. A direct P or **cross** supplies P on either side. No rule
produces H, I or crucifixion, and none consumes P. This exhausts the
possible differences, even if a shared denial changes a verdict to
`BOTH`. In particular the two sides agree on both signs of the title
under every common addition.

When will **all** the remaining signs agree under every future addition?
Exactly when the background already supplies I, P or the crucifixion.
Any one of these keeps the two routes in agreement as grants accumulate.
If none is present, adding H alone exposes the difference. In the reading
of §2 we already have that very test. A matching title verdict therefore
cannot tell us how far the editor’s identification travels.

The [offline test](../../tests/test_foundations_birth.py) checks the table,
deletes each grant in the successful rows and tests all 16 subsets of
the four background signs in the condition above. The broader claim
rests on the rule argument. These alternative assignments are outside
the checked-in transcript certificates.

```sh
python3.12 -B -m unittest tests.test_foundations_birth
```

## Cyril12 and Leo28 · Two routes from crucifixion

### Cyril12 · Cyril of Alexandria, Twelve Anathemas

[cyril-cross](../../sources/catalog.json#L125-L140) · [Early Church Texts · Greek text](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)  
**Anathema 12, object of the required confession**

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

**Local gloss** · The Word of God having suffered in flesh and been crucified in flesh.

Under [Twelve Anathemas, 12](../../sources/04-ephesus/case.json#L51-L60)
the content of the required confession supplies **both** direct grants,
`suffered(word,human)` and `crucified(word,human)`. Each occurrence of
σαρκὶ is read as the human respect. A narrower sense of bodily tissue
would require a distinction the vocabulary lacks. Withholding both grants
would leave suffering open. Here `cross` could also prove suffering, but
[closure keeps the direct proof](../../casaubon/dialogue.py#L110-L132).

### Leo28 · Leo I, Letter 28 to Flavian

[leo-cross](../../sources/catalog.json#L141-L155) · [Latin Wikisource · Letter 28](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)  
**V, opening paragraph**

> Et rursum Filius Dei crucifixus dicitur ac sepultus

**Local gloss** · And again the Son of God is said to have been crucified and buried.

This later comparison uses [Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L69).
The [case notes on the English excerpts](../../sources/04-ephesus/README.md#L16-L21)
describe the following contrast in [Leo’s letter](https://www.newadvent.org/fathers/3604028.htm).
That description supplies the human respect missing from the quoted Latin.
The mapping identifies the Son with `word` and takes *dicitur* as licensing
attribution. Burial has no predicate. The sole grant is
`crucified(word,human)`, so **cross** supplies `suffered(word,human)`.

If *dicitur* merely reports what others say, the grant falls away and
suffering remains `OPEN`. If the following language of suffering counts
as a direct assertion, the answer stays `SUPPORTED` but the trace changes.
Neither excerpt key grants a denial of divine suffering. Both are
separate from `431`.

## Try the readings side by side

### Reproduction from the repository root

These commands display the four catalog records and compare the title
in the two letters.

```sh
python3.12 -B -m casaubon catalog --case 04
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
```

The command `python3.12 -B dialogue.py` opens a [fresh session](../dialogues/README.md)
with no shared grants, commitments or readings. Each hypothetical reader
selects one document independently. Comments give expected answers.
A successful `by` prints `APPLIES` and then the judgment.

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

“God suffered” looks like a disagreement until the questions are set
side by side. C’s `flesh` selects `suffered(word,human)`. N’s `divinity`
selects `suffered(word,divine)`. On the explicit questions both letters
oppose divine suffering. Only C supports human suffering. No speaker
borrows another’s premises.

`BLOCKED` describes one rule. The separate title question tests both
signs. The `+` line reports the birth’s status **before** adding it.
With that hypothetical birth, N can prove the title until `pop` restores
the earlier grants. Each `OPEN` means neither sign follows from the
selected fragment, local commitments and rules.

The [1994 Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
paragraphs on Christ’s birth and Marian titles, is a later comparison.
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
grants both titles directly. The catalog gives no transcription for this
key. Nothing here adds either title to the earlier letters.

## Check the original exchange

From the repository root, `python3.12 -B -m casaubon run 04` replays the
[original 12 judgments](../../sources/04-ephesus/dialogue.txt).
Keeping only lines 2, 3, 8 and 10 in a fresh session with no readings,
documents or commitments preserves the contrast.

```dialogue
C uses 431
N uses Nestorius
N by title
C by title
```

N gets `BLOCKED  title needs born(word,mary,human)`. Without the selection,
`god(word)` would also be missing. C gets `APPLIES` and `SUPPORTED` even
after deletion of `C by birth`. Asking about the intermediate step adds
no premise.

[Answers 28–32](../../agda/Sessions.agda#L377-L438) include Cyril’s birth,
title and passion. [Answer 33](../../agda/Sessions.agda#L440-L490) pairs a
derivation of the signed denial with a separate constructive proof that
any derivation of the affirmation leads to the empty type. Python forward
closure and backward certificate search share grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The blocked move has no judgment certificate. T’s hypothetical trial,
the extended Python dialogue with the two excerpt keys and the historical
readings lie outside those original answers.
