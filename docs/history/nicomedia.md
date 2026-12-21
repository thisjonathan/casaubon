# Who speaks to Nicomedia in *De decretis*?

Who ordered the exile of Eusebius and Theognius? Near the end of the
letter to Nicomedia, in [Greek 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L346-L353),
the speaker says “ἐκέλευσα ὡς πορρωτάτω ἐξορισθῆναι” (*I ordered them
to be banished as far away as possible*). Both XML headers give
*Athanasius of Alexandria* under *De decretis Nicaenae synodi (Chapters 41 and 42)*.
If that attribution governed the first person here, Athanasius would
be telling the church that he had sent the two men into exile. Yet the
letter names Constantine as its sender. We can follow his voice from
the salutation to the point where he turns from what he has ordered
to what he expects of his readers.

## Who hears the order?

The first names in [Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
belong to the men against whom the letter is directed. The rubric reads
“Κατὰ Εὐσεβίου καὶ Θεογνίου” (*against Eusebius and Theognius*).
Only in the next paragraph do we learn who writes to whom.
“Κωνσταντῖνος Σεβαστὸς” gives the sender and
“τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων” (*to the catholic church of the Nicomedians*)
the recipient. Although [Latin 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
opens instead with a manuscript reference, “cod. Paris. Lat. 1682”,
the translation preserves the same address in
“Constantinus Augustus catholicae ecclesiae Nicomedensium”. In both
openings it is to this church that Constantine goes on to speak of
Father and Son, the starting point for [the study of the Father’s will](../studies/07-wills.md#whose-will-at-nicomedia).

The church comes back into view just as Constantine finishes recounting
the fate of the two men. Both files contain 1.1–1.17, but a reader
looking for the order in Latin 1.17 would arrive a sentence too late.
In [Latin 1.16](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L262-L270)
“raptos enim eos iussi” continues with “longissime exterminari”
(*for I ordered them seized and banished as far away as possible*).
With “Nunc vestrum est” (*now it is for you*) in 1.17, Constantine
turns responsibility back to the church. Greek 1.17 brings the order
and the appeal together and closes with “ἀγαπητοὶ ἀδελφοί”
(*beloved brothers*). The section break falls on opposite sides of
the order. In both languages the turn from *I* to *you* brings us
back to the pair named in the salutation, Constantine and the church
of Nicomedia.

## Which two letters?

Where the Greek takes leave of the congregation, the Latin presents
a further difficulty. [Latin 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
continues after “fratres dilectissimi” (*dearest brothers*). In the
same paragraph “Haec exemplaria duarum epistolarum” (*these copies of two letters*)
introduces a report of dispatch to “papae Vigilio” (*to Pope Vigilius*)
and of translation “de Graeco in Latino” (*from Greek into Latin*).
I read this as a notice about transmission. Constantine has already
taken leave of the church when the subject shifts to the copies,
and it is as their recipient that Vigilius enters the account.
The German date gloss below the notice belongs to a footnote.

It is tempting to identify the two letters by the two addresses in
the Greek file. Only Greek continues through 2.1–2.3, and the fate
of the same two men provides the occasion for a warning. In [2.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378)
the address reads “Νικητὴς Κωνσταντῖνος Σεβαστὸς Θεοδότῳ” (*Victor Constantine Augustus
to Theodotus*). What happened to Eusebius and Theognius now offers a
lesson for one man, “σὲ μαθεῖν” (*for you to learn*).

How much turns on the farewell? [Greek 2.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L387-L401)
ends “ἀδελφὲ ἀγαπητέ” (*beloved brother*), though the apparatus records
a plural, “ἀδελφοὶ ἀγαπητοί A 1”. With the plural we would hear an
echo of the farewell to Nicomedia. We would still have to account for
the name of Theodotus and the singular pronoun in 2.1, both of which
weigh against a continuous address to the congregation.

We can therefore distinguish two audiences in the Greek more readily
than we can identify the pair of letters mentioned in the Latin.
The notice counts letters without naming their recipients.
Neither body numbers its chapters 41 and 42, and the division numbers
are local to each file. To match the letters on the strength of the
identical title would be to supply the Latin translation with a warning
to Theodotus for which it gives us no text.

## What agreement?

The change of audience helps explain why Constantine invokes
“τῆς συνόδου ὁμογνώμονα συμφωνίαν” (*the council’s unanimous agreement*)
in Greek 2.1. He wants Theodotus to learn from the failure of Eusebius
and Theognius. Just when agreement should have moved them to mend
their ways, they persisted in their error. One could read the appeal
as an endorsement of the whole profession. Its force as a warning,
however, depends on what the two men did after the council agreed,
and the clause leaves the content of that agreement unstated.

Does the Son share the Father’s essence? To see what the stronger
reading would supply, we can trace the answer in Casaubon. The
[Nicene mapping](../../sources/01-nicaea/case.json) grants
`sameessence(word,father)` directly from `325`, Profession §1.
The keys for the Greek edition and the Latin translation let us read
the letters, but neither is a case document that supplies premises.
With no grants the question is OPEN in this fragment, since neither
the claim nor its denial follows. Importing the Nicene premise would
settle the question by editorial choice. Even then, a predicate about
the essence shared by Father and Son cannot say who endorsed a council.

## Reading the witnesses offline

From the repository root, the first two commands show the addresses.
The next three place the order beside the appeal to the church and
include the Latin notice. The last two Greek selections give the
warning and farewell to Theodotus. The linked XML preserves the notes
omitted by the reader, including the plural variant. The final command
shows the source of the grant in the Nicene profession.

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
