# Did the opponents also say that God once lacked truth?

In *Against the Arians* [I §20](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L931-L936)
Athanasius uses *οὐκ ἦν* twice in a single sentence. He begins with
a claim about the Son of God, *οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ* (“the Son was not
before he was begotten”). When the verb recurs, its subject is truth,
*οὐκ ἦν ἀεὶ ἐν τῷ Θεῷ ἡ ἀλήθεια* (“truth was not always in God”).
How far does the opponent’s voice carry?

Bright’s edition puts *Εἰ γὰρ* (“for if”) just outside the opening
quotation mark and closes the quotation after “begotten”. Even
without the marks, the “if” makes the Son’s absence the condition
and the absence of truth the consequence. The grammar alone cannot
tell us whether the opponents conceded both points.

Athanasius quotes the same words about the Son earlier in the
oration. There we can hear the difference between an answer he
presses his opponents to give and one he says they gave in writing.

## What does he say they wrote?

In [I §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L518-L525)
Bright puts quotation marks around both answers. To tell them
apart we need the words that introduce each one. Where *ἀνάγκη*
(“it is necessary”) governs *λέγειν* (“to say”), Athanasius argues
that his opponents must admit a time before the Word, his name for
the Son. A few lines later he introduces the clause about the Son’s
absence before begetting with *γράφοντες εἰρήκατε* (“you said in writing”).
Here Athanasius claims to report their own words.

Across the page break Athanasius adds *ταὐτόν ἐστι λέγειν ὑμᾶς*
(“it amounts to your saying the same thing”). He takes their words
to mean “there once was when he was not.” What he supplies here
is the equivalence. We can accept his report of what they wrote
and still dispute whether “before” commits them to a time without
the Son.

The plural “you” takes us only so far. The XML preserves a marginal
note beside the report (“De Syn. 17.”) that the reading text omits.
Neither verb nor note identifies a verbatim extract from Arius’s letter.

## Who refuses the consequence?

In §20 no such report introduces the words about truth. As soon
as the sentence ends, Athanasius objects, *Ἀλλὰ τοῦτο λέγειν οὐ θέμις*
(“but it is wrong to say this”). I take *τοῦτο* (“this”) to refer
to the consequence. Even so, he might be objecting only to the
propriety of **saying** it.

What warrants a denial is the reason he gives. To “truth was not always
in God” he answers *ἦν ἀεὶ ἐν αὐτῷ ἡ ἀλήθεια* (“truth was always in him”).
“Him” refers to the Father. The relative clause that follows explains
the change of subject in the conditional, for Athanasius identifies
the truth always present in the Father with the Son. If the Son was
ever absent, then for that interval God lacked truth.

An index of speakers would quite properly list “truth was not always
in God” under Athanasius. Treat that entry as assent and we have
him contradicting himself in the next breath. To see what the index
misses, we can follow two claims through the
[parallel readings](../../tests/test_warrant_quotations.py) of `arians-1`,
**P** about the Son’s prior absence and **Q** about an interval
without truth in God. Brackets give character positions within each section.

On Athanasius’s testimony in §11 [734:782] I credit his opponents
with affirming P. In §20 he quotes P as a condition [1105:1140]
and presses Q upon them [1143:1173]. Neither act adds a commitment.
Even if we give the quoted words to the opponents, without §11
we lose the evidence here that they affirmed P. Likewise, without
the reply [1175:1249] we lose Athanasius’s denial of Q. That
excerpt ends at “truth was always in him”, just short of the
identification that explains why Q follows for Athanasius.
I record no separate denial of P by reasoning backwards.

If the opponents conceded both points, Athanasius could still
reply exactly as he does. On that reading we would record their
affirmation of Q alongside his denial. A report that they **wrote**
Q, like the one we have for P, would favour this reading. His
refusal tells us where he stands, but leaves us without their answer.

Suppose instead we give the opponents just the reply. They would
then deny Q and Athanasius would have no recorded answer. Nothing
marks a change of speaker there. The switch tests what even a full
citation can lose.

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

Only P has a counterpart in the two catalog excerpts compared here.
Neither contains the whole phrase we found twice in Athanasius.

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

Suppose an invented reader starts with no documents or commitments
and reports P. Asked whether she accepts it, the dialogue answers
`OPEN` because [reporting leaves her commitments unchanged](../../agda/Conversation.agda#L32).
If she then denies P, the answer becomes `OPPOSED`, just as it would
if she had skipped the report. The dialogue cannot tell us whether
anyone conceded Q. In §20 the “if” and the immediate refusal favour
hearing Athanasius himself draw the consequence and reject it.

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
not consult the linked external editions, the work cited in the margin
or the variant Greek column. The comparison establishes no borrowing.
