# Who wills in the prayer about the cup?

In [Gregory of Nazianzus, Oration 30 §12](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1362-L1377)
the speaker who asks the Father to let the cup pass says “ὃ ἐγὼ θέλω”
(*what I will*). By the end of the sentence the grammatical subject
has changed. The possessive “τὸ σὸν” (*your*) belongs with the noun
in “ἰσχυέτω θέλημα” (*let the will prevail*). Although the same
person speaks throughout, it is the Father’s will that is to prevail.
Does the move from what *I* will to *your* will give us two wills
at odds in Christ?

## When the will acts

In the [letter to Nicomedia](nicomedia.md) a will can even name
the person who acts. The
salutations at [Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L117-L119)
and [Latin 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L114-L116)
give the voice to Constantine. Both files are catalogued under Athanasius,
*De decretis Nicaenae synodi* (Chapters 41 and 42). Constantine has just
[called the Son the Father’s will](../studies/07-wills.md#whose-will-at-nicomedia)
when he describes how the Son comes forth and remains in the Father.

In [Greek 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L141-L148)
“ἡ γὰρ βούλησις” (*for the will*) supplies the subject of
“πράττει τε καὶ διοικεῖ” (*both acts and governs*). The
[Latin translation, 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L125-L132)
keeps “Voluntas enim” (*for the will*) as subject of both verbs,
“et agit et administrat” (*both acts and governs*). The translation
helps us follow the subject across the intervening description of
the things that need care. On this reading the will can govern because
it names the Son. To ask how many faculties he exercises would already
change the part he plays in the sentence.

## Which saying is Gregory explaining?

Gregory [opens §12](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1289-L1294)
with the Son’s descent from heaven. In “ποιῇ τὸ θέλημα” (*he should
do the will*) the Son is the implied subject and the will is the
object. The contrast between his own will and that of the sender
poses a difficulty. If the Son came to do another’s will, could he
have a purpose of his own at variance with the Father’s?

Gregory considers how such language might sound in the mouth of
an ordinary human being. He expressly sets aside the man as conceived
in the Saviour. In “τὸ γὰρ ἐκείνου θέλειν” (*for his willing*) the
article makes an infinitive the subject of a judgment about opposition.
I take the pronoun to refer back to that man in the Saviour, whose
willing Gregory describes as wholly deified and in no way opposed
to God. Resistance is familiar from our own experience. That is what
makes the prayer about the cup such a telling comparison.

Within the prayer, *I* is the subject of the verb *will*, and *what*
its object. A reader might hear the wish to escape the cup as an
initial resistance overcome in the act of submission. A
[footnote in Mason’s edition](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1400-L1405)
speaks of how “it ceased to struggle” (line break replaced by a space).
The surrounding English is garbled in the transcription. Reading the
prayer as a struggle gives full weight to the request that the cup
pass, but it leaves us to
explain why Gregory immediately questions the likelihood that the
speaker would pit will against will. A difference between what one
asks to be spared and what one consents to undergo can make sense
of the petition without attributing resistance to the petitioner.

The [edition’s footnote on line 9](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1410-L1414)
identifies the saying now under discussion as John vi 38 and distinguishes
it from “the cry in the Garden.” Gregory himself gives a reason for
the return to the opening saying. It was the one who assumed humanity
who came down. In Gregory’s reformulation the Son speaks of
“τὸ κοινὸν ἐμοῦ τε καὶ σοῦ” (*what is common to me and you*).
The comparison with “μία θεότης” (*one Godhead*) carries the sense
of unity over to “βούλησις” (*will*). Here the Son shares with the
Father what at Nicomedia served to name the Son himself.

That difference matters even where the Greek noun coincides exactly.
Gregory’s unity concerns Father and Son. The later question about
natural wills concerns divinity and humanity in Christ. The recurrence
of the noun supplies neither a date for the controversy nor evidence
that one author drew on the other.

## What would resistance change?

The [local account of Constantinople III](../../sources/07-wills/README.md)
distinguishes two natural wills and says that the human follows the
divine. The [mapping for `681`](../../sources/07-wills/case.json#L16-L21)
accordingly records a count of two and a separate signed denial of
opposition. Suppose a reader B takes the prayer as evidence of actual
resistance and adds that judgment to the council fragment. The answer
to `opposition` changes from OPPOSED to BOTH because the reader’s
affirmation now stands alongside the denial. Casaubon cannot distinguish
a moment of resistance from a lasting conflict in this predicate.

One natural will remains OPPOSED because two exclude one on the same
count. One personal will stays OPEN, meaning that neither answer follows
in this fragment. The [Agda example of two choices](../../agda/README.md#must-two-wills-agree)
shows how agreement can vary at fixed counts. Our trial asks a different
question about the evidence for opposition. The example cannot tell us
whose voice we hear in the prayer.

## Reading offline

From the repository root the first four commands open the letter in
both languages. The last selection includes the prayer and Gregory’s reply.
The linked XML preserves the footnotes omitted by the reader.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.1
python3.12 -B -m casaubon.patristics decrees-grc 1.2
python3.12 -B -m casaubon.patristics decrees-lat 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.2
python3.12 -B -m casaubon.patristics oration-30 12
```

The hypothetical exchange starts with only `681` shared and no prior
readings or commitments. None of the three reader keys grants a premise.

```sh
python3.12 -B dialogue.py <<'END'
use 681
B ? opposition
B ? count(naturalwills,one)
B ? count(personalwills,one)
B + opposition
B ? opposition
B ? count(naturalwills,one)
B ? count(personalwills,one)
END
```

Short excerpts from Open Greek and Latin’s First1KGreek, Loeschke and
Heinemann, *Gelasius Kirchengeschichte* (1918),
[Greek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml),
and Arthur James Mason (1899), [Oration 30](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
follow the [local reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
I consulted the local transcriptions and case mapping only. Quoted
wording is unchanged. English glosses in italics are my tentative renderings.
