# What was divided in the letter to Nicomedia?

In the letter to Nicomedia, creation receives the will’s command.
The next clause tells us what creation did **not** separate, but
just where we expect to find the object in
[Greek 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155)
the transcription passes straight from
*τὴν*, “the”, to the verb *διέστησεν*, “separated”.

At the right edge of line 15 in the printed edition I can read
*βούλησιν*, “will”. Across [page 193, lines 15–16](facsimiles/gelasius-1918-193.jpg)
the clause reads
“οὐχὶ δὲ μερισθεῖσαν ἐκ τῆς τοῦ πατρὸς οὐσίας τὴν βούλησιν διέστησεν.”

The salutation “Κωνσταντῖνος Σεβαστὸς” in
[Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L117-L119)
tells us [who addresses the church](nicomedia.md). Although the file
header attributes *De decretis* to Athanasius, it is Constantine
who asks in the quoted letter whether anything stands between
Father and Son. He answers “nothing” and immediately distinguishes
what creation received, the command, from what it did not separate,
the will. Did the Father’s will have to divide for the command to
reach the world?

The same page that settles what the transcription dropped
records two endings for the participle meaning “divided”. With the
final nu (ν), *μερισθεῖσαν* describes the will. Without it,
*μερισθεῖσα* could describe creation. Either way, *βούλησιν*
remains the object of “separated”.

## A second occurrence?

Below the Greek text the last two entries pair each printed word
with an alternative. I retain the printed line break and space the
words for clarity.

```text
15 μερισθεῖ-
σαν = divisam L] μερισθεῖσα HSS Athan. B 17 ὀπαδὸς Athan. B sequax L] παιδὸς HSS
```

In [Greek 1.4, second note](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L157-L163)
the transcription preserves **17** but loses **15** after *las L*.
Joining the word split across the break makes the first entry searchable.

```text
μερισθεῖσαν = divisam L] μερισθεῖσα HSS Athan. B
```

What looks like a second occurrence of *μερισθεῖσαν* is the editors’
quotation of line 15. To the left of the bracket they give the word
they printed (the *lemma*) followed by *= divisam L*. To the right
they record the shorter *μερισθεῖσα* with *HSS Athan. B*. I leave
these abbreviations unexpanded.

The position of *Athan. B* matters. At line 17 it moves to the left,
beside *ὀπαδὸς* and Latin *sequax L*, while *παιδὸς* has *HSS* alone
on the right. Support for the printed word in a question about a
follower of Christ cannot be carried back two lines to support the nu.

