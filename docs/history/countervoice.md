# Did the opponents also say that God once lacked truth?

In *Against the Arians* [I §20](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L931-L936)
Athanasius uses *οὐκ ἦν* twice in a single sentence. He begins with
a claim about the Son of God, *οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ* (“the Son was not
before he was begotten”). When the verb recurs, its subject is truth,
*οὐκ ἦν ἀεὶ ἐν τῷ Θεῷ ἡ ἀλήθεια* (“truth was not always in God”).
Can we cite both clauses as evidence of what his opponents taught,
or does the second tell us what Athanasius thought followed from
the first?

Bright’s edition puts *Εἰ γὰρ* (“for if”) just outside the opening
quotation mark and closes the quotation after “begotten”. Even
without the marks, the “if” makes the Son’s absence the condition
and the absence of truth the consequence. The grammar alone cannot
tell us whether the opponents conceded both points.

Earlier in the oration Athanasius quotes the same words about the
Son. There we can distinguish what he says his opponents wrote
from what he thinks they must admit. When we return to §20, the
reason Athanasius gives for rejecting the second clause will help
us judge who drew the consequence.

## What does he say they wrote?

In [I §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L518-L525)
Bright puts quotation marks around two answers. To tell which
one Athanasius says his opponents wrote, we need the words that
introduce each answer. Where *ἀνάγκη* (“it is necessary”) governs
*λέγειν* (“to say”), Athanasius argues
that his opponents must admit a time before the Word, his name for
the Son. A few lines later he introduces the clause about the Son’s
absence before begetting with *γράφοντες εἰρήκατε* (“you said in writing”).
Here Athanasius claims to report their own words.

The plural “you” addresses his opponents collectively. The XML
preserves a marginal note beside the report (“De Syn. 17.”) that
the reading text omits.
Neither verb nor note identifies a verbatim extract from Arius’s letter.

Across the page break Athanasius adds *ταὐτόν ἐστι λέγειν ὑμᾶς*
(“it amounts to your saying the same thing”). He takes their words
to mean “there once was when he was not.” He still addresses
his opponents, but Athanasius himself supplies the reason for
equating the two sayings. He reads both as implying a time before
the Word. We can accept his report of what they wrote and still
dispute whether “before” commits them to a time without the Son.

## Who refuses the consequence?

In §20 the words Athanasius says his opponents wrote become the
condition. The consequence takes us from a time without the Son
to a time without truth in God. Athanasius gives no comparable
report that his opponents wrote this too. As soon as the sentence
ends, Athanasius objects, *Ἀλλὰ τοῦτο λέγειν οὐ θέμις*
(“but it is wrong to say this”). I take *τοῦτο* (“this”) to refer
to the consequence. Even so, he might be objecting only to the
propriety of **saying** it.

His reason for objecting settles that doubt. To “truth was not always
in God” he answers *ἦν ἀεὶ ἐν αὐτῷ ἡ ἀλήθεια* (“truth was always in him”).
“Him” refers to the Father, so Athanasius denies the very absence
of truth he has just described. The relative clause that follows
explains why he thought the two absences went together. He identifies
the truth always present in the Father with the Son. On that
understanding, any interval in which the Father existed without the
Son would be an interval in which God lacked truth.

An index of speakers would quite properly list “truth was not always
in God” under Athanasius. If we took that entry for assent, we
would have him contradicting himself in the next breath. To see
what the index misses, we can follow two claims through the
[parallel readings](../../tests/test_warrant_quotations.py) of `arians-1`,
**P** about the Son’s prior absence and **Q** about an interval
without truth in God. Brackets give character positions within each section.

On Athanasius’s testimony in §11 [734:782] I credit his opponents
with affirming P. In §20 he quotes P as a condition [1105:1140]
and presses Q upon them [1143:1173]. He can put that difficulty to
them without accepting either claim. Nor does identifying the
opponents as the source of the quotation tell us whether they
affirmed P. For that we needed the report in §11.

For Athanasius’s denial of Q we need the reply [1175:1249]. That
excerpt ends at “truth was always in him”, just short of the
identification that explains why Q follows for Athanasius.
We might reason backwards from his rejection of the consequence
to a rejection of the condition. I record no separate denial of P
on the strength of that inference.

If the opponents conceded both points, Athanasius could still
reply exactly as he does. On that reading we would record their
affirmation of Q alongside his denial. A report that they **wrote**
Q, like the one we have for P, would favour this reading. His
refusal tells us where he stands, but leaves us without their answer.

