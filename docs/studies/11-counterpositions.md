# Counterpositions · Who grants the disputed claim?

“He was not” (οὐκ ἦν) appears among the claims about the Son of God
that the bishops condemn in the closing anathemas of Nicaea. We know
what the bishops opposed. How do we know who said it?

In [case 11](../../sources/11-counterpositions/README.md) an invented
speaker called Prior says that the Son did not exist before the
Father begot him. Another speaker, Split, counts two subjects in
Christ where Cyril of Alexandria confesses one Son. In each case
we can produce a clash by giving the objector the disputed claim.
What happens when we put a letter in the objector’s place?

On the readings examined here, Arius’s letter supplies Prior’s
claim, while the reply of Nestorius to Cyril leaves Split’s count
open. Before turning from Arius to Nestorius, we consider what
we can learn from an opponent’s testimony. When Eusebius of
Caesarea quotes Marcellus and draws out what he takes the words
to imply, how much of the argument belongs to Marcellus?

## Read the quotation in its frame

Arius writes οὐκ ἦν of the Son in his letter to Eusebius of
Nicomedia. Earlier in the letter he reports his opponent’s teaching,
so the words alone would hardly settle whose claim this is.
Near the close he gives his own account, using
“before” with two different points of reference.

The Greek excerpts and English glosses here and in the index come
from the local catalog. The external links record editions and
source pages that were not consulted.

