# Counterpositions · Who grants the disputed claim?

The words οὐκ ἦν occur both in Arius’s account of the Son’s origin
and in the closing anathemas of Nicaea. The anathemas tell us which
proposition the council condemned. What would entitle us to put that
proposition in the mouth of an opponent?

In [case 11](../../sources/11-counterpositions/README.md) a hypothetical
speaker called Prior affirms that the Son did not exist before his
generation. We can dispense with Prior and still recover the clash.
The selected passages of Arius’s letter to Eusebius of Nicomedia
supply that affirmation. They also sustain a second claim, that the
Son existed before the ages. On this point the selected clauses of
Nicaea leave the question open.

The same test gives a different answer for Split, who counts two
subjects in Christ against Cyril’s one Son. The selected reply of
Nestorius leaves the count open. In each dispute we can say exactly
what an objector would have to grant to produce the clash. Only in
the first can we trace that grant to the rival letter.

## Read the quotation in its frame

Earlier in his letter Arius reports his opponent’s teaching. Near
the close he gives his own account. Even here, where the speaker is
clear, the force of each claim depends on what we take the Son’s
existence to precede. The Greek excerpts and English glosses in this
section and the index come from the local catalog. The external links
identify recorded editions and source pages that were not consulted.

**Arius to Eusebius of Nicomedia** · [Fourth Century Christianity · Urkunde 1, Theodoret column (GCS 44, pp. 25–26)](https://www.fourthcentury.com/urkunde-1/)

* [arius-ages](../../sources/catalog.json#L2-L16) · §3, Arius states his own position  
  ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων  
  Gloss — He came to be before times and before ages.
* [arius-before](../../sources/catalog.json#L17-L31) · §4, opening clause  
  καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν  
  Gloss — And before he was begotten or created or appointed or established, he was not.

The [Arius mapping](../../sources/01-nicaea/case.json#L19-L28) groups these
under [Church History I.4, close of letter](https://www.newadvent.org/fathers/27021.htm).
For §3 it grants `beforeages(word)`. In §4 it singles out the first
alternative, absence before generation, as `priorabsence(word)`. The
catalog flags variant wording in the second Greek column.

If existence before the ages excluded absence before generation, these
two grants would put Arius in conflict with himself. The reading leaves
the kind of priority undecided, and the [rules](../../casaubon/corpus.py#L62-L101)
make no such inference. The denial of the second claim comes from a
passage in which the council sounds remarkably like Arius.

**Nicaea I** · [Fourth Century Christianity · Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/)

* [nicaea-before](../../sources/catalog.json#L64-L78) · Closing anathemas, second reported proposition  
  πρὶν γεννηθῆναι οὐκ ἦν  
  Gloss — Before he was begotten he was not.

In isolation the clause looks like an assertion. The [case notes](../../sources/01-nicaea/README.md#L5-L17)
restore the frame of condemnation. The negative οὐκ ἦν belongs inside
the proposition `priorabsence(word)`. The further sign in
`!priorabsence(word)`, the direct grant under the document key `325`,
records the council’s judgment on that whole proposition. Reading the
quotation as endorsement would put both witnesses on the same side
and erase the clash.

The dialogue lets us separate the contributions of the two clauses
in Arius’s letter. When we pool the speakers’ premises for a single
question, the council’s denial and Prior’s affirmation of
`priorabsence(word)` suffice for the clash. Either alone gives just
one sign. If Prior keeps only `beforeages(word)`, the pool supports
existence before the ages on Prior’s word alone and still opposes
prior absence. Of the two claims we can trace to Arius, only one
explains the disagreement.

## Index by signed objection

The [original dialogue](../../sources/11-counterpositions/dialogue.txt)
never loads Arius’s letter. It borrows its documents from other cases,
since its [mapping](../../sources/11-counterpositions/case.json) defines
none. All ten objectors are hypothetical. Prior alone draws directly
on a mapped rival letter, taking two claims from `Arius` and leaving
out `begotten(word,father)`. The other names identify controversies.
They give us no warrant for assigning a trial claim to a person or
community.

Each row sets a trial claim beside the direct grant that puts it in
dispute. Where two documents appear, each meets the objector separately.
Every such pool yields **BOTH** on the question at the right, meaning
that we can derive both an affirmation and a denial. To see who
supplies each sign we have to work back from that question.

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

**Which side supplies the denial?** Split and Monothelite both face
a question about two, yet the denial changes hands. Split affirms
two subjects. From Cyril’s one Son or from the one subject of the
anathemas of 553, `subjectsOneExcludesTwo` derives
`!count(subjects,two)`. In the last two disputes about counts it is
the council of 681 that supplies two. The objector’s one excludes
two by `naturalwillsOneExcludesTwo` or `operationsOneExcludesTwo`.

Each rule stays on one axis. That is why in
[lines 38–43](../../sources/11-counterpositions/dialogue.txt#L38-L43)
the other count of two stays `SUPPORTED` in each pool. Evidence that
someone affirmed one natural will would still leave us looking for
evidence that the same speaker affirmed one operation.

**How far does a phrase reach?** [chalcedon-natures](../../sources/catalog.json#L156-L174)
· [Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
· Final confession, four adverbs

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Gloss — Recognized in two natures without confusion, change, division or separation.

NoMind and Mixture both come into conflict with the final confession
of Chalcedon. Only Mixture’s clash can be traced to the four adverbs.
The mapping takes “without confusion” as `!fusion` independently of
`count(natures,two)`. The excerpt says nothing about a human mind.
For `mind(word)` we have to go beyond it to the [rational soul reading](../../sources/05-chalcedon/README.md)
of the wider confession.

The objector’s words call for the same care. Under [553](../../sources/06-one-nature/README.md#L3-L11),
a speaker who says “one nature” meets opposition on the reading `fusion`.
On the reading `united`, the very denial of fusion that produced the
clash helps to support the claim, since `united` follows from `union`,
`!fusion` and `!divided`.

Two further distinctions matter when we try to put a name to an
objection. The [382 letter](../../sources/03-constantinople/README.md#L3-L13)
allows sameness of essence while denying personal identity, just as the
[787 Definition](../../sources/08-images/README.md) grants
`permitted(veneration,icon)` while denying permission for *latria*.
Whether the Word can be depicted in his humanity has its own grant.
An appeal to veneration would give us too little to go on in assigning
Adorer’s premise to a speaker. The difficulty of getting from a
profession of divine unity to Collapse’s claim of personal identity
is particularly clear where a polemicist quotes his opponent.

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
opponent’s words refute themselves. In the letter itself we can hear
the two voices within a single sentence.

Eusebius quotes Marcellus’s reason for writing (Nr. 115),
**διὰ τὸ ἕνα γνωρίζειν θεόν,** “because he acknowledges
one God.” The suggestion that even dividing the work might leave room
for the Son’s subsistence comes from Eusebius **after** the quotation.
What connects the profession of one God with this doubt about the
place Marcellus allows the Son?

In [Against Marcellus, 2.2.39–43](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L790-L803)
(`marcellus`) the question turns on what changes when the Word goes
forth. At 2.2.39 Eusebius quotes Marcellus (Nr. 108),
**προῆλθεν ὁ λόγος δραστικῇ ἐνεργείᾳ**, “the Word went forth in effective action.”
The Word goes forth so that all things may come to be through him.
What preceded this action matters because the quotation looks ahead
to a return after judgment, the restoration of all things and the end
of all opposing activity. The Word is then to be in God as he was
before the world existed.

The next quotation (Nr. 54) at 2.2.40 takes us back to that beginning.
**πρὸ γὰρ τοῦ τὸν κόσμον εἶναι ἦν ὁ λόγος ἐν τῷ πατρί.**
“For before the world existed the Word was **in** the Father.”
The Word who goes forth to make the world had already prepared it
inwardly in thought. On this reading, what begins with the going
forth is the outward work of creation. The Word already exists.

At 2.2.41 the quotation (Nr. 34) turns to human sonship. In explaining
how the human being can become Son of God, the passage speaks of
communion and of sonship by adoption (a tentative reading of **θέσει**).
It looks ahead to renewed union with God “as Word” at the end of the
work. **After** the quotation closes, Eusebius accuses Marcellus of
denying the Son of God.

Why should an account of how the human being becomes Son amount to
a denial of the Son? The last two sections contain no marked quotation.
Eusebius’s argument at 2.2.42 begins **εἰ γὰρ ἓν καὶ ταὐτὸν ἦν ὁ θεὸς καὶ ὁ ἐν αὐτῷ λόγος,**
“For **if** God and the Word in him were one and the same,” and turns
on the impossibility of being one’s own father. The identity assumed
in the conditional explains the force of Eusebius’s objection. The
conditional itself cannot establish that Marcellus granted its antecedent.

At 2.2.43 Eusebius sums up what he takes his opponent to have said.
Whose prior subsistence is at issue? **μήτε εἶναι μήτε προϋφεστάναι τὸν τοῦ θεοῦ υἱόν**,
“that the Son of God neither exists nor subsisted beforehand.”
In the Son’s place Eusebius finds **ψιλὸν δὲ λόγον ἔνδον**, “but a mere Word within,”
now at rest, now active in God. A reader who takes Nr. 34 to be asking
when sonship belongs to the human being can still leave undecided
whether the Word already subsisted as Son in some other sense.

To arrive at Collapse’s hypothetical `sameperson(word,father)` we have
to take God in the conditional as the Father and sameness as personal
identity. A reader could instead understand the language of unity to
concern shared essence and leave the personal relation undecided.
Neither reading follows from “in” alone. Even if we accept the first,
the predicate loses the qualification “before the world existed.”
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
alone reproduce the original clash. Synod adopts the letter of 382,
Collapse affirms personal identity and the two pool their premises.
What if Collapse, like a reader citing Eusebius’s conditional, merely
reports the claim? In the exchange below we hear the same proposition
twice, first as a report and then as a commitment.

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

A report (`~`) adds no premise. Personal identity remains `OPEN` for
Collapse and `OPPOSED` in the pool. Here and throughout, `OPEN` means
that neither sign follows from the selected grants and rules in this
fragment. Once Collapse commits to personal identity (`+`), the pool
gives `BOTH`. The [382 confession](../../sources/03-constantinople/case.json#L25-L31)
directly grants both `!sameperson(word,father)` and `sameessence(word,father)`.
A speaker can therefore go as far as affirming shared essence without
taking up the disputed premise. Replacing only the commitment with
`Collapse + sameessence(word,father)` leaves identity `OPPOSED` in the pool.

The [Python test](../../tests/test_context_11.py) checks both readings.
[Agda answer 103](../../agda/Sessions.agda#L1525-L1536) covers the original
clash alone. Its proof pairs the denial from `382` with a local
affirmation by Collapse. The place where a historian would need
evidence from Marcellus is precisely where the dialogue supplies a
speaker’s commitment.

### Does the Word’s existence before the world produce either clash?

On our reading of Nr. 54 the Word already existed before the world.
Could we then test Eusebius’s summary at 2.2.43 by asking about the
Son’s prior absence?
In the [dialogue language](../dialogues/README.md#what-the-results-mean)
`word` already names the Son. The [vocabulary](../../casaubon/corpus.py#L12-L30)
has no separate term `son`, so `Trial ? priorabsence(son)` gives
`ILL-TYPED`. Substituting `word` would assume the identification at
issue and supply a reference point for “beforehand.” We would be asking
whether the Word was absent before generation.

A narrower hypothetical trial takes only the Word’s pre-world existence
in Nr. 54 and approximates it by `beforeages(word)`. “Before the world”
and “before the ages” have different reference points. The predicate
also leaves out the move from inward preparation to outward action.
It cannot say when the Word subsists as Son. What we can ask is whether
even an explicit commitment to priority would give Trial grounds for
either Prior’s objection to Nicaea or Collapse’s objection to the letter
of 382.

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

Once Nicaea and Synod have each adopted their document, Trial makes
the third move. The first three answers in each row belong to Trial
alone. The last two give the verdicts when Trial joins each of the
other speakers in turn.

| Third move | Trial · priority | Trial · absence | Trial · identity | With 325 · absence | With 382 · identity |
| --- | --- | --- | --- | --- | --- |
| Affirm `Trial + beforeages(word)` | SUPPORTED | OPEN | OPEN | OPPOSED | OPPOSED |
| Report `Trial ~ beforeages(word)` | OPEN | OPEN | OPEN | OPPOSED | OPPOSED |
| Affirm `Trial + priorabsence(word)` | OPEN | SUPPORTED | OPEN | BOTH | OPPOSED |
| Affirm `Trial + sameperson(word,father)` | OPEN | OPEN | SUPPORTED | OPPOSED | BOTH |

The first two rows agree in both pools. Those answers alone conceal
the difference between affirming priority and merely reporting it.
Only the first answer column changes, from `SUPPORTED` to `OPEN`.
Even when Trial affirms priority, neither sign of absence or identity
follows from it. Each pool therefore retains just the direct denial,
from the anathemas of `325` for absence and the letter of `382` for
identity.

The last two rows locate the missing evidence. An affirmation of prior
absence produces the clash with Nicaea alone, while an affirmation of
personal identity produces the clash with the letter alone. These four
[Python controls](../../tests/test_context_11.py) fall outside the original
Agda transcript. They show how much a reader would have to supply even
after accepting the proposed reading of Nr. 54.

## Can a reader supply the missing objection?

For Split the question is whether we can recover a count of subjects
from a choice of title. The
[Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L35)
under `Nestorius` grants `christotokos(mary)`. A reader might take the
preference for *Christotokos* to distinguish two subjects, one born of
Mary and another divine. On that reading the reply itself would clash
with Cyril’s one Son. On the [local reading](../../sources/04-ephesus/README.md#L3-L10)
the title supplies no count of subjects.

We can see the distance between these readings by leaving the reply
in place throughout. Reader can report two subjects with `~` and still
have no grounds for either sign. Cyril’s one Son then suffices for
`OPPOSED` in the pool. Only when Reader endorses the count with `+`
does the pool give `BOTH`. Withdrawing the supposition by `pop` removes
the clash while preserving everything the reply supplied.

Could the dispute over the title itself carry us as far as Split?
The [Ephesus dialogue](04-ephesus.md#try-the-readings-side-by-side)
makes a different hypothetical addition to the same reply. The Word’s
human birth combines with `god(word)` to yield *Theotokos* by the rule
`title`. With `Reader + born(word,mary,human)` in place of the commitment
to two subjects, Reader thus has both titles. Yet two subjects remain
`OPEN` for Reader and `OPPOSED` in the pool with Cyril. Even this change
in what Reader can say of Mary leaves the count where it was.

The difference between Prior and Split now has a precise location.
Where Prior affirms prior absence, we can cite the first alternative
in §4 of Arius’s letter. Where Split affirms two subjects, a citation
of the preference for *Christotokos* still leaves the inference to
two subjects unexplained.

### Reproduction

From the repository root, the six reader commands above retrieve the
letter to Flacillus and the five sections of the polemic. The search
for **οὐκ ἦν** below finds the two catalog passages discussed at the
outset. The next commands replay the original dialogue and compare
the two documents’ independent closures.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 11
python3.12 -B dialogue.py --common 325 Arius
```

Each replay starts in a fresh [session](../dialogues/README.md) with
no documents, commitments or readings. Each `uses` selects a fragment
for that speaker alone. In the Collapse example the first move and the
last two reproduce lines 5, 19 and 20. The intervening moves test the
report in the same session. For Trial only the third move varies
between runs. The five questions follow the order of the answer
columns. In both examples each commitment (`+`) prints `OPEN` before
adding its premise. A report (`~`) prints `REPORTED` and adds no premise.

Three reductions isolate the contributions of Prior and Monothelite.

* Lines 4, 13 and 15 of the original give `Nicaea uses 325`,
  `Prior + priorabsence(word)` and `Nicaea&Prior ? priorabsence(word)`.
  The replies are `OPEN` before commitment and `BOTH` on pooling.
* Lines 4, 14, 15 and 16 retain only Prior’s `beforeages(word)`.
  After `OPEN`, the pool gives `OPPOSED` for prior absence and
  `SUPPORTED` for priority before the ages.
* Lines 9, 38, 40 and 41 give `OPEN`, then `BOTH` for two natural
  wills and `SUPPORTED` for two operations.

For the two letters, run `python3.12 -B dialogue.py` and paste the
block. Comments give the expected replies for the printed moves.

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
Since `&` pools premises for one question, the letter alone can supply
the proof of priority before the ages. To find what the two
documents agree on we have to compare what each can establish independently.
Only `begotten(word,father)` survives that comparison, the very grant
Prior left out.

## What is checked?

The original dialogue records 27 judgments, including eleven checks
before commitment, thirteen pooled clashes and three supported controls.
In [answers 100–101](../../agda/Sessions.agda#L1498-L1521) the two
questions about the Son’s origin share a context because the pool keeps
the same grants. That makes it possible to see two quite different uses
of negation side by side. The council supplies a derivation of the signed
denial of prior absence. For priority before the ages, the certificate
instead gives a function taking any derivation of `!beforeages(word)`
to the empty type. This is constructive negation of derivability.
It tells us why the pool has no denial of priority.

[Answer 110](../../agda/Sessions.agda#L1584-L1599) brings us back to
the question of attribution. We can follow the denial of two subjects
back through the exclusion rule to Cyril’s one Son. On the affirmative
side the proof stops at Split.

[Forward closure and backward certificates](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts, and the
[Python test](../../tests/test_study_11.py) checks the additional dialogue
with the two letters. Neither check settles the translation of a
passage into a grant. For Prior’s objection we have Arius’s own words
in §4. To attribute Split’s objection to Nestorius we would still
have to show why his choice of a Marian title commits him to two
subjects.