We have taken the refusal to be Athanasius’s own because nothing
marks a change of speaker at the start of the reply. We can see what
depends on that judgment by keeping the conditional in Athanasius’s
voice and giving just the reply to his opponents. They would then
deny Q and Athanasius would have no recorded answer.

With the names erased, both versions of the reply give one denial
at precisely the same place. No reader of that record alone can
recover two different answers to “Did the opponents deny Q?”
As in the [attribution problem at Nicaea](../research/attribution.md),
what we need to keep depends on [what the reader may ask](../research/theory.md#how-much-must-accompany-the-conclusions).
For these two assignments alone, one yes-or-no answer (one bit)
identifies who replies. To avoid the index’s false contradiction
we also need to know what the speaker is doing. Casaubon’s
[trace](../../casaubon/provenance.py) preserves the editor’s judgment
about each act alongside the speaker and the passage.

## Where does the catalog cut?

The need to distinguish quotation from assent arises again when
we look for the words about the Son in Arius’s letter and the
creed of Nicaea. Of our two claims, only P has a counterpart in
these catalog excerpts. Neither contains the whole phrase we
found twice in Athanasius.

In [arius-before](../../sources/catalog.json#L18-L31), Arius to Eusebius
of Nicomedia §4, opening clause
([Urkunde 1, Theodoret column](https://www.fourthcentury.com/urkunde-1/)),
*πρὶν γεννηθῇ* leads into a list of alternatives before the final
*οὐκ ἦν*. The [case notes](../../sources/01-nicaea/README.md) place
the end of Arius’s report of his opponent’s teaching earlier in
the letter. On that reading Arius now speaks for himself.
Taking the first alternative, begetting, gives `Arius` the direct
affirmation `priorabsence(word)`. The claim already includes the absence.

The bishops at Nicaea repeat the claim in [nicaea-before](../../sources/catalog.json#L65-L77),
the second proposition reported in the closing anathemas
([Urkunde 24, Greek after Dossetti](https://www.fourthcentury.com/urkunde-24/)).
The excerpt gives only *πρὶν γεννηθῆναι οὐκ ἦν*. We need the catalog
note to know that the bishops condemn what they quote. The `!` in
`!priorabsence(word)` records their direct denial under `325`,
Closing anathemas §2.

Asked whether the Son was absent before he was begotten, the
[case 01 fragments](../../sources/01-nicaea/case.json) therefore answer
`SUPPORTED` for `Arius` and `OPPOSED` for `325`. The
[Nicaea study](../studies/01-nicaea.md) asks what “before” means.
Even reading both negatives in §20 as concessions leaves these answers
fixed. The oration’s reader key `arians-1` supplies no case document,
and the question concerns P alone.

To see how little the quotation alone tells us about the bishops,
we can imagine a reader who first reports P and then denies it.
She begins with no documents or commitments. After her report
the question of whether she accepts P remains
`OPEN` because [reporting leaves her commitments unchanged](../../agda/Conversation.agda#L32).
Her denial makes the answer `OPPOSED`, just as it would if she had
skipped the report.

The dialogue cannot tell us whether the opponents conceded Q.
Of the two negative clauses in §20, only the first
repeats what Athanasius says his opponents wrote. The “if”,
the immediate refusal, and his identification of the Son with truth
all favour hearing Athanasius himself draw the consequence and
reject it. We have his reason for taking that step, but no record
here of their answer to it.

## The two windows

From the repository root, the first search gives identical excerpts at
§11 [756:782] and §20 [1114:1140]. The second restores the governing
verb in §11 and the condition and reply in §20. Both searches finish
with two hits across the thirteen local editions. The offsets count
characters in the reading text from zero, excluding the end.

```sh
python3.12 -B -m casaubon.patristics --concordance 'οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ' --width 26 --limit 3
python3.12 -B -m casaubon.patristics --concordance 'οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ' --width 180 --limit 3
python3.12 -B -m casaubon.patristics arians-1 11
python3.12 -B -m casaubon.patristics arians-1 20
python3.12 -B -m casaubon run 01
python3.12 -B -m unittest tests.test_warrant_quotations
```

The oration excerpts follow William Bright (1884), I §§11 and 20,
[Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
Wording is unchanged, with line breaks joined and surrounding punctuation
omitted. English renderings are my tentative local glosses. Only local
files were consulted, including the two catalog transcriptions. I did
not consult the linked external editions, the work cited in the margin,
or the variant Greek column. The comparison establishes no borrowing.
