# Who speaks to Nicomedia in *De decretis*?

Who ordered the exile? In [Greek 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L346-L353)
the speaker says “ἐκέλευσα ὡς πορρωτάτω ἐξορισθῆναι” (*I ordered them
to be banished as far away as possible*). Both XML headers give
*Athanasius of Alexandria* under *De decretis Nicaenae synodi (Chapters 41 and 42)*.
Assigning that first person to the author in the header would make
Athanasius issue the order. The letter names Constantine.

## Who hears the order?

[Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
begins with “Κατὰ Εὐσεβίου καὶ Θεογνίου” (*against Eusebius and Theognius*).
That rubric gives the targets. The next paragraph names the sender
“Κωνσταντῖνος Σεβαστὸς” and the recipient “τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων”
(*to the catholic church of the Nicomedians*).
[Latin 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
opens instead with a manuscript reference, “cod. Paris. Lat. 1682”, then
“Constantinus Augustus catholicae ecclesiae Nicomedensium”. The translation
preserves the same address. Both openings go on to speak of Father and Son,
the starting point for [the study of the Father’s will](../studies/07-wills.md#whose-will-at-nicomedia).

Both files contain 1.1–1.17, yet the section break falls on opposite
sides of the order. In [Latin 1.16](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L262-L270)
Constantine’s “raptos enim eos iussi” continues with “longissime exterminari”
(*for I ordered them seized and banished as far away as possible*).
By 1.17 “Nunc vestrum est” (*now it is for you*) turns responsibility
back to the church. Greek 1.17 contains both moves and closes with
“ἀγαπητοὶ ἀδελφοί” (*beloved brothers*).

## Which two letters?

[Latin 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
continues after “fratres dilectissimi” (*dearest brothers*). In the same
paragraph “Haec exemplaria duarum epistolarum” (*these copies of two letters*)
introduces a report of dispatch to “papae Vigilio” (*to Pope Vigilius*)
and of translation “de Graeco in Latino” (*from Greek into Latin*).
I read this as a notice about transmission. Vigilius is the recipient
in that report. Constantine has already taken leave of his audience.
The German date gloss below belongs to a footnote.

The tempting identification is with the two addresses in the Greek file.
Only Greek continues through 2.1–2.3. In [2.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378)
“Νικητὴς Κωνσταντῖνος Σεβαστὸς Θεοδότῳ” (*Victor Constantine Augustus
to Theodotus*) introduces a warning. What happened to Eusebius and
Theognius now offers a lesson for one man, “σὲ μαθεῖν” (*for you to learn*).
[Greek 2.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L387-L401)
ends “ἀδελφὲ ἀγαπητέ” (*beloved brother*). The apparatus records a
plural, “ἀδελφοὶ ἀγαπητοί A 1”. Even with that farewell, the named
recipient and singular pronoun in 2.1 still weigh against a continuous
address to the congregation.

The Latin notice counts letters without naming their recipients.
Joining the files on their identical title would give the Latin translation
a warning to Theodotus for which it supplies no text. The division numbers
are local to each file. Neither body numbers its chapters 41 and 42.

## What agreement?

In Greek 2.1 Constantine invokes “τῆς συνόδου ὁμογνώμονα συμφωνίαν”
(*the council’s unanimous agreement*). One could take this appeal as
endorsement of the whole profession. In the warning, however, agreement
measures the failure of the two men to mend their ways. The clause leaves
the content of the agreement unstated. Does the Son share the Father’s
essence? The [Nicene mapping](../../sources/01-nicaea/case.json) grants
`sameessence(word,father)` directly from `325`, Profession §1. Importing
that premise would answer the question by editorial choice. With no
grants the question is OPEN in this fragment. Neither reader key is a
case document, and the predicate cannot say who endorsed a council.

## Reading the witnesses offline

From the repository root the reader shows the paragraphs, including
the Latin notice. The linked XML also shows the notes omitted by the reader.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.1
python3.12 -B -m casaubon.patristics decrees-grc 1.17
python3.12 -B -m casaubon.patristics decrees-lat 1.16
python3.12 -B -m casaubon.patristics decrees-lat 1.17
python3.12 -B -m casaubon.patristics decrees-grc 2.1
python3.12 -B -m casaubon.patristics decrees-grc 2.3
python3.12 -B -m casaubon source 325 'sameessence(word,father)'
```

The headers cite Loeschke and Heinemann, *Gelasius Kirchengeschichte*
(1918). Short excerpts from Open Greek and Latin’s First1KGreek
[Greek edition and Latin translation](https://github.com/OpenGreekAndLatin/First1KGreek/tree/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003)
follow the [local editions and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
I excerpted without correcting the transcription and added my own
tentative English glosses. I consulted only the local files.
