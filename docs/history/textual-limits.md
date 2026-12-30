# What was divided in the letter to Nicomedia?

“οὐχὶ δὲ μερισθεῖσαν ἐκ τῆς τοῦ πατρὸς οὐσίας τὴν βούλησιν διέστησεν.”
A reader citing [these words on page 193, lines 15–16](facsimiles/gelasius-1918-193.jpg)
against division has a good reason to stress *μερισθεῖσαν*, “divided”.
Constantine has just asked the church of Nicomedia whether anything
stands between Father and Son. His answer is “nothing”. Does he
then deny that the Father’s will was divided? Without the final nu
the participle could describe creation itself.

We know [who addresses the church](nicomedia.md) from “Κωνσταντῖνος Σεβαστὸς”
in [Greek 1.1](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L117-L119),
despite the attribution of *De decretis* to Athanasius in the file header.
In [Greek 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155)
the transcription takes us straight from the article *τὴν* to the verb
*διέστησεν*. I can read *βούλησιν*, “will”, at the right edge of
printed line 15. That settles what the edition gives as the object
of “separated”, even if we reject its choice of participle.

## A second occurrence?

Below the Greek text I read the following two entries. I retain the
printed line break and space the words for clarity.

```text
15 μερισθεῖ-
σαν = divisam L] μερισθεῖσα HSS Athan. B 17 ὀπαδὸς Athan. B sequax L] παιδὸς HSS
```

In [Greek 1.4, second note](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L157-L163)
the first entry follows *las L* without the printed **15**. The **17**
survives. Joining the split lemma gives this search copy of the first entry.

```text
μερισθεῖσαν = divisam L] μερισθεῖσα HSS Athan. B
```

What looks like a second occurrence of the participle is the editors’
citation of line 15. To the right of the bracket they give the
nominative *μερισθεῖσα* with *HSS Athan. B*. At 17 the position of
*Athan. B* changes. It accompanies the printed *ὀπαδὸς* on the left,
beside Latin *sequax L*, while *παιδὸς* has *HSS* alone on the right.
That question concerns a follower of Christ. Its evidence for the
printed Greek cannot be carried back two lines to support the final nu.
I leave the sigla unexpanded.

The [recovery criterion](../../agda/Manifestation.agda#L117-L130)
explains what a count loses here. Ask only how often each proposed
alternative occurs as a whole word in the note. Both *μερισθεῖσα*
and *παιδὸς* occur once. No function of that number can say which
belongs to line 15. The brackets and line numbers restore the distinction.

On the left at 15 the editors give just *= divisam L* after their
lemma. Below the horizontal rule I read the same clause as in the
[Latin translation, 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139),
“non autem divisam ex patris substantia voluntatem separavit”.
The accusative *divisam* agrees with *voluntatem*, just as *μερισθεῖσαν*
agrees with *βούλησιν*. Latin thus offers a reason to print the nu.
The entry names no independent Greek witness for it. We cannot count
the editors’ choice as a second confirmation of the Latin or infer
from the equation alone how they reached it.

## Which denial would a reader be granting?

The case for hearing a denial of division is stronger than the verb
“separated” alone suggests. In lines 1–2 Constantine calls the Son
the Father’s will, and line 10 describes an undivided coming forth
(*ἀμερίστῳ προελεύσει*). When “οὐχὶ δὲ μερισθεῖσαν” follows the
answer “nothing”, a reader can hear the emphasis fall on *divided*.
Creation received the command without the will having to break away
from the Father’s substance. On this reading the denial answers a
possible objection to the Son’s coming forth.

Yet the two verbs also make good sense as a contrast between what
creation did and what it did not do. My tentative gloss is “the
fullness of things received the will’s command, but did not separate
off a will divided from the Father’s substance”. Denying that whole
act need neither assert nor independently deny the division.

The shorter ending gives the contrast a further point. The nominative
in “πραγμάτων συμπλήρωσις” supplies a subject for *μερισθεῖσα* as well
as for both verbs. Lines 11–12 have just distinguished the care each
thing needs according to its quality. Suppose we take “from the Father’s
substance” with “separated”. Then even a creation divided into many
things did not separate the will from the Father’s substance. That
would explain why the diversity of the recipients poses no threat
to unity. It requires us, however, to hear a division into parts
where the preceding lines specify only differences of quality. I
favour the printed attachment because it answers the question about
Father and Son directly and echoes the undivided coming forth.

Even if the commanding will is the Son himself, identifying one who
commands does not tell us how many wills he has. On the alternative
[reading of the command](../studies/07-wills.md#whose-command-does-creation-receive)
the will illustrates how the Son can act while remaining in the Father.
Neither reading supplies an exhaustive count of the incarnate Christ’s
natural faculties or an exact count of personal wills.

A reader citing the letter about the union of Christ’s two natures
would also have to change the subject of the denial. Chalcedon’s
[final confession](../../sources/catalog.json#L156-L174)
has two adverbs, *ἀδιαιρέτως* and *ἀχωρίστως*. The
[mapping under `451`](../../sources/05-chalcedon/README.md) lets each
do separate work. It records the first as `!divided` and the second as
`!separated`, with a leading `!` for denial. Neither formula has a
place to name its subject. I therefore leave the translation of the
letter into these two formulas undefined. Both Greek readings contribute
the same empty set of premises here, even though they give different
answers about the participle.

To see why the distinction matters, consider [Vincent of Lérins](../studies/05-chalcedon.md).
His [*uniendo se homini* and *non confundendo*](../../sources/catalog.json#L285-L301)
give us union without confusion. The [mapping of *Commonitorium* XIV](../../sources/05-chalcedon/case.json#L28-L39)
thus gives `Vincent14` union and denial of fusion, alongside a denial
of change drawn from *absque ulla sui conversione*. Whether
the union excludes both fusion and division (`united`) remains
`OPEN` in this fragment, meaning that neither answer follows.
Suppose for the sake of argument that we let the denial of separation
travel across the change of subject. Adding `!separated` still leaves
the question open. Substitute `!divided` for that concession and the
answer becomes `SUPPORTED`. The [rule for union](../../casaubon/corpus.py#L74-L75)
requires exactly union, denial of fusion and denial of division.
Vincent supplies the first two. Chalcedon supplies all three on its
own, which is why beginning with the council would hide the difference.

The two Greek readings thus give a simple instance of the
[result about pooling premises](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).
With identical grants they retain identical consequences whatever
other premises we add. The concession about separation poses a harder
test because it changes the consequences themselves. We can now prove
`!separated` where Vincent alone left separation undecided. Yet no
[registered rule](../../casaubon/corpus.py) takes that sign as a premise.
Any proof using the new grant must therefore end at that grant. For
**any** starting collection, adding it leaves every other signed
conclusion unchanged. The failure to establish `united` survives
even this generous reading of the Latin.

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
