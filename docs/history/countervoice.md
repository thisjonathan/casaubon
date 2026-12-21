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
asks what “before” means. Here the limit comes earlier. The
[dialogue’s report](../../agda/Conversation.agda#L32) leaves commitments
unchanged. It cannot distinguish a written statement from a consequence
pressed on its supposed author. Even reading both negatives as concessions
would leave these answers fixed. The reader key `arians-1` supplies no
case document, and the question says nothing about truth in God.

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
