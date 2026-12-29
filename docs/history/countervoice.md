# Did the opponents also say that God once lacked truth?

Twice in *Against the Arians* I the same words appear inside quotation
marks, *οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ* (“the Son was not before he was
begotten”). The second time, another negative immediately follows.
How far does the opponent’s voice carry?

In [I §20](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L931-L936)
*Εἰ γὰρ* (“for if”) stands outside the opening mark. The quotation
closes at the end of the clause about the Son. Then comes
*οὐκ ἦν ἀεὶ ἐν τῷ Θεῷ ἡ ἀλήθεια* (“truth was not always in God”).
Athanasius immediately replies *Ἀλλὰ τοῦτο λέγειν οὐ θέμις*
(“but it is wrong to say this”). He goes on to identify the truth
always in the Father with the Son. On that identification, any interval
without the Son would also be an interval without truth.

One could hear the two negatives as a pair of concessions by the
opponents. Even without the edition’s quotation marks, the “if” and
the immediate refusal favour a different reading. Athanasius supplies
the second clause as the consequence he finds intolerable. The passage
gives us no opponent admitting it.

## What does he say they wrote?

In [I §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L518-L525)
*γράφοντες εἰρήκατε* (“you said in writing”) assigns the clause about
the Son to plural addressees. Across the page break,
*ταὐτόν ἐστι λέγειν ὑμᾶς* (“it amounts to your saying the same thing”)
introduces Athanasius’s comparison with the formula “there once was
when he was not.” A few lines before the report, *ἀνάγκη* (“it is
necessary”) governs *λέγειν* (“to say”). He presses them to admit
a time before the Word. The printed marks enclose even that forced
answer. They cannot by themselves tell us what anyone wrote.

The XML puts “De Syn. 17.” in a marginal note beside the written
report. The reader omits that editorial reference. Neither the plural
verb nor the note identifies the addressees’ words as a verbatim extract
from the letter below.

## Who refuses the consequence?

Suppose an editor indexed every occurrence of “truth was not always
in God” under the name of the person speaking. On my reading the index
would quite properly send us to Athanasius. Yet if we treated that
entry as assent, we would have him affirming what he denies in the
next breath. Keeping the speaker’s name solves only half the problem.

The [parallel readings](../../tests/test_warrant_quotations.py) distinguish
two propositions, **P** about the Son’s prior absence and **Q** about
the interval without truth. In the reading text of `arians-1`, I credit
the addressees with affirming P on the strength of the written report
in §11 [734:782]. That attribution goes only as far as Athanasius’s
testimony. In §20 [1105:1140] he quotes P under a condition and at
[1143:1173] presses Q upon them. Neither move supplies anyone with
a fresh commitment. Even if we assign the quoted words to the
opponents, dropping §11 leaves us without their affirmation of P
in these windows.

The decisive editorial step is to take *τοῦτο* (“this”) in §20
[1175:1249] to pick up Q and to hear Athanasius himself refusing it.
The prohibition alone might concern what it is proper to **say**.
What warrants recording a denial is the reason he gives immediately
afterwards, *ἦν ἀεὶ ἐν αὐτῷ ἡ ἀλήθεια* (“truth was always in him”).
Remove the reply and the conditional by itself supplies no such denial.
Nor do I infer a separate denial of P by reversing the argument.

Two changes bring out what this reading costs. If the opponents
concede Q as well as P, we gain an affirmation of Q alongside
Athanasius’s denial. A report that they **wrote** the second clause,
comparable to the one in §11, would favour that reading. An editor
who instead gave just the reply to the opponents would make them
deny Q while leaving Athanasius without a recorded answer to it.
This last switch is a control. There is no corresponding change of
speaker marked before the reply.

Why can a citation fail even when it preserves the whole rebuttal?
As in the [attribution problem at Nicaea](../research/attribution.md),
the answer depends on [what the reader may ask](../research/theory.md#how-much-must-accompany-the-conclusions).
Erase the names on the two versions of the reply and each gives
one denial at precisely the same location. No function of that record
can recover two different answers to “Did the opponents deny Q?”
For these two assignments alone one bit suffices to identify who
replies. But even with that question settled we still need to
distinguish pressing a consequence from accepting it. The
[trace](../../casaubon/provenance.py) keeps each act with its speaker
and locator. It takes those judgments from the editor. Only P has
a counterpart in the following comparison.

## Where does the catalog cut?

* [arius-before](../../sources/catalog.json#L18-L31), Arius to Eusebius
  of Nicomedia §4, opening clause ([Urkunde 1, Theodoret column](https://www.fourthcentury.com/urkunde-1/)),
  has *πρὶν γεννηθῇ* followed by alternatives before the final *οὐκ ἦν*.
  Here [Arius speaks for himself](../../sources/01-nicaea/README.md).
  Choosing the first alternative gives `Arius` the direct grant
  `priorabsence(word)`. The absence is already in the predicate.
* [nicaea-before](../../sources/catalog.json#L65-L77), closing anathemas,
  second reported proposition ([Urkunde 24, Greek after Dossetti](https://www.fourthcentury.com/urkunde-24/)),
  gives only *πρὶν γεννηθῆναι οὐκ ἦν*. The catalog note supplies the
  condemnation outside the excerpt. Hence the direct denial
  `!priorabsence(word)` for `325`, Closing anathemas §2.

Asked whether the Son was absent before generation, the
[case 01 fragments](../../sources/01-nicaea/case.json) answer
`SUPPORTED` for `Arius` and `OPPOSED` for `325`. Neither excerpt
matches the whole search string. The [Nicaea study](../studies/01-nicaea.md)
asks what “before” means. Here the limit comes earlier. Even reading
both negatives as concessions would leave these answers fixed. The
reader key `arians-1` supplies no case document, and the question says
nothing about truth in God.

We can check the distinction on a claim the dialogue does recognise.
Give an invented reader no documents and let her report P. Asked
whether she accepts P, the dialogue still answers `OPEN` because
[reporting leaves her commitments unchanged](../../agda/Conversation.agda#L32).
If she now denies P, the answer becomes `OPPOSED`, just as it would
if she had skipped the report. This checks how we count a report.
It cannot tell us whether Athanasius reports a concession in §20.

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
