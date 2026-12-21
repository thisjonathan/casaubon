# Who speaks to Nicomedia in *De decretis*?

Who claims to have ordered the exile of Eusebius and Theognius?
Near the end of the letter to Nicomedia, in [Greek 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L346-L353),
the speaker says “ἐκέλευσα ὡς πορρωτάτω ἐξορισθῆναι” (*I ordered them
to be banished as far away as possible*). Both XML headers name
*Athanasius of Alexandria* as the author of
*De decretis Nicaenae synodi (Chapters 41 and 42)*. If we took our
cue from the headers alone, we would hear Athanasius telling the
church that he had ordered the two men into exile. The letter names
Constantine as its sender, and we can still recognize his voice
near the close by the way he turns from what he has ordered to
what he asks of the church.

## Who hears the order?

The first two names in [Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L115-L121)
belong to neither sender nor recipient. They appear in the rubric
“Κατὰ Εὐσεβίου καὶ Θεογνίου” (*against Eusebius and Theognius*).
In the next paragraph the salutation names the
sender, “Κωνσταντῖνος Σεβαστὸς”, and then the recipient,
“τῇ καθολικῇ ἐκκλησίᾳ Νικομηδέων” (*to the catholic church of the Nicomedians*).

Although [Latin 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L112-L118)
opens instead with a manuscript reference, “cod. Paris. Lat. 1682”,
the translation preserves the same address.
“Constantinus Augustus catholicae ecclesiae Nicomedensium” again
pairs Constantine with the church to which he goes on to speak of
Father and Son. Both openings provide the starting point for
[the study of the Father’s will](../studies/07-wills.md#whose-will-at-nicomedia).

The church comes back into view just as Constantine finishes
recounting the fate of the two men. Although both files contain
1.1–1.17, a reader looking for the order in Latin 1.17 would
arrive a sentence too late. The order comes at the end of
[Latin 1.16](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L262-L270),
where “raptos enim eos iussi” continues with “longissime exterminari”
(*for I ordered them seized and banished as far away as possible*).
By opening 1.17 with “Nunc vestrum est” (*now it is for you*),
the Latin marks the turn to the church with a section break.

The Greek break comes earlier. Greek 1.17 begins with the order,
continues with the appeal and closes with
“ἀγαπητοὶ ἀδελφοί” (*beloved brothers*). In either language the turn
from *I* to *you* recalls the two parties named in the salutation.
We hear Constantine telling the Nicomedians what he has done and
what now falls to them.

## Which two letters?

The farewell to the congregation ends the Greek letter. In
[Latin 1.17](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L269-L281)
the paragraph continues beyond “fratres dilectissimi”
(*dearest brothers*). The words “Haec exemplaria duarum epistolarum” (*these copies of two letters*)
introduce a report that the copies were sent “papae Vigilio” (*to Pope Vigilius*)
and translated “de Graeco in Latino” (*from Greek into Latin*).
I read this as a notice about transmission. Constantine has already
taken leave of the church, and Vigilius figures here as the recipient
of the copies. The German date gloss below the notice belongs to a
footnote.

The two addresses in the Greek file offer a tempting way to identify
the two letters. Greek alone continues through 2.1–2.3, where the
fate of the same two men becomes the occasion for a warning. In [2.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L368-L378)
the salutation reads “Νικητὴς Κωνσταντῖνος Σεβαστὸς Θεοδότῳ” (*Victor Constantine Augustus
to Theodotus*). The singular pronoun in “σὲ μαθεῖν” (*for you to learn*)
confirms that Constantine addresses one man.

How much turns on the farewell? [Greek 2.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L387-L401)
ends “ἀδελφὲ ἀγαπητέ” (*beloved brother*), though the apparatus records
a plural, “ἀδελφοὶ ἀγαπητοί A 1”. The plural would echo the
farewell to Nicomedia, but a continuous address to the congregation
would still leave both the name of Theodotus and the singular
pronoun in 2.1 unexplained.

We can distinguish the two Greek audiences with more confidence
than we can identify the two letters in the Latin notice. The notice
counts the letters without naming their recipients, and the common
title offers little help. Each file numbers its own divisions, and
neither follows the chapter numbering of the title, 41 and 42.
Matching the letters by title alone would supply the Latin translation
with a warning to Theodotus for which it gives us no text.

## What agreement?

What was Theodotus to learn from the fate of Eusebius and Theognius?
In Greek 2.1 Constantine invokes
“τῆς συνόδου ὁμογνώμονα συμφωνίαν” (*the council’s unanimous agreement*)
at the very point where he says the two men ought to have mended
their ways. Instead they persisted in their error. One could read
Constantine’s appeal to the council as an endorsement of the whole
profession. The warning to Theodotus, however, draws its force from
what the two men did after the council agreed. The clause leaves
unsaid what the council agreed upon.

Does the Son share the Father’s essence? To see what an appeal to
the whole profession would add, we can trace the answer in Casaubon.
The keys for the Greek edition and the Latin translation let us read
the letters, but neither identifies a case document that supplies
premises. With no grants the question is OPEN in this fragment
because neither the claim nor its denial follows.

The [Nicene mapping](../../sources/01-nicaea/case.json)
grants `sameessence(word,father)` directly from `325`, Profession §1.
To import that premise would be to settle the question by editorial
choice.

The salutation lets us say who speaks when the letter reports the
order of exile. We cannot work backwards from a claim about the
essence shared by Father and Son to say who endorsed the council.

## Reading the witnesses offline

Run these commands from the repository root. The first two show
the addresses, while the next three place the order beside the
appeal to the church and include the Latin notice. The last two
Greek selections give the warning and farewell to Theodotus. For
the plural variant and other notes omitted by the reader, see the
linked XML. The final command traces the grant to the Nicene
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
