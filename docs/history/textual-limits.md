# What was divided in the letter to Nicomedia?

The last letter of a Greek participle makes a difference to what
Constantine denies. In [Greek 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155)
the fullness of things receives the command of the will. When the
sentence turns to division, does the participle describe the will
or could it describe the creation that received its command?
The [Latin translation, 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139)
seems to settle the question. The difficulty lies in deciding how
much independent support the Greek gives that answer.

The two files bear the title *De decretis Nicaenae synodi (Chapters
41 and 42)* under Athanasius of Alexandria. It is the salutation
“Κωνσταντῖνος Σεβαστὸς” in [Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L117-L119)
that identifies [Constantine as the sender addressing Nicomedia](nicomedia.md).
His letter reads “οὐχὶ δὲ μερισθεῖσαν” in 1.3. The clue to the
ending lies one section further on.

## A second occurrence?

Here is a diplomatic excerpt from [Greek 1.4, second note](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L157-L163).
The hyphen and line break belong to the XML transcription.

```text
μερισθεῖ-
σαν = divisam L] μερισθεῖσα HSS Athan. B
```

In this **normalized search copy** I remove only that hyphen and newline.

```text
μερισθεῖσαν = divisam L] μερισθεῖσα HSS Athan. B
```

Joining the parts recovers the exact form in 1.3. It also reveals why
counting two occurrences would mislead. The editors set the form
they print beside Latin *divisam* before the bracket and record a
different ending after it. The note belongs to 1.4 in the file, but
its comparison bears on 1.3. Filing the joined word as part of
Constantine’s next sentence would turn evidence about a choice of
reading into a second use by the speaker.

In the translation, “non autem divisam ex patris substantia voluntatem separavit”
means, in my tentative gloss, “but it did not separate off a will
divided from the Father’s substance.” Both *divisam* and *voluntatem*
are accusative. The final nu of *μερισθεῖσαν* likewise marks an
accusative. Yet as the [study of the command](../studies/07-wills.md#whose-command-does-creation-receive)
observes, the Greek has no corresponding second noun for will.
The apparatus explicitly invokes the Latin parallel at just this point.
We cannot count the agreement of the printed endings as two independent
votes without knowing how the editors arrived at their text.

Without the nu, *μερισθεῖσα* could agree with the nominative
*συμπλήρωσις* in “πραγμάτων συμπλήρωσις” (my tentative gloss,
“fullness of things”). On that reading the recipient itself could
be described as divided. The Latin makes the first construction
easier to follow, but agreement in case alone cannot settle the
second construction or supply missing Greek words.

## Which denial would a reader be granting?

Even on the accusative reading, the Latin denies an act of separation.
It does not say that union preserves Christ’s two natures without
division. Casaubon records [that latter exclusion](../../sources/05-chalcedon/README.md)
as `!divided`. Since the sign itself has no place to name what would
be divided, a reader who filed every denial of division under it
could complete an argument by changing its subject.

The [comparison with Vincent of Lérins](../studies/05-chalcedon.md)
shows exactly how. The [mapping of *Commonitorium* XIV](../../sources/05-chalcedon/case.json#L28-L39)
gives `Vincent14` union and denials of change and fusion. Whether
the union excludes both fusion and division (`united`) remains
`OPEN` in this fragment. If a reader adds `!divided` on the strength
of the translation, the [rule for union](../../casaubon/corpus.py#L74-L75)
now yields `SUPPORTED`. That hypothetical result measures the cost
of the transfer. Neither grammatical reading warrants it.

The [result about pooling premises](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
concerns records with the same deductive consequences. Here the
choice comes before deduction, when a reader decides whether a phrase
supplies a premise at all. Neither edition enters the registered argument.

## Checking the two locations offline

From the repository root the first two commands display the paragraphs.
The remaining searches distinguish reading text from notes.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.3
python3.12 -B -m casaubon.patristics decrees-lat 1.3
python3.12 -B -m casaubon.patristics decrees-grc --search μερισθεισαν --diagnose
python3.12 -B -m casaubon.patristics decrees-grc --search μερισθεισα --diagnose
python3.12 -B -m casaubon.patristics decrees-grc --search divisam --diagnose
python3.12 -B -m casaubon.patristics decrees-lat --search divisam --diagnose
```

The full Greek query finds only 1.3 because accent folding leaves
the break in place. Dropping the nu finds 1.3 and 1.4, but the hit
in 1.3 is just the beginning of the longer word. Only the note has
the shorter word on its own. Searching for *divisam* leads directly
to Footnote 2 in Greek 1.4 and to the translation in Latin 1.3.

Short excerpts from Loeschke and Heinemann, *Gelasius Kirchengeschichte*
(1918), via Open Greek and Latin, First1KGreek
[Greek edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin translation](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local edition and licensing note](../../sources/_texts/first1k/README.md#editions-and-reuse)
documents the pinned files. Apart from the labeled join, quotations
retain the XML wording. I consulted the local transcriptions only,
without checking the printed pages or manuscripts.
