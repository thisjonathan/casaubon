# Counterpositions · Who grants the disputed claim?

Whose objection produces the first clash in [case 11](../../sources/11-counterpositions/README.md)?
Prior affirms what Nicaea quotes to condemn. Arius’s letter could supply
the same affirmation, but the dialogue never loads it. The distinction
matters especially for Split. This speaker commits to two subjects
where the mapped reply of Nestorius leaves the question open.

## Read the quotation in its frame

The Greek and English glosses here come from the local catalog. The
external links identify the recorded editions and source pages. They
were not consulted.

**Arius to Eusebius of Nicomedia** · [Fourth Century Christianity · Urkunde 1, Theodoret column (GCS 44, pp. 25–26)](https://www.fourthcentury.com/urkunde-1/)

* [arius-ages](../../sources/catalog.json#L2-L16) · §3, Arius states his own position  
  ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων  
  Gloss — He came to be before times and before ages.
* [arius-before](../../sources/catalog.json#L17-L31) · §4, opening clause  
  καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν  
  Gloss — And before he was begotten or created or appointed or established, he was not.

The [Arius mapping](../../sources/01-nicaea/case.json#L19-L28) groups these
under [Church History I.4, close of letter](https://www.newadvent.org/fathers/27021.htm).
It grants `beforeages(word)` for §3 and `priorabsence(word)` for the
first alternative in §4. The catalog flags variant wording in the second
Greek column. This reading leaves the kind of priority undecided.
Treating existence before the ages as excluding absence before generation
would make these two grants conflict. The [rules](../../casaubon/corpus.py#L62-L101)
make no such inference.

**Nicaea I** · [Fourth Century Christianity · Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/)

* [nicaea-before](../../sources/catalog.json#L64-L78) · Closing anathemas, second reported proposition  
  πρὶν γεννηθῆναι οὐκ ἦν  
  Gloss — Before he was begotten he was not.

In isolation the clause looks like an assertion. The [case notes](../../sources/01-nicaea/README.md#L5-L17)
supply the missing frame of condemnation. The negative οὐκ ἦν belongs
to the proposition `priorabsence(word)`. The direct grant in `325`,
`!priorabsence(word)`, records the council’s judgment on that proposition.
Reading the quotation as endorsement instead would put both witnesses
on the same side and erase the clash.

The minimal conflict pairs that denial with Prior’s affirmation of
`priorabsence(word)`. Either alone gives just one sign. Removing Prior’s
second claim, `beforeages(word)`, leaves the clash intact. Keeping only
that second claim gives a control. The pool supports priority before
the ages on Prior’s word alone and still opposes prior absence.

## Index by signed objection

The [original dialogue](../../sources/11-counterpositions/dialogue.txt)
borrows its documents from other cases. Its [mapping](../../sources/11-counterpositions/case.json)
defines none. All ten objectors are hypothetical. Only Prior draws
directly on a mapped rival letter, taking two claims and omitting
`begotten(word,father)` from `Arius`. The other names identify controversies.
They give no warrant for assigning a trial claim to a person or community.
Each document contributes the indicated grant. Pooled separately with
the objector, each yields **BOTH** on the question in the last column.

| Trial claim | Voice | Document, locator and direct grant | Pooled question |
| --- | --- | --- | --- |
| `priorabsence(word)` | Prior | [325](../../sources/01-nicaea/case.json#L14-L16) Closing anathemas §2 · `!priorabsence(word)` | `priorabsence(word)` |
| `sameperson(word,father)` | Collapse | [382](../../sources/03-constantinople/case.json#L25-L31) Letter to the western bishops, confession of the Trinity · `!sameperson(word,father)` | `sameperson(word,father)` |
| `created(spirit)` | Creature | [382](../../sources/03-constantinople/case.json#L25-L31) Letter to the western bishops, confession of the Trinity · `!created(spirit)` | `created(spirit)` |
| `!mind(word)` | NoMind | [382](../../sources/03-constantinople/case.json#L32-L34) Letter, full humanity · [451](../../sources/05-chalcedon/case.json#L11-L25) Definition, final confession · both grant `mind(word)` | `mind(word)` |
| `count(subjects,two)` | Split | [431](../../sources/04-ephesus/case.json#L20-L22) Cyril II, one Son · [553](../../sources/06-one-nature/case.json#L16-L21) Anathemas 4–5 · both grant `count(subjects,one)` | `count(subjects,two)` |
| `fusion` | Mixture | [451](../../sources/05-chalcedon/case.json#L11-L25) Definition, final confession · [553](../../sources/06-one-nature/case.json#L25-L30) Anathemas 7–8 · both grant `!fusion` | `fusion` |
| `count(naturalwills,one)` | Monothelite | [681](../../sources/07-wills/case.json#L16-L21) Exposition, natural volitions and action · `count(naturalwills,two)` | `count(naturalwills,two)` |
| `count(operations,one)` | Monoenergist | [681](../../sources/07-wills/case.json#L16-L21) Exposition, natural volitions and action · `count(operations,two)` | `count(operations,two)` |
| `!depictable(word,human)` | Iconoclast | [787](../../sources/08-images/case.json#L13-L15) Images, anathema 1 · `depictable(word,human)` | `depictable(word,human)` |
| `permitted(latria,icon)` | Adorer | [787](../../sources/08-images/case.json#L8-L12) Definition, honour of a Christ icon · `!permitted(latria,icon)` | `permitted(latria,icon)` |

**Which side supplies the denial?** For Split, `subjectsOneExcludesTwo` derives
`!count(subjects,two)` from the document’s one subject. For the last two
counts the direction reverses. The objector’s one yields the denial of
two by `naturalwillsOneExcludesTwo` or `operationsOneExcludesTwo`.
Each rule stays on one axis. In [lines 38–43](../../sources/11-counterpositions/dialogue.txt#L38-L43)
the other count of two stays `SUPPORTED` in each pool.

**How far does a phrase reach?** [chalcedon-natures](../../sources/catalog.json#L156-L174)
· [Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
· Final confession, four adverbs

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Gloss — Recognized in two natures without confusion, change, division or separation.

The mapping takes “without confusion” as `!fusion` independently of
`count(natures,two)`. The same excerpt supplies no human mind phrase.
That grant comes from the [rational soul reading](../../sources/05-chalcedon/README.md)
of the wider confession. Under [553](../../sources/06-one-nature/README.md#L3-L11),
reading “one nature” as `fusion` is opposed. Reading it as `united` is
supported through `union`, `!fusion` and `!divided`.

Two more distinctions guard against overreading the labels.
The [382 letter](../../sources/03-constantinople/README.md#L3-L13)
allows sameness of essence while denying personal identity. The
[787 Definition](../../sources/08-images/README.md) grants
`permitted(veneration,icon)` while denying permission for *latria*.
Depictability concerns the Word in his humanity and has its own grant.

Recorded source pages for the index · [325](https://www.papalencyclicals.net/councils/ecum01.htm)
· [382](https://www.papalencyclicals.net/councils/ecum02.htm)
· [431 and Nestorius](https://www.papalencyclicals.net/councils/ecum03.htm)
· [451](https://www.papalencyclicals.net/councils/ecum04.htm)
· [553](https://www.papalencyclicals.net/councils/ecum05.htm)
· [681](https://www.papalencyclicals.net/councils/ecum06.htm)
· [787](https://www.papalencyclicals.net/councils/ecum07.htm)

## Does Marcellus supply Collapse’s premise?

In the [Letter to Flacillus, 1](../../sources/_texts/first1k/tlg2018.tlg008.1st1K-grc1.xml#L129-L134)
(`flacillus`), the salutation names Eusebius as writer and Flacillus
as recipient. Eusebius says that in the first two books he let his
opponent’s words refute themselves. He quotes Marcellus’s reason for
writing (Nr. 115), **διὰ τὸ ἕνα γνωρίζειν θεόν,** “because he acknowledges
one God.” The suggestion that even dividing the work might leave room
for the Son’s subsistence comes from Eusebius **after** the quotation.

In [Against Marcellus, 2.2.39–43](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L790-L803)
(`marcellus`), what changes when the Word goes forth? At 2.2.39
Eusebius quotes Marcellus (Nr. 108), **προῆλθεν ὁ λόγος δραστικῇ ἐνεργείᾳ**,
“the Word went forth in effective action.” The Word goes forth so
that all things may come to be through him. The quotation also looks
ahead to a return after judgment, the restoration of all things and
the end of all opposing activity. The Word is then to be in God as
he was before the world existed.

At 2.2.40 the next quotation (Nr. 54) begins **πρὸ γὰρ τοῦ τὸν κόσμον εἶναι ἦν ὁ λόγος ἐν τῷ πατρί.**
“For before the world existed the Word was **in** the Father.”
The Word who goes forth to make the world had already prepared it
inwardly in thought. On this reading, the Word already exists when
his outward creative activity begins.

At 2.2.41 the quotation (Nr. 34) turns to human sonship. How can the
human being become Son of God? The passage speaks of communion and
of sonship by adoption (a tentative reading of **θέσει**). It looks
ahead to renewed union with God “as Word” at the end of the work.
**After** the quotation closes, Eusebius
accuses Marcellus of denying the Son of God.

The last two sections contain no marked quotation. Eusebius’s argument
at 2.2.42 begins **εἰ γὰρ ἓν καὶ ταὐτὸν ἦν ὁ θεὸς καὶ ὁ ἐν αὐτῷ λόγος,**
“For **if** God and the Word in him were one and the same,” and turns
on the impossibility of being one’s own father. The conditional gives
us Eusebius’s objection. It cannot establish that Marcellus granted its
antecedent.

At 2.2.43 Eusebius sums up what he takes his opponent to have said.
Whose prior subsistence is at issue? **μήτε εἶναι μήτε προϋφεστάναι τὸν τοῦ θεοῦ υἱόν**,
“that the Son of God neither exists nor subsisted beforehand.”
In the Son’s place Eusebius finds
**ψιλὸν δὲ λόγον ἔνδον**, “but a mere Word within,” now at rest,
now active in God. A rival reading of the quotations asks when
sonship belongs to the human being. That question leaves undecided
whether the Word already subsisted as Son in some other sense.

Taking God here as the Father and sameness as personal identity gives
Collapse’s hypothetical `sameperson(word,father)`. A reader could instead
take the language of unity to concern shared essence while leaving the
personal relation undecided. Neither reading follows from “in” alone.
The predicate also loses the qualification “before the world existed.”
Neither reader key supplies a document or a grant.

The [reader guide](../../sources/_texts/first1k/README.md) describes the
reading view. Both XML headers credit Eusebius of Caesarea. **1906**
dates Erich Klostermann’s *Eusebius Werke* 4 and **2021** the digital
publication. Neither dates the ancient works. Greek excerpts retain
the XML wording and punctuation with markup and labels removed. English
renderings here are tentative local glosses. Open Greek and Latin,
First1KGreek, [letter](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg008/tlg2018.tlg008.1st1K-grc1.xml)
and [polemic](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Only the local XML was consulted for these passages.

```sh
python3.12 -B -m casaubon.patristics flacillus 1
python3.12 -B -m casaubon.patristics marcellus 2.2.39
python3.12 -B -m casaubon.patristics marcellus 2.2.40
python3.12 -B -m casaubon.patristics marcellus 2.2.41
python3.12 -B -m casaubon.patristics marcellus 2.2.42
python3.12 -B -m casaubon.patristics marcellus 2.2.43
```

### Which move makes the clash?

[Lines 5, 19 and 20](../../sources/11-counterpositions/dialogue.txt#L5-L20)
alone reproduce the original clash. The first and last two moves below
are those three lines. The intervening moves test a report in the same
fresh session, with no prior grants or readings.

```sh
python3.12 -B dialogue.py <<'END'
Synod uses 382
Collapse ~ sameperson(word,father)
Collapse ? sameperson(word,father)
Synod&Collapse ? sameperson(word,father)
Collapse + sameperson(word,father)
Synod&Collapse ? sameperson(word,father)
END
```

The report leaves identity `OPEN` for Collapse and `OPPOSED` in the
pool. The `+` move first prints `OPEN`, then supplies the affirmation.
The pool now gives `BOTH`. The [382 confession](../../sources/03-constantinople/case.json#L25-L31)
directly grants both `!sameperson(word,father)` and `sameessence(word,father)`.
Replacing only the commitment with `Collapse + sameessence(word,father)`
therefore leaves identity `OPPOSED` in the pool. The [Python test](../../tests/test_context_11.py)
checks both readings. [Agda answer 103](../../agda/Sessions.agda#L1525-L1536)
pairs the original local affirmation with the denial from `382`. It
covers the original clash alone.

### Does the Word’s existence before the world produce either clash?

In the [dialogue language](../dialogues/README.md#what-the-results-mean)
`word` already names the Son. The [vocabulary](../../casaubon/corpus.py#L12-L30)
has no separate term `son`. Asking `Trial ? priorabsence(son)` gives
`ILL-TYPED`. Substituting `word` would ask whether the Word was absent
before generation. That substitution would assume the identification
at issue in 2.2.43 and supply a reference point for “beforehand.”

This hypothetical trial takes only the Word’s pre-world existence in
Nr. 54 and approximates it by `beforeages(word)`. “Before the world”
and “before the ages” have different reference points. The predicate
also leaves out the move from inward preparation to outward action.
It cannot say when the Word subsists as Son. Each run starts in a
fresh session with no documents, grants or readings.

```sh
python3.12 -B dialogue.py <<'END'
Nicaea uses 325
Synod uses 382
Trial + beforeages(word)
Trial ? beforeages(word)
Trial ? priorabsence(word)
Trial ? sameperson(word,father)
Nicaea&Trial ? priorabsence(word)
Synod&Trial ? sameperson(word,father)
END
```

What changes if Trial merely reports the proposed reading? Only the
third move varies between runs. A commitment prints `OPEN` before
adding the premise. A report prints `REPORTED` and adds no premise.
The five columns of answers follow the five questions in order.

| Third move | Trial · priority | Trial · absence | Trial · identity | With 325 · absence | With 382 · identity |
| --- | --- | --- | --- | --- | --- |
| Affirm `Trial + beforeages(word)` | SUPPORTED | OPEN | OPEN | OPPOSED | OPPOSED |
| Report `Trial ~ beforeages(word)` | OPEN | OPEN | OPEN | OPPOSED | OPPOSED |
| Affirm `Trial + priorabsence(word)` | OPEN | SUPPORTED | OPEN | BOTH | OPPOSED |
| Affirm `Trial + sameperson(word,father)` | OPEN | OPEN | SUPPORTED | OPPOSED | BOTH |

Endorsing priority changes only Trial’s first answer. Neither sign of
absence or identity follows from priority in this fragment. Each pool
brings in a direct denial, from the anathemas of `325` for absence and
the letter of `382` for identity. Each clash therefore requires its own
affirmation. These four [Python controls](../../tests/test_context_11.py)
fall outside the original Agda transcript.

## Can a reader supply the missing objection?

The [Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L35)
under `Nestorius` grants `christotokos(mary)`. On the [local reading](../../sources/04-ephesus/README.md#L3-L10),
a preference for *Christotokos* supplies no count of subjects. A reader
might take the choice of title to distinguish two subjects, one born
of Mary and another divine. On that reading the reply itself would
clash with Cyril’s one Son. The hypothetical trial below assigns the
conclusion directly to Reader. Reporting two subjects with `~` adds
no premise. Only endorsement with `+` changes the pool from `OPPOSED`
to `BOTH`. After `pop` the reply remains and the clash disappears.

The [Ephesus dialogue](04-ephesus.md#try-the-readings-side-by-side)
tests a different addition to the same reply. In that hypothetical
trial the Word’s human birth combines with `god(word)` to yield
*Theotokos* by the rule `title`. Substituting `Reader + born(word,mary,human)`
for the commitment below leaves two subjects `OPEN` for Reader and
`OPPOSED` in the pool with Cyril. Even with both titles available,
Reader has no count. Here and throughout, `OPEN` means neither sign
follows from the selected grants and rules in this fragment.

### Reproduction

From the repository root the search for **οὐκ ἦν** finds the two
passages above. The next commands replay the original dialogue and
compare the two documents’ independent closures.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 11
python3.12 -B dialogue.py --common 325 Arius
```

Each replay starts in a fresh [session](../dialogues/README.md) with
no documents, commitments or readings. Each `uses` selects a fragment
for that speaker alone. The answer on `+` precedes the commitment.

* Lines 4, 13 and 15 of the original give `Nicaea uses 325`,
  `Prior + priorabsence(word)` and `Nicaea&Prior ? priorabsence(word)`.
  The replies are `OPEN` before commitment and `BOTH` on pooling.
* Lines 4, 14, 15 and 16 retain only Prior’s `beforeages(word)`.
  After `OPEN`, the pool gives `OPPOSED` for prior absence and
  `SUPPORTED` for priority before the ages.
* Lines 9, 38, 40 and 41 give `OPEN`, then `BOTH` for two natural
  wills and `SUPPORTED` for two operations.

For the comparison below, run `python3.12 -B dialogue.py` and paste
the block. Comments give expected replies for the printed moves.

```text
Council uses 325
Letter uses Arius
Council ? priorabsence(word)              # OPPOSED
Council ? beforeages(word)                # OPEN
Letter ? priorabsence(word)               # SUPPORTED
Letter ? beforeages(word)                 # SUPPORTED
Council&Letter ? priorabsence(word)       # BOTH
Council&Letter ? beforeages(word)         # SUPPORTED

Cyril uses 431
Reader uses Nestorius
Reader ? christotokos(mary)               # SUPPORTED
Reader ~ count(subjects,two)              # REPORTED
Reader ? count(subjects,two)              # OPEN
Cyril ? count(subjects,two)               # OPPOSED
Cyril&Reader ? count(subjects,two)        # OPPOSED
push
Reader + count(subjects,two)              # OPEN
Reader ? count(subjects,two)              # SUPPORTED
Cyril&Reader ? count(subjects,two)        # BOTH
pop
Reader ? count(subjects,two)              # OPEN
Cyril&Reader ? count(subjects,two)        # OPPOSED
```

**Who supplied the sign?** The first pool reproduces the two verdicts
of [lines 15–16](../../sources/11-counterpositions/dialogue.txt#L12-L16).
Here the positive proofs come from `Arius`. There they come from Prior.
`&` pools premises for one question. The independent comparison
above retains only `begotten(word,father)`. Pooled support for priority
therefore gives no evidence of agreement on that point.

## What is checked?

The original has 27 judgments, including eleven pre-commitment checks,
thirteen pooled clashes and three supported controls. In
[answers 100–101](../../agda/Sessions.agda#L1498-L1521) the two questions
share a context because the pool keeps the same grants. The signed denial
of prior absence is a derivation. The function taking any derivation of
`!beforeages(word)` to the empty type is constructive negation of
derivability. [Answer 110](../../agda/Sessions.agda#L1584-L1599) shows
the exclusion rule for Split.

[Forward closure and backward certificates](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts. The [Python test](../../tests/test_study_11.py)
checks the extra dialogue above. Historical attribution and the choices
of translation into typed grants remain open to review.
