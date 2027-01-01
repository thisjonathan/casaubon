# Who speaks to Nicomedia in *De decretis*?

“ἐκέλευσα ὡς πορρωτάτω ἐξορισθῆναι” (*I ordered them
to be banished as far away as possible*). Who is the *I* in
[Greek 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L346-L353)?
The verb *ἐκέλευσα* gives us the first person singular. The headers
of the Greek edition and the Latin translation supply a name,
*Athanasius of Alexandria*, but they identify the author of
*De decretis Nicaenae synodi (Chapters 41 and 42)*. Before we credit
Athanasius with ordering the exile, we need to follow the closing
quotation mark at the end of the paragraph back to the start of
the letter.

## Who hears the order?

The first two names in [Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
belong to the heading, “Κατὰ Εὐσεβίου καὶ Θεογνίου” (*against Eusebius and Theognius*).
The quotation begins **after** those names. Its first words give
the sender, “Κωνσταντῖνος Σεβαστὸς” (*Constantine Augustus*), and
the next give the address, “τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων” (*to the catholic church of the Nicomedians*).

Where the Greek gives the heading, [Latin 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
gives a manuscript reference, “cod. Paris. Lat. 1682”. The greeting
that follows still pairs the same sender and congregation,
“Constantinus Augustus catholicae ecclesiae Nicomedensium”.
Both openings place Constantine’s words about Father and Son
in a letter to this church, the starting point for
[the study of the Father’s will](../studies/07-wills.md#whose-will-at-nicomedia).

Near the close of the letter the Latin translation gives us *iussi*
(*I ordered*) twice. The first order, in 1.15, concerns the transfer
of some Alexandrians. By the time Constantine reports the order of exile
in [Latin 1.16](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L262-L270),
his accusation has shifted to the bishops who sheltered them.

Constantine distinguishes *isti boni et benigni episcopi*
(*these good and kindly bishops*) from *illos* (*those men*) whom
they received. But the bishops, he says, shared in the Alexandrians’
wrongdoing. When he announces his decision about *istos ingratos*
(*these ungrateful men*), I take *these* to point back to the bishops.
In the next sentence “raptos enim eos iussi” continues with “longissime exterminari”
(*for I ordered them seized and banished as far away as possible*).
The pronoun *eos* (*them*) thus takes us back to Eusebius and
Theognius, the pair named in the Greek heading.

Both texts run from 1.1 to 1.17, but by Latin 1.17 Constantine
has already turned to the congregation with “Nunc vestrum est”
(*now it is for you*). Greek 1.17 keeps the order and the appeal
together. The quotation that began with Constantine’s greeting
to the church closes only after “ἀγαπητοὶ ἀδελφοί” (*beloved brothers*).
The church hears from Constantine what he has ordered and what
now falls to its members.

## Which two letters?

The paragraph in [Latin 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
continues beyond “fratres dilectissimi”
(*dearest brothers*). The words “Haec exemplaria duarum epistolarum” (*these copies of two letters*)
introduce a report that the copies were sent “papae Vigilio” (*to Pope Vigilius*)
and translated “de Graeco in Latino” (*from Greek into Latin*).
By now Constantine has taken leave of the church. Vigilius figures
as the recipient of copies, so I read these lines as a notice about
how the letters reached him. The German date gloss below belongs to a footnote.

A second greeting in the Greek suggests which two letters the
notice might mean. Only the Greek continues through 2.1–2.3.
In [2.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378)
the same sender writes to a new audience.
“Νικητὴς Κωνσταντῖνος Σεβαστὸς Θεοδότῳ” (*Victor Constantine Augustus
to Theodotus*) introduces a warning about the fate of Eusebius and
Theognius. The *you* in “σὲ μαθεῖν” (*for you to learn*) is singular.

[Greek 2.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L387-L401)
ends “ἀδελφὲ ἀγαπητέ” (*beloved brother*), though the editors record
a plural, “ἀδελφοὶ ἀγαπητοί A 1”. The plural would echo the
farewell to Nicomedia, but a continuous address to the congregation
would still leave both the name of Theodotus and the singular
pronoun in 2.1 unexplained.

The Latin notice counts the letters without naming their original
recipients. The shared title offers little help because neither file
numbers its sections 41 and 42 to match the chapters it names.
The Latin file gives us no text of the warning to Theodotus.
We can identify two Greek audiences with more confidence than
we can say which letters reached Vigilius.

## What agreement?

What was Theodotus to learn from the two men’s fate? In Greek 2.1
Constantine invokes “τῆς συνόδου ὁμογνώμονα συμφωνίαν” (*the council’s unanimous agreement*).
We might hear him endorsing the whole profession of faith adopted
at Nicaea. Yet his warning turns on **when** the men persisted in
their error. Once the council had agreed, they had every reason to
mend their ways. Constantine can make that point without saying
what the council agreed upon.

Does the Son share the Father’s essence? To see what the stronger
reading would add, we can trace the answer in Casaubon. The Greek
and Latin editions have keys in the offline reader, but neither
appears among the documents that supply premises. With no premises
the question is OPEN in this fragment because the rules establish
neither the claim nor its denial.

The [Nicene mapping](../../sources/01-nicaea/case.json)
records the claim directly as `sameessence(word,father)` under
`325`, Profession §1. Adding the profession therefore settles the
question in the affirmative. To count that answer as Constantine’s
own would assume the very endorsement we set out to examine.
Where the letter to Nicomedia gives us Constantine’s *I* for the
order of exile, the warning to Theodotus gives us no such declaration
about the Son’s essence.

## Reading the witnesses offline

From the repository root the first two commands show the addresses.
The next three recover the order, the appeal and the Latin notice.
The last two Greek selections give the warning and farewell to
Theodotus. The reader omits the notes, including the plural variant
in the linked XML. The final command traces the claim to the Nicene
profession.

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

Both headers cite Loeschke and Heinemann, *Gelasius Kirchengeschichte*
(1918). Short excerpts from Open Greek and Latin’s First1KGreek
[Greek edition and Latin translation](https://github.com/OpenGreekAndLatin/First1KGreek/tree/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003)
follow the [local editions and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
I consulted only the local files, leaving the transcription uncorrected
and adding my own tentative English glosses.