**Arius to Eusebius of Nicomedia** · [Fourth Century Christianity · Urkunde 1, Theodoret column (GCS 44, pp. 25–26)](https://www.fourthcentury.com/urkunde-1/)

* [arius-ages](../../sources/catalog.json#L2-L16) · §3, Arius states his own position  
  ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων  
  Gloss — He came to be before times and before ages.
* [arius-before](../../sources/catalog.json#L17-L31) · §4, opening clause  
  καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν  
  Gloss — And before he was begotten or created or appointed or established, he was not.

The [Arius mapping](../../sources/01-nicaea/case.json#L19-L28) groups
both passages under [Church History I.4, close of letter](https://www.newadvent.org/fathers/27021.htm).
In the dialogue `word` names the Son. From §3 we give Prior the
claim that the Son existed before the ages, `beforeages(word)`.
From §4 we take only the first alternative, that he did not exist
before he was begotten, `priorabsence(word)`. The catalog notes
variant wording in the second Greek column.

If existence before the ages ruled out absence before generation,
Arius would contradict himself. We leave the kind of priority
undecided, and the [rules](../../casaubon/corpus.py#L62-L101) draw
no such inference. Which claim do the bishops at Nicaea reject?

**Nicaea I** · [Fourth Century Christianity · Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/)

* [nicaea-before](../../sources/catalog.json#L64-L78) · Closing anathemas, second reported proposition  
  πρὶν γεννηθῆναι οὐκ ἦν  
  Gloss — Before he was begotten he was not.

The [case notes on the condemnation](../../sources/01-nicaea/README.md#L5-L17)
supply the frame missing from the excerpt. The words “he was not”
belong to the proposition `priorabsence(word)`. The bishops condemn
it as a whole, so the editor records `!priorabsence(word)` under
the document key `325` as a direct grant, a premise assigned to
this passage. Reading the quotation as an endorsement would put
the bishops on Arius’s side.

Of Prior’s two claims, only absence before generation is needed
for the clash. Pooling that claim alone with the council’s premises
gives us both an affirmation and a denial. If Prior keeps only the
claim about the ages, the council’s denial stands unchallenged.
We can still affirm that the Son existed before the ages, but only
on Prior’s word. The selected Nicene clauses leave that question open.

## Index by signed objection

Could a historical speaker take the place of any of the ten
invented objectors in the [original dialogue](../../sources/11-counterpositions/dialogue.txt)?
We would need evidence that the speaker endorses the claim in
the first column, including its sign. A leading `!` marks a denial,
and an unmarked claim is an affirmation. Thus Prior affirms that
the Son (`word`) did not exist before he was begotten, and Nicaea
(`325`) denies that very claim.

Only Prior draws directly on a rival letter. The other names
identify controversies. Even Prior leaves out one of the three
premises the editor assigns to Arius’s letter under the key
`Arius`, namely `begotten(word,father)`, the claim that the Father
begets the Son.

The dialogue never loads the letter itself. Its [case mapping](../../sources/11-counterpositions/case.json)
defines no documents, so the texts that answer the objectors all
come from earlier cases. The third column gives each document’s
key and the premise the editor takes directly from the passage.
We pool that document’s premises with the objector’s claims,
taking each document separately where two appear. Every question
in the last column yields **BOTH**, an affirmation and a denial.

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

**Which side supplies the denial?** In the rows that ask about two,
both parties affirm a count. Split affirms two subjects in Christ.
Cyril’s one Son and the one subject of the anathemas of 553 each
exclude that count, so from either grant
`subjectsOneExcludesTwo` derives `!count(subjects,two)`. For natural
wills and operations (ways of acting), the council of 681 itself
affirms two of each. Here the denial comes from the objector’s
count of one, through `naturalwillsOneExcludesTwo` or
`operationsOneExcludesTwo`.

An exact count excludes a rival count only of the same thing.
In [lines 38–43](../../sources/11-counterpositions/dialogue.txt#L38-L43)
the council’s two operations therefore stand unchallenged
(`SUPPORTED`) against Monothelite, as do its two natural wills
against Monoenergist. To attribute both objections to one speaker
we would need evidence about both willing and acting.

**How far does a phrase reach?** Two rows cite the confession of
Chalcedon. Do the four adverbs that describe the union of Christ’s
two natures answer both Mixture and NoMind?

[chalcedon-natures](../../sources/catalog.json#L156-L174)
· [Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
· Final confession, four adverbs

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Gloss — Recognized in two natures without confusion, change, division or separation.

The words “without confusion” suffice to answer Mixture because
the editor takes them to exclude fusion (`!fusion`) independently
of the count of two natures (`count(natures,two)`). Yet none of
the four adverbs answers NoMind. The claim that Christ had a
human mind, `mind(word)`, rests
on the [rational soul reading](../../sources/05-chalcedon/README.md)
of the wider confession.

Suppose we could quote an opponent saying “one nature”. Would that
give us Mixture’s objection? Under [553](../../sources/06-one-nature/README.md#L3-L11)
it would if the speaker meant fusion. If the speaker meant union
without confusion or division, the council’s very denial of fusion
helps establish the claim. On this reading `united` follows from
`union`, `!fusion`, and `!divided`.

Would a defence of honouring an icon give us Adorer’s claim that
we may adore the icon? The [787 Definition](../../sources/08-images/README.md)
permits veneration, `permitted(veneration,icon)`, while reserving
*latria*, or adoration, for the divine nature. Whether the Word
can be depicted in his humanity is the separate question raised
by Iconoclast, with its own grant.

Recorded source pages for the index · [325](https://www.papalencyclicals.net/councils/ecum01.htm)
· [382](https://www.papalencyclicals.net/councils/ecum02.htm)
· [431 and Nestorius](https://www.papalencyclicals.net/councils/ecum03.htm)
· [451](https://www.papalencyclicals.net/councils/ecum04.htm)
· [553](https://www.papalencyclicals.net/councils/ecum05.htm)
· [681](https://www.papalencyclicals.net/councils/ecum06.htm)
· [787](https://www.papalencyclicals.net/councils/ecum07.htm)

## Does Marcellus supply Collapse’s premise?

The invented speaker Collapse affirms that the Word and the Father
are the same person. The [382 letter](../../sources/03-constantinople/README.md#L3-L13)
to the western bishops shows how much turns on the sense of “same”.
It affirms that they share one divine essence while denying personal
identity. Eusebius of Caesarea comes close to stating Collapse’s
claim in the course of attacking Marcellus. How far can we trace
it back to the man he quotes?

In the salutation of the
[Letter to Flacillus, 1](../../sources/_texts/first1k/tlg2018.tlg008.1st1K-grc1.xml#L129-L134)
(`flacillus`), Eusebius names himself as writer and Flacillus as
recipient. He tells Flacillus that in the first two books he let
his opponent’s words refute themselves. Yet in the letter itself
we can hear him pass from quotation to comment within a single
sentence.

The Greek edition numbers the quotations. In the first of our
examples (Nr. 115), Eusebius quotes Marcellus’s reason for writing
one work,
**διὰ τὸ ἕνα γνωρίζειν θεόν,** “because he acknowledges
one God.” The quotation ends there. It is Eusebius who suggests that
even dividing the work might leave room for the Son’s subsistence,
his existence in his own right. Why should acknowledging one God
leave so little room for the Son?

In [Against Marcellus, 2.2.39–43](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L790-L803)
(`marcellus`) we can follow the argument back to Marcellus’s
account of creation. Was the Word already distinct from the Father
before he went forth to create the world? At 2.2.39 Eusebius
quotes Marcellus (Nr. 108),
**προῆλθεν ὁ λόγος δραστικῇ ἐνεργείᾳ**, “the Word went forth in effective action.”
The Word goes forth so that all things may come to be through him.
What preceded this act matters because the quotation looks ahead
to a return after judgment, the restoration of all things, and the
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

Where Nr. 54 places the Word **in** the Father, Eusebius asks what
follows if God and the Word in him are **the same**. He begins 2.2.42
**εἰ γὰρ ἓν καὶ ταὐτὸν ἦν ὁ θεὸς καὶ ὁ ἐν αὐτῷ λόγος,**
“For **if** God and the Word in him were one and the same,” and
argues that no one can be his own father. If the Word in the Father
were the Father himself, how could he already be the Father’s Son?

Before drawing his conclusion, Eusebius describes God as alone
and identical with his own Word. That description may still fall
within the scope of “if”. Yet Marcellus himself says in Nr. 54
that nothing else existed besides God. Eusebius has grounds for
speaking of God alone. Does that exclude a distinction of persons
within the one God? Neither 2.2.42 nor 2.2.43 contains a marked
quotation.

At 2.2.43 Eusebius sums up what he takes his opponent to have said.
It is the Son whose prior subsistence is at issue in the charge
**μήτε εἶναι μήτε προϋφεστάναι τὸν τοῦ θεοῦ υἱόν**,
“that the Son of God neither exists nor subsisted beforehand.”
In the Son’s place Eusebius finds **ψιλὸν δὲ λόγον ἔνδον**, “but a mere Word within,”
now at rest, now active in God. Yet if Nr. 34 asks when sonship
belongs to the human being, a reader can still leave undecided
whether the Word already subsisted as Son in some other sense.

To attribute `sameperson(word,father)` to Marcellus we would need
grounds for saying that he too understood God here as the Father
and sameness as personal identity. If unity concerns shared essence,
the personal relation remains undecided and the objection about
being one’s own father loses its force. The word “in” in Nr. 54
settles neither reading. Even on the first, Collapse’s formula
drops the qualification “before the world existed.”

In the [offline Greek reader](../../sources/_texts/first1k/README.md),
`flacillus` and `marcellus` locate texts. Neither key supplies a
document or a grant in the dialogue.

Both XML headers credit Eusebius of Caesarea. **1906**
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

In [lines 5, 19, and 20](../../sources/11-counterpositions/dialogue.txt#L5-L20)
of the dialogue, Synod adopts the letter of 382, which denies
that the Word and the Father are the same person. Collapse affirms
that they are. These three lines suffice for the original clash.
Suppose Collapse takes personal identity to be the premise of
Eusebius’s conditional in *Against Marcellus* 2.2.42. What happens
if Collapse first reports that premise without endorsing it?

We ask (`?`) what follows for Collapse alone and then pool the
two speakers’ premises (`&`). We repeat the pooled question after
Collapse moves from reporting (`~`) to affirming (`+`).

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

A report adds no premise. Personal identity therefore remains
`OPEN` for Collapse, meaning that neither answer follows from the
selected evidence and rules. In the pool the letter alone answers
the question, so we get `OPPOSED`, a denial only. Once Collapse
affirms personal identity, the pool gives `BOTH`.

The [382 confession](../../sources/03-constantinople/case.json#L25-L31)
itself grants both `!sameperson(word,father)` and `sameessence(word,father)`.
If Collapse understands unity as shared essence, the two speakers
can agree on that point. Replacing only the commitment with
`Collapse + sameessence(word,father)` leaves personal identity
`OPPOSED` in the pool.

The [Python test](../../tests/test_context_11.py) checks both readings.
[Agda answer 103](../../agda/Sessions.agda#L1525-L1536) covers the original
clash alone, pairing the denial from `382` with a local affirmation
by Collapse. Precisely where the dialogue supplies a speaker’s
commitment, a historian would need evidence from Marcellus.

### Does the Word’s existence before the world produce either clash?

Marcellus places the **Word** in the Father before the world
existed (Nr. 54). Does that give us grounds to identify the Word
with the Father, as Collapse does, or to say with Prior that the
Son did not exist before he was begotten?

The second possibility arises from Eusebius’s charge against
Marcellus in *Against Marcellus* 2.2.43. It is the **Son** who
“neither exists nor subsisted beforehand” in Eusebius’s account
of his opponent’s position. To compare the charge with the
quotation we must decide how the Son and the Word are related.

Suppose a reader called Trial asks about the Son’s absence before
generation. In the [dialogue language](../dialogues/README.md#what-the-results-mean)
`word` already names the Son. Since the [vocabulary](../../casaubon/corpus.py#L12-L30)
has no separate term `son`, `Trial ? priorabsence(son)` gives
`ILL-TYPED`. Substituting `word` would settle the identification
in advance. The choice of `priorabsence` would also supply a
reference point for “beforehand.”

Even granting the identification, we must distinguish the creation
of the world from the generation of the Son. The return after judgment
in Nr. 108 and the renewed union in Nr. 34 recall an earlier condition
of the Word, who in Nr. 54 was already preparing the world. What he
will again be tells us neither that he was absent before generation
nor that he and the Father were then one person. Prior needs
“beforehand” in §43 to mean “before he was begotten,” the very
qualification Arius supplies in §4.

Suppose Trial affirms `beforeages(word)` as an approximation to
Nr. 54. “Before the ages” differs from “before
the world”, and the formula leaves out the passage from inward
preparation to outward action. It cannot tell us when the Word
subsists as Son. Would accepting even this approximation put
Trial at odds with Nicaea (`325`) over absence before generation
or with the letter of 382 over personal identity?

Only the third move varies from row to row. The first three
questions ask what Trial alone can establish about existence
before the ages, absence before generation, and personal identity.
The last two pool Trial’s premises with each document separately.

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

| Third move | Trial · priority | Trial · absence | Trial · identity | With 325 · absence | With 382 · identity |
| --- | --- | --- | --- | --- | --- |
| Affirm `Trial + beforeages(word)` | SUPPORTED | OPEN | OPEN | OPPOSED | OPPOSED |
| Report `Trial ~ beforeages(word)` | OPEN | OPEN | OPEN | OPPOSED | OPPOSED |
| Affirm `Trial + priorabsence(word)` | OPEN | SUPPORTED | OPEN | BOTH | OPPOSED |
| Affirm `Trial + sameperson(word,father)` | OPEN | OPEN | SUPPORTED | OPPOSED | BOTH |

Could we tell from the two pools whether Trial endorsed the claim
about the ages? Only Trial’s own answer about priority distinguishes
the first two rows. The [pooling argument](../research/theory.md#one-theorem-about-all-selections)
turns on a feature of the [rules](../../casaubon/corpus.py#L62-L101).
None can affirm or deny absence before generation or personal
identity. Each document supplies its own denial, so a clash requires
Trial to affirm the very claim that document denies.

The same two denials can conceal quite different readings of §42.
With `Trial ~ sameperson(word,father)`, Trial
reports Eusebius’s premise on the personal identity reading.
With `Trial + sameessence(word,father)`, Trial endorses a claim
both documents already grant. Neither move supplies the disputed
affirmation in either pool, so both answers stay `OPPOSED`.
These [Python trials](../../tests/test_context_11.py) fall outside
the original Agda transcript.

## Can a reader supply the missing objection?

In his second letter to Nestorius, Cyril of Alexandria confesses
one Son. Does Nestorius’s reply give us grounds to count two
subjects in Christ, as the invented speaker Split does?

According to the [local reading](../../sources/04-ephesus/README.md#L3-L10),
Nestorius prefers to call Mary *Christotokos*, Mother of Christ.
A reader might take that preference to distinguish two subjects,
one born of Mary and another divine. On that reading the reply
itself would clash with Cyril’s one Son. In the mapping of the
[Reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L25-L35),
the editor records the title under `Nestorius` as `christotokos(mary)`
and leaves the count undecided.

To see who supplies the count, we give a speaker called Reader
the same reply throughout. While Reader merely reports two
subjects (`~`), the count stays `OPEN` for Reader. When we pool
the reply with Cyril’s letter, his one Son excludes two subjects,
so the answer is `OPPOSED`. Only when Reader endorses two subjects
(`+`) does the pool give `BOTH`.
Withdrawing just that supposition (`pop`) removes the clash without
losing a word of the reply.

Even a change in what Reader can say of Mary need not bring us
closer to Split. The [Ephesus dialogue](04-ephesus.md#try-the-readings-side-by-side)
adds the Word’s human birth hypothetically to the same reply.
Since the reply already grants the Word’s divinity, `god(word)`,
the rule `title` now yields *Theotokos*, Mother of God. With
`Reader + born(word,mary,human)` in place of the commitment to two
subjects, Reader can affirm both titles. Two subjects remain
`OPEN` for Reader and `OPPOSED` in the pool with Cyril.

### Reproduction

From the repository root, the six reader commands in the Marcellus
section retrieve Eusebius’s letter to Flacillus and the five
sections of *Against Marcellus*. The search for **οὐκ ἦν** below
finds the passages in Arius’s letter and the Nicene anathemas.
The remaining commands replay the original dialogue and compare
the conclusions that Nicaea and Arius each support independently.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon run 11
python3.12 -B dialogue.py --common 325 Arius
```

Begin each replay in a fresh [session](../dialogues/README.md) with
no documents, commitments, or readings. Each `uses` selects a fragment
for that speaker alone. In the Collapse example the first move and
the last two reproduce lines 5, 19, and 20, with the intervening
moves testing the report in the same session. For Trial, vary only
the third move between runs. The five questions follow the order
of the answer columns. In both examples each commitment (`+`) prints
`OPEN` before adding its premise, whereas a report (`~`) prints
`REPORTED` and adds no premise.

Three shorter exchanges isolate Prior’s two claims about the
Son’s origin and Monothelite’s claim that Christ has one natural
will. Each keeps only the indicated lines of the original.

* Lines 4, 13, and 15 of the original give `Nicaea uses 325`,
  `Prior + priorabsence(word)`, and `Nicaea&Prior ? priorabsence(word)`.
  The replies are `OPEN` before commitment and `BOTH` on pooling.
* Lines 4, 14, 15, and 16 retain only Prior’s `beforeages(word)`.
  After `OPEN`, the pool gives `OPPOSED` for prior absence and
  `SUPPORTED` for priority before the ages.
* Lines 9, 38, 40, and 41 give `OPEN`, then `BOTH` for two natural
  wills and `SUPPORTED` for two operations.

To compare Arius’s letter and Nestorius’s reply with the objections
of Prior and Split respectively, run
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

Replacing Prior with `Arius` preserves both verdicts of
[Prior’s exchange with Nicaea, lines 15–16](../../sources/11-counterpositions/dialogue.txt#L12-L16).
The letter alone suffices for the pooled answer about the ages because
`&` makes either speaker’s premises available. Agreement requires
an independent proof on each side. Only `begotten(word,father)`
survives that comparison, the very grant Prior left out.

## What is checked?

The original dialogue records 27 judgments, including eleven checks
before commitment, thirteen pooled clashes, and three supported controls.
How can we tell which side supplied each premise? The Agda proofs
for [answers 100–101](../../agda/Sessions.agda#L1498-L1521) share a
context because both questions draw on the same Nicene clauses
and the same two claims from Prior. Prior affirms that the Son
did not exist before he was begotten and that he existed before
the ages.

For absence before generation the proof cites the council’s
signed denial directly. To show that Prior’s claim about the ages
stands unchallenged, the proof must rule out every way of deriving
a denial from these premises. The certificate gives a function taking
any derivation of `!beforeages(word)` to the empty type, a collection
with no members. This is constructive negation of derivability.

In [answer 110](../../agda/Sessions.agda#L1584-L1599) we can follow the
denial of two subjects in Christ back through the exclusion rule
to Cyril’s one Son. On the affirmative side the proof stops at
the invented objector Split.

[Forward closure and backward certificates](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts, and the
[Python test](../../tests/test_study_11.py) checks the additional dialogue
with the two letters. Neither check settles how to translate a
passage into a grant. What entitles us to put Prior’s objection in
Arius’s mouth is his own account in §4. To attribute Split’s
objection to Nestorius we would still have to show why his choice
of a Marian title commits him to two subjects.