Counting whole words would lose this distinction. Both alternatives,
*μερισθεῖσα* and *παιδὸς*, occur once in the note. As the
[recovery criterion](../../agda/Manifestation.agda#L117-L130) explains,
a count that gives the same answer for both can never tell us which
belongs to line 15. The brackets and line numbers can.

What favours the longer ending, then? Below the horizontal rule
I read the same clause as in the [Latin translation, 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139),
“non autem divisam ex patris substantia voluntatem separavit”.
In Latin *divisam* describes *voluntatem*, the will. Both take the
form of the object (the accusative), just as *μερισθεῖσαν* agrees
with *βούλησιν*. That agreement favours the nu.
The entry names no independent Greek witness for it, and the equals
sign alone cannot tell us how the editors decided. We cannot count
their choice as a second confirmation of the Latin.

## Which denial would a reader be granting?

With the nu, we know what *divided* describes. How much does
Constantine deny?
My tentative gloss is “the fullness of things received the will’s
command, but did not separate off a will divided from the Father’s
substance”. If the denial covers the whole act of separating off
such a will, we can accept the sentence without deciding whether
the will was divided. To cite it as a denial of division in its own
right we need a reason to hear the emphasis on *divided*.

The opening of the printed page gives us such a reason. Constantine
calls the Son the Father’s will in lines 1–2 and describes an
undivided coming forth (*ἀμερίστῳ προελεύσει*) in line 10. If we
hear an echo of *undivided* in “οὐχὶ δὲ μερισθεῖσαν” so soon after
“nothing”, Constantine is answering an objection to the Son’s
coming forth. Creation could receive the command without the will
breaking away from the Father’s substance.

Lines 11–12 help us see the force of the shorter ending. The care
each thing needs varies with its quality. With *μερισθεῖσα* in the
nominative, “πραγμάτων συμπλήρωσις”, the fullness of things, can be
the subject of the participle as well as of both verbs. If we take
“from the Father’s substance” with “separated”, even a creation
divided into many things did not separate the will from the Father’s
substance. The diversity of those receiving the command would pose
no threat to the unity of Father and Son.

On that reading the sentence can do its work without ever describing
the will as divided or undivided. Yet the step from differences of
quality to a division into parts is one the reader must take. I
favour the printed reading because it echoes the undivided coming
forth and answers the question about Father and Son directly.

What would we be granting if we cited the letter about the union
of Christ’s two natures? Chalcedon’s [final confession](../../sources/catalog.json#L156-L174)
describes that union as without division (*ἀδιαιρέτως*) and without
separation (*ἀχωρίστως*). Casaubon’s [mapping under `451`](../../sources/05-chalcedon/README.md)
records the two denials separately as `!divided` and `!separated`.
The `!` marks a denial, but neither formula has a place to say what
is divided or separated. Using either for Constantine would silently
transfer a claim about the will or creation to the two natures.
I therefore leave that translation undefined. Both Greek readings
supply the same empty set of premises here. By the
[result about pooling premises](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations),
they yield identical conclusions whatever other premises we add to both.

Chalcedon itself would hide the cost of making that transfer, since
it supplies both denials. Consider instead [Vincent of Lérins](../studies/05-chalcedon.md).
His [*uniendo se homini* and *non confundendo*](../../sources/catalog.json#L285-L301)
give us union without confusion. The [mapping of *Commonitorium* XIV](../../sources/05-chalcedon/case.json#L28-L39)
credits `Vincent14` with union and denial of fusion, as well as denial
of change from *absque ulla sui conversione*. Does this union exclude
both fusion and division (`united`)? The answer is `OPEN` because
neither the claim nor its denial follows from this fragment.

Suppose we allow the denial of separation to travel from the letter
to the union. Adding `!separated` settles a question Vincent left
undecided, yet `united` stays open. Indeed, no [registered rule](../../casaubon/corpus.py)
uses `!separated` as a premise, so any proof using that grant must end
there. Whatever we start with, every other signed conclusion stays
the same.

Substitute `!divided` for that concession and the answer for Vincent
becomes `SUPPORTED`. The [rule for union](../../casaubon/corpus.py#L74-L75)
requires exactly union, denial of fusion and denial of division.
Vincent supplies the first two and Chalcedon all three.

Counting wills poses a similar difficulty. Even if Constantine means
that the will remains undivided, whose will have we been reading
about? In lines 1–2 he calls the Son the **Father’s** will. That
identification may tell us who commands. To count one will **of the
Son** we would have to turn what Constantine calls him into a
statement about what he has.

On the alternative
[reading of the command](../studies/07-wills.md#whose-command-does-creation-receive)
the will illustrates how the Son can act while remaining in the Father.
Restoring the singular *βούλησιν* gives us the object of a verb.
Neither ending of *divided* tells us how many natural faculties of
willing the incarnate Christ has or how many personal wills to count.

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

The [comparison](../../casaubon/collation.py) checks the lemma, Latin
parallel, bracket and alternative in each Greek entry. Its trial
column substitutes one word in a copy of the XML paragraph, so the
clause with the nominative still lacks the object visible in print. The
[tests](../../tests/test_warrant_collation.py) also try *nomen* for
*numen* in [Latin 1.4](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L141-L145).
There the reader supplies the link because “14 nomen HS corr. G. L.”
omits the lemma.

Short excerpts from Loeschke and Heinemann, *Gelasius Kirchengeschichte*
(1918), via Open Greek and Latin, First1KGreek
[Greek edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin translation](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local edition and licensing note](../../sources/_texts/first1k/README.md#editions-and-reuse)
documents the pinned files. I compared the two local XML files with the
[scan of their print source](facsimiles/gelasius-1918-193.jpg)
([Internet Archive](https://archive.org/download/gelasiuskircheng28gelauoft/page/193.jpg)).
They do not independently attest its readings. The earlier account
also reports the noun in [*Urkunde* 27, §3](https://www.fourthcentury.com/urkunde-27/).
I have consulted neither that text nor the manuscripts.
