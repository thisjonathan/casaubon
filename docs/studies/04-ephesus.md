# Ephesus · Whom did Mary bear, and who suffered?

Cyril denies that Mary gave divinity its beginning. How can his argument
still yield *Theotokos*? Follow the name of the person through two events,
birth and suffering. In each case keep track of the respect in which the
event is predicated.

From the repository root, find the four transcriptions and compare the title
in the two letters.

```sh
python3.12 -B -m casaubon catalog --case 04
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
```

The transcriptions and English glosses below come from the local catalog.
The [case notes](../../sources/04-ephesus/README.md#L3-L10) and
[case mapping](../../sources/04-ephesus/case.json) supply the wider readings.
The notes distinguish Cyril’s received second letter from the condemned
reply in the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm).
External links identify sources. No external edition was consulted for this guide.

## 431 · Cyril’s second letter to Nestorius

[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)  
**Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local gloss** · Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

The catalog reports access only to the indexed passage. It links this clause
to one signed grant, `!originates(mary,divine)`. If the title meant that
Mary brought divinity into existence, this clause would oppose that reading.
The [editorial reconstruction](../../sources/README.md#where-the-interpretation-enters)
instead asks whom she bore. It deliberately leaves the title out of the
premises even though Cyril discusses it.

Start with [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
Read `born(Person,Person,Nature)` in the order child, mother, respect.
The [rules](../../casaubon/corpus.py#L68-L77) give two steps.

1. **birth** combines `sameperson(child,word)` with `born(child,mary,human)`
   to obtain `born(word,mary,human)`. The subject’s name changes. The
   respect stays human.
2. **title** combines that result with `god(word)` to obtain
   `theotokos(mary)`. The separate denial `!born(word,mary,divine)`
   remains in force.

Now read §2 through [Cyril II, suffering](../../sources/04-ephesus/case.json#L16-L19).
The same identity premise and the direct grant `suffered(child,human)`
give `suffered(word,human)` by **passion**. The mapping also grants
`!suffered(word,divine)`. These are different questions. In
[`suffered(Person,Nature)`](../../casaubon/corpus.py#L37-L43), the first
slot names the sufferer and the second gives the respect. Identity licenses
these two specific transfers. Neither rule runs backwards.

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
Preferring *Christotokos* supplies neither a denial of *Theotokos* nor a
count of two subjects. **What does title lack?** Only `born(word,mary,human)`.
Trying `birth` one step earlier exposes two gaps, the identity and the
child’s human birth. The hypothetical trial below supplies just the
intermediate result.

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

Read *dicitur* as mere report and the grant disappears, leaving suffering
`OPEN`. Count the following suffering language as a direct assertion and
the same `SUPPORTED` answer would have a different trace. Neither excerpt
key grants a denial of divine suffering. Both are separate from `431`.

## Try the readings side by side

Run `python3.12 -B dialogue.py` in the repository root. Paste this block
into a [fresh session](../dialogues/README.md) with no shared grants,
commitments or readings. These are hypothetical readers. Each selects
one document independently. Comments give expected answers. A successful
`by` prints `APPLIES` and then the judgment.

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

**Compare like with like.** C’s `flesh` selects `suffered(word,human)`.
N’s `divinity` selects `suffered(word,divine)`. Compare the explicit
questions with those readings. Both letters oppose divine suffering.
Only C supports human suffering among the two. No speaker borrows another’s
premises.

**Check the missing premise.** `BLOCKED` describes one rule. Ask the
title separately to check both signs. The `+` line reports the birth’s
status **before** adding it. The title then follows until `pop`.
Each `OPEN` means neither sign follows from the selected fragment, local
commitments and rules. It leaves the writer’s wider position undecided.

**Check a direct title.** The [1994 Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
paragraphs on Christ’s birth and Marian titles, is a later comparison.
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L50)
grants both titles directly. The catalog gives no transcription for this
key. Nothing here adds either title to the earlier letters.

## Check the original exchange

Run `python3.12 -B -m casaubon run 04` for the [original 12 judgments](../../sources/04-ephesus/dialogue.txt).
For the shortest replay of the blocked step, keep lines 3 and 8 alone in
a fresh session. Expect `BLOCKED  title needs born(word,mary,human)`.

[Answers 28–32](../../agda/Sessions.agda#L377-L438) include Cyril’s birth,
title and passion. [Answer 33](../../agda/Sessions.agda#L440-L490) pairs a
derivation of the signed denial with a separate constructive proof that
any derivation of the affirmation leads to the empty type. Python forward
closure and backward certificate search share grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The blocked move has no judgment certificate. The extended Python trial,
including the two excerpt keys, and the historical readings lie outside
those original answers.
