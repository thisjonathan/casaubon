# Counterpositions · Who grants the disputed claim?

Search for **οὐκ ἦν** from the repository root.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 11
```

The search finds the words in two passages. One writer affirms a claim
that the other text quotes to condemn. The [case 11 exercise](../../sources/11-counterpositions/README.md)
lets you test the clash even without loading that writer’s letter.
Its [mapping](../../sources/11-counterpositions/case.json) defines no new
documents. Look up the borrowed fragments by key in their home cases.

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

Read in isolation, the words could be mistaken for the speaker’s own
assertion. The [case notes](../../sources/01-nicaea/README.md#L5-L17)
supply the omitted frame of condemnation. That is why `325` grants
`!priorabsence(word)` directly. The negative wording **inside** the
quotation already belongs to the meaning of `priorabsence(word)`.

## Index by signed objection

Each row identifies a hypothetical commitment in the
[original dialogue](../../sources/11-counterpositions/dialogue.txt).
Only Prior draws on a mapped rival letter. Even Prior supplies just two
local claims, omitting `begotten(word,father)` from `Arius`. The other
names label tests. They give no warrant for attributing the thesis to a
person or community. Each linked key supplies the indicated direct grant.
The last column gives the actual pooled question that returns **BOTH**,
once per listed document.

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

**Read across the counts.** For Split, `subjectsOneExcludesTwo` derives
`!count(subjects,two)` from the document’s one subject. For the last two
counts the direction reverses. The objector’s one yields the denial of
two by `naturalwillsOneExcludesTwo` or `operationsOneExcludesTwo`.
Each rule stays on one axis. In [lines 38–43](../../sources/11-counterpositions/dialogue.txt#L38-L43)
the other count of two stays `SUPPORTED` in each pool. For a reduced legal
replay keep only lines 9, 38, 40 and 41 in order in a fresh session.
Expect `OPEN` before commitment, then `BOTH` and `SUPPORTED`.

**Read across the exclusions.** [chalcedon-natures](../../sources/catalog.json#L156-L174)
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

## Can a reader supply the missing objection?

Run `python3.12 -B dialogue.py` at the root. Paste the block into a fresh
[session](../dialogues/README.md) with no documents, commitments or
readings. Each `uses` selects a fragment for that reader alone. Comments
give expected replies. The answer on `+` precedes the commitment.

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
`&` pools premises for one question. Intersecting separate closures with
`python3.12 -B dialogue.py --common 325 Arius` retains only
`begotten(word,father)`. The pooled support for priority therefore does
not establish agreement.

**What did the title commit the reader to?** Under `Nestorius`,
[Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L35)
grants `christotokos(mary)`. The [local reading](../../sources/04-ephesus/README.md#L3-L10)
leaves the number of subjects undecided. Reporting two with `~`
adds nothing. A rival reading that takes the title to imply two subjects
needs an extra step. Inside `push` we grant that hypothetical conclusion
directly to Reader. Only then does the pool contain both signs.
`pop` removes the trial commitment and retains the reply. Reader returns
to `OPEN` and the pool to `OPPOSED`. Every `OPEN` here means neither
sign follows from the selected grants and rules in this fragment.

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
