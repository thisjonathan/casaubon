# Counterpositions · Who grants the disputed claim?

The words οὐκ ἦν occur both in Arius’s account of the Son’s origin
and in the closing anathemas of Nicaea. The anathemas tell us
which proposition the council condemned.
What entitles us to put that proposition in an opponent’s mouth?

In [case 11](../../sources/11-counterpositions/README.md) a hypothetical
speaker called Prior affirms the Son’s absence before generation.
We can dispense with Prior and still recover the clash. Arius makes
the claim in his letter to Eusebius of Nicomedia, where he also
affirms that the Son existed before the ages. The selected clauses
of Nicaea leave existence before the ages an open question.

The same test gives a different answer for Split, who counts two
subjects in Christ against Cyril’s one Son. On the reading examined
here, the selected reply of Nestorius leaves the count open. In both
disputes we can identify the premise that makes the clash. Only in
the first can we trace it to the rival letter.

## Read the quotation in its frame

Earlier in his letter Arius reports his opponent’s teaching, but
near the close he speaks for himself. Even where the speaker is
clear, the force of each claim depends on what we take the Son’s
existence to precede. The Greek excerpts and English glosses
in this section and the index come from the local catalog. The
external links identify recorded editions and source pages that
were not consulted.

**Arius to Eusebius of Nicomedia** · [Fourth Century Christianity · Urkunde 1, Theodoret column (GCS 44, pp. 25–26)](https://www.fourthcentury.com/urkunde-1/)

* [arius-ages](../../sources/catalog.json#L2-L16) · §3, Arius states his own position  
  ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων  
  Gloss — He came to be before times and before ages.
* [arius-before](../../sources/catalog.json#L17-L31) · §4, opening clause  
  καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν  
  Gloss — And before he was begotten or created or appointed or established, he was not.

The [Arius mapping](../../sources/01-nicaea/case.json#L19-L28) groups
both passages under [Church History I.4, close of letter](https://www.newadvent.org/fathers/27021.htm).
It records the claim of §3 as `beforeages(word)`. From the alternatives
in §4 it singles out the first, absence before generation, as
`priorabsence(word)`. The catalog flags variant wording in the second
Greek column.

If existence before the ages ruled out absence before generation,
Arius would contradict himself. Our reading leaves the kind of
priority undecided, and the [rules](../../casaubon/corpus.py#L62-L101)
make no such inference. The denial of absence before generation
comes from a passage in which the council sounds remarkably like Arius.

**Nicaea I** · [Fourth Century Christianity · Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/)

* [nicaea-before](../../sources/catalog.json#L64-L78) · Closing anathemas, second reported proposition  
  πρὶν γεννηθῆναι οὐκ ἦν  
  Gloss — Before he was begotten he was not.

In isolation the clause reads like an assertion. The [case notes](../../sources/01-nicaea/README.md#L5-L17)
restore the frame of condemnation. Since the negative οὐκ ἦν belongs
to the proposition under judgment, `priorabsence(word)` already
includes it. The further sign in `!priorabsence(word)` records the
council’s rejection of the whole proposition. This denial is a
direct grant under the document key `325`. To read the quotation as
an endorsement would put both witnesses on the same side.

Which of Arius’s two claims accounts for the clash? When we pool
the speakers’ premises for a single question, Prior’s affirmation
of `priorabsence(word)` and the council’s denial suffice. Either
alone gives just one sign.
If Prior keeps only `beforeages(word)`, the pool still opposes
prior absence and supports existence before the ages on Prior’s
word alone.

## Index by signed objection

The [original dialogue](../../sources/11-counterpositions/dialogue.txt)
never loads Arius’s letter. Its [mapping](../../sources/11-counterpositions/case.json)
defines no documents of its own, so the dialogue draws on texts
from other cases. All ten objectors are hypothetical. Prior alone
draws directly on a mapped rival letter, taking two claims from
`Arius` and leaving out
`begotten(word,father)`. The other names identify controversies.
A name by itself gives us no warrant for assigning the trial claim
to a person or community.

Each row sets an objection beside the direct grant that puts it in
dispute. Where two documents appear, each meets the objector separately.
Every pool gives **BOTH** on the question at the right. We can derive
both an affirmation and a denial, but the verdict alone tells us
neither who supplies the denial nor how we arrive at it.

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
a question about two, yet the denial changes hands. Against Split’s
two subjects, Cyril counts one Son and the anathemas of 553 count
one subject. From either grant `subjectsOneExcludesTwo` derives
`!count(subjects,two)`. In the disputes over natural wills and
operations, by contrast, the council of 681 supplies both counts
of two. Each objector supplies a count of one from which the denial
of two follows by `naturalwillsOneExcludesTwo` or `operationsOneExcludesTwo`.

Each rule excludes a rival count only on its own axis. Hence in
[lines 38–43](../../sources/11-counterpositions/dialogue.txt#L38-L43)
the verdict is still `SUPPORTED` for two operations in the pool
with Monothelite and for two natural wills in the pool with Monoenergist.
Even if we knew that a speaker affirmed one natural will, we would
need separate grounds for attributing one operation to that speaker.

**How far does a phrase reach?** [chalcedon-natures](../../sources/catalog.json#L156-L174)
· [Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
· Final confession, four adverbs

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Gloss — Recognized in two natures without confusion, change, division or separation.

NoMind and Mixture both come into conflict with the final confession
of Chalcedon. How much of it do we need to cite? For Mixture the
four adverbs suffice, since the mapping takes “without confusion”
as `!fusion` independently of `count(natures,two)`. The excerpt says
nothing about a human mind. To answer NoMind we need `mind(word)`,
which rests on the [rational soul reading](../../sources/05-chalcedon/README.md)
of the wider confession.

On the objector’s side, even a verbatim citation of “one nature”
would leave us unsure whether the speaker shared Mixture’s premise.
Under [553](../../sources/06-one-nature/README.md#L3-L11) the phrase
meets opposition on the reading `fusion`. On the reading `united`,
the very denial of fusion that produced the clash helps to support
the claim, since `united` follows from `union`, `!fusion` and `!divided`.

Much the same difficulty attends the language of sameness and of
honour. The [382 letter](../../sources/03-constantinople/README.md#L3-L13)
allows sameness of essence while denying personal identity, just as
the [787 Definition](../../sources/08-images/README.md) grants
`permitted(veneration,icon)` while denying permission for *latria*.
Whether the Word can be depicted in his humanity has its own grant.
An appeal to veneration alone would hardly justify attributing
Adorer’s premise to a speaker. The difficulty of tracing Collapse’s
premise to a profession of divine unity comes into sharp relief
when we can read both a critic’s accusation and the words he cites
in support of it.

Recorded source pages for the index · [325](https://www.papalencyclicals.net/councils/ecum01.htm)
· [382](https://www.papalencyclicals.net/councils/ecum02.htm)
· [431 and Nestorius](https://www.papalencyclicals.net/councils/ecum03.htm)
· [451](https://www.papalencyclicals.net/councils/ecum04.htm)
· [553](https://www.papalencyclicals.net/councils/ecum05.htm)
· [681](https://www.papalencyclicals.net/councils/ecum06.htm)
· [787](https://www.papalencyclicals.net/councils/ecum07.htm)

## Does Marcellus supply Collapse’s premise?

The salutation of the [Letter to Flacillus, 1](../../sources/_texts/first1k/tlg2018.tlg008.1st1K-grc1.xml#L129-L134)
(`flacillus`) names Eusebius as writer and Flacillus as recipient.
Eusebius says that in the first two books he let his opponent’s
words refute themselves. In the letter we can hear the two voices
within a single sentence.

Eusebius quotes Marcellus’s reason for writing (Nr. 115),
**διὰ τὸ ἕνα γνωρίζειν θεόν,** “because he acknowledges
one God.” Only **after** the quotation does Eusebius suggest that
even dividing the work might leave room for the Son’s subsistence.
How does he get from Marcellus’s profession of one God to a doubt
about the place Marcellus allows the Son?

In [Against Marcellus, 2.2.39–43](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L790-L803)
(`marcellus`) the question turns on what changes when the Word goes
forth. At 2.2.39 Eusebius quotes Marcellus (Nr. 108),
**προῆλθεν ὁ λόγος δραστικῇ ἐνεργείᾳ**, “the Word went forth in effective action.”
The Word goes forth so that all things may come to be through him.
What preceded this act matters because the quotation looks ahead
to a return after judgment, the restoration of all things and the
end of all opposing activity. The Word is then to be in God as he
was before the world existed.

The next quotation (Nr. 54) at 2.2.40 takes us back to that beginning.
**πρὸ γὰρ τοῦ τὸν κόσμον εἶναι ἦν ὁ λόγος ἐν τῷ πατρί.**
“For before the world existed the Word was **in** the Father.”
The Word who goes forth to make the world had already prepared it
inwardly in thought. On this reading, what begins with the going
forth is the outward work of creation. The Word already exists.

At 2.2.41 the subject of the quotation (Nr. 34) shifts to human sonship.
In explaining how the human being can become Son of God, the passage
speaks of communion and of sonship by adoption (a tentative reading
of **θέσει**). It looks ahead to renewed union with God “as Word” at
the end of the work. **After** the quotation closes, Eusebius accuses
Marcellus of denying the Son of God.

Why should an account of how the human being becomes Son amount to
a denial of the Son? The last two sections contain no marked quotation.
At 2.2.42 Eusebius begins **εἰ γὰρ ἓν καὶ ταὐτὸν ἦν ὁ θεὸς καὶ ὁ ἐν αὐτῷ λόγος,**
“For **if** God and the Word in him were one and the same,” and argues
that no one can be his own father. The identity assumed in the
conditional explains the force of the accusation. The conditional
itself cannot establish that Marcellus granted its antecedent.

At 2.2.43 Eusebius sums up what he takes his opponent to have said.
It is the Son whose prior subsistence is at issue in the charge
**μήτε εἶναι μήτε προϋφεστάναι τὸν τοῦ θεοῦ υἱόν**,
“that the Son of God neither exists nor subsisted beforehand.”
In the Son’s place Eusebius finds **ψιλὸν δὲ λόγον ἔνδον**, “but a mere Word within,”
now at rest, now active in God. Yet if Nr. 34 asks when sonship
belongs to the human being, a reader can still leave undecided
whether the Word already subsisted as Son in some other sense.

To reach Collapse’s hypothetical `sameperson(word,father)` we would
have to take God in the conditional as the Father and sameness as
personal identity. We could instead understand the language of
unity to concern shared essence and leave the personal relation
undecided. Neither reading follows from “in” alone. Even on the
first reading, the predicate loses the qualification “before the world existed.”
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
suffice for the original clash. Synod adopts the letter of 382 and
Collapse affirms personal identity. When they pool their premises,
the denial in the letter meets an affirmation in Collapse’s own
voice. A reader citing Eusebius’s conditional could merely report
the claim. In the exchange below Collapse does just that before
committing to it.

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

Because a report (`~`) adds no premise, personal identity remains
`OPEN` for Collapse and `OPPOSED` in the pool. Here and throughout,
`OPEN` means that neither sign follows from the selected grants and
rules in this fragment. Only when Collapse affirms personal identity
(`+`) does the pool give `BOTH`.

The [382 confession](../../sources/03-constantinople/case.json#L25-L31)
itself grants both `!sameperson(word,father)` and `sameessence(word,father)`.
A speaker can therefore go as far as affirming shared essence without
taking up the disputed premise. Replacing only the commitment with
`Collapse + sameessence(word,father)` leaves personal identity
`OPPOSED` in the pool.

The [Python test](../../tests/test_context_11.py) checks both readings.
[Agda answer 103](../../agda/Sessions.agda#L1525-L1536) covers the original
clash alone, pairing the denial from `382` with a local affirmation
by Collapse. Precisely where the dialogue supplies a speaker’s
commitment, a historian would need evidence from Marcellus.

### Does the Word’s existence before the world produce either clash?

Where Nr. 54 speaks of the Word’s existence before the world,
Eusebius’s summary at 2.2.43 concerns the prior subsistence of the
Son. Can we ask about the Son’s prior absence without prejudging
the relation between the two? In the [dialogue language](../dialogues/README.md#what-the-results-mean)
`word` already names the Son. Since the [vocabulary](../../casaubon/corpus.py#L12-L30)
has no separate term `son`, `Trial ? priorabsence(son)` gives
`ILL-TYPED`. Substituting `word` would assume the very identification
at issue and supply a reference point for “beforehand.” We would be
asking whether the Word was absent before generation.

Even if we grant that identification, the creation of the world
and the generation of the Son remain distinct points of reference.
In Nr. 54 the Word who becomes the world’s maker was already preparing
it. The return after judgment in Nr. 108 and the renewed union in
Nr. 34 look back to an earlier condition of the Word. What the
Word will again be tells us neither that he was once absent before
generation nor that he and the Father were then one person. To
assign Eusebius’s summary to Prior we would have to read “beforehand”
in §43 as “before he was begotten,” the very qualification Arius
supplies in §4.

A narrower hypothetical trial approximates the Word’s existence
before the world in Nr. 54 by `beforeages(word)`. “Before the world”
and “before the ages” have different reference points, and the
predicate leaves out the passage from inward preparation to outward
action. It cannot say when the Word subsists as Son. We can ask,
though, whether even an explicit affirmation of priority would
give Trial grounds for Prior’s objection to Nicaea or Collapse’s
objection to the letter of 382.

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

Nicaea and Synod each adopt their document before Trial speaks.
The first three answers in each row show what Trial can establish
alone. The last two show what follows when Trial joins each of the
other speakers in turn.

| Third move | Trial · priority | Trial · absence | Trial · identity | With 325 · absence | With 382 · identity |
| --- | --- | --- | --- | --- | --- |
| Affirm `Trial + beforeages(word)` | SUPPORTED | OPEN | OPEN | OPPOSED | OPPOSED |
| Report `Trial ~ beforeages(word)` | OPEN | OPEN | OPEN | OPPOSED | OPPOSED |
| Affirm `Trial + priorabsence(word)` | OPEN | SUPPORTED | OPEN | BOTH | OPPOSED |
| Affirm `Trial + sameperson(word,father)` | OPEN | OPEN | SUPPORTED | OPPOSED | BOTH |

From the two pooled answers in the first row we might never suspect
that Trial had affirmed priority. Both pools give exactly the same
answers in the second row, where Trial merely reports it. The
difference appears only when we ask Trial about priority itself
(`SUPPORTED` in the first row, `OPEN` in the second). Even an
affirmation of priority settles neither of the other questions
in either direction. Each pool therefore retains just the direct
denial, from the anathemas of `325` for absence and the letter of `382` for identity.

In the last two rows an affirmation of prior absence produces the
clash with Nicaea alone, while an affirmation of personal identity
produces the clash with the letter alone. Yet the pools can obscure
another difference concerning §42. With `Trial ~ sameperson(word,father)`
as the third move, Trial reports the antecedent on the personal
identity reading without endorsing it. With
`Trial + sameessence(word,father)`, Trial endorses a claim both
documents already grant. Although Trial makes a commitment only
in the second exchange, both substitutions give `OPPOSED` in each pool.

The [pooling argument](../research/theory.md#one-theorem-about-all-selections)
takes a particularly simple form here. No [rule](../../casaubon/corpus.py#L62-L101)
concludes either sign of personal identity between Word and Father
or of absence before generation. Even when we admit hypothetical
premises, each sign must therefore come directly from a participant.
The two questions can distinguish
which objection a reader adopts, yet they cannot distinguish a
report of identity from an affirmation of shared essence. These
[Python trials](../../tests/test_context_11.py) fall outside the
original Agda transcript.

## Can a reader supply the missing objection?

For Split, as for Prior, we have a rival letter to consult. Here
the question is whether a choice of title tells us how many subjects
the writer distinguishes in Christ. The [Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L35)
under `Nestorius` grants `christotokos(mary)`. A reader might take
the preference for *Christotokos* to distinguish two subjects, one
born of Mary and another divine. On that reading the reply itself
would clash with Cyril’s one Son. On the [local reading](../../sources/04-ephesus/README.md#L3-L10)
the title supplies no count of subjects.

The reply stays in place throughout the exchange below. When Reader
merely reports two subjects with `~`, the count remains open for
Reader and Cyril’s one Son suffices for `OPPOSED` in the pool.
Only when Reader endorses the count with `+` does the pool give
`BOTH`. Discharging the supposition with `pop` removes the clash
while preserving everything the reply supplied.

We can even change what Reader can say of Mary without coming any
closer to Split’s objection. The [Ephesus dialogue](04-ephesus.md#try-the-readings-side-by-side)
adds the Word’s human birth hypothetically to the same reply.
Combined with `god(word)`, that premise yields *Theotokos* by the
rule `title`. With `Reader + born(word,mary,human)` in place of the
commitment to two subjects, Reader can thus affirm both titles.
Yet two subjects remain `OPEN` for Reader and `OPPOSED` in the pool
with Cyril.

We could dispense with Prior because the first alternative in §4
of Arius’s letter supplied his premise. To dispense with Split we
would need an argument from the preference for *Christotokos* to
the count of two subjects.

### Reproduction

From the repository root, the six reader commands above retrieve
the letter to Flacillus and the five sections of the polemic.
The search for **οὐκ ἦν** below finds the two catalog passages
discussed at the outset. The remaining commands replay the original
dialogue and compare the conclusions that Nicaea and Arius each
support independently.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 11
python3.12 -B dialogue.py --common 325 Arius
```

Begin each replay in a fresh [session](../dialogues/README.md) with
no documents, commitments or readings. Each `uses` selects a fragment
for that speaker alone. In the Collapse example the first move and
the last two reproduce lines 5, 19 and 20, with the intervening
moves testing the report in the same session. For Trial, vary only
the third move between runs. The five questions follow the order
of the answer columns. In both examples each commitment (`+`) prints
`OPEN` before adding its premise, whereas a report (`~`) prints
`REPORTED` and adds no premise.

Three shorter exchanges isolate the contributions of Prior and
Monothelite. Each keeps only the indicated lines of the original.

* Lines 4, 13 and 15 of the original give `Nicaea uses 325`,
  `Prior + priorabsence(word)` and `Nicaea&Prior ? priorabsence(word)`.
  The replies are `OPEN` before commitment and `BOTH` on pooling.
* Lines 4, 14, 15 and 16 retain only Prior’s `beforeages(word)`.
  After `OPEN`, the pool gives `OPPOSED` for prior absence and
  `SUPPORTED` for priority before the ages.
* Lines 9, 38, 40 and 41 give `OPEN`, then `BOTH` for two natural
  wills and `SUPPORTED` for two operations.

To compare the two letters with the constructed objections, run
`python3.12 -B dialogue.py` and paste the block below. Comments
give the expected replies for moves that print judgments or reports.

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

**Who supplied the sign?** The first pool reproduces both verdicts
of [lines 15–16](../../sources/11-counterpositions/dialogue.txt#L12-L16),
though `Arius` now supplies the positive proofs that Prior supplied
in the original. Since `&` pools premises for one question, the
letter alone suffices to establish priority before the ages.
Agreement requires an independent proof on each side. Only
`begotten(word,father)` survives that comparison, the very grant
Prior left out.

## What is checked?

The original dialogue records 27 judgments, including eleven checks
before commitment, thirteen pooled clashes and three supported controls.
In [answers 100–101](../../agda/Sessions.agda#L1498-L1521) the questions
about the Son’s origin share a context because the pool keeps the same
grants. With the premises held fixed, we can see just how differently
negation enters the two proofs.

For absence before generation we have a derivation of a signed
denial from the council. For existence before the ages the certificate
shows why the pool can supply no denial. It gives a function taking
any derivation of `!beforeages(word)` to the empty type. This is
constructive negation of derivability.

In [answer 110](../../agda/Sessions.agda#L1584-L1599) we can follow the
denial of two subjects back through the exclusion rule to Cyril’s
one Son. On the affirmative side the proof stops at Split.

[Forward closure and backward certificates](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts, and the
[Python test](../../tests/test_study_11.py) checks the additional dialogue
with the two letters. Neither check settles how to translate a
passage into a grant. What entitles us to put Prior’s objection in
Arius’s mouth is his own account in §4. To attribute Split’s
objection to Nestorius we would still have to show why his choice
of a Marian title commits him to two subjects.
