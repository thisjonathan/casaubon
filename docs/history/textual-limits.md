# What was divided in the letter to Nicomedia?

Two small differences in a sentence about the Father’s will have
quite different histories. One comes from copying a printed page.
The other was already a problem for the editors who printed it.

At the end of line 15 the [digital transcription of Greek 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155)
stops at *τὴν*, “the”. The next line begins with the verb “separated”.
What was separated? On [page 193 of the 1918 edition](facsimiles/gelasius-1918-193.jpg)
the answer is still visible at the right margin. Lines 15–16 read
*τὴν βούλησιν διέστησεν*. The object is the will. The
[Greek text of *Urkunde* 27, §3](https://www.fourthcentury.com/urkunde-27/)
also has the noun. We can correct our reading of this page without
making any claim about a lost word in a manuscript.

What remains in dispute is the ending of the participle “divided”.
Does it describe the will, or the creation that received the will’s
command? And if the writer denies that someone separated a divided
thing, does he also deny its division?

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

The next entry shows why we need the bracket even after we have
found the right note. It reads “17 ὀπαδὸς Athan. B sequax L] παιδὸς HSS”.
In the question about fear at the end of 1.3, the printed
*ὀπαδὸς* describes a follower of Christ, as does *sequax* in
Latin 1.3. Here the editors record *παιδὸς*
in place of *ὀπαδὸς*. A reader who took *παιδὸς* as an alternative
to the participle would have found a genuine word in the right
note and moved it into the wrong question.

This is an instance of the [recovery criterion](../../agda/Manifestation.agda#L117-L130).
Fix the printed participle and report only whether a proposed word
occurs once in the note. Both *μερισθεῖσα* and *παιδὸς* give the
same answer, although only the first belongs to the participle’s entry. No decision
based on that answer alone can distinguish them. Retaining which
lemma precedes each bracket gives us a reason to try the shorter
ending. To decide whether Constantine wrote it we would also need
to assess the witnesses behind the editors’ choice, including the
weight they gave the Latin translation.

In the [Latin translation, 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139),
“non autem divisam ex patris substantia voluntatem separavit”
means, in my tentative gloss, “but it did not separate off a will
divided from the Father’s substance.” Both *divisam* and *voluntatem*
are accusative. With the final nu, *μερισθεῖσαν* agrees in case
with *βούλησιν*. The apparatus explicitly invokes the Latin parallel
at just this point.
We cannot count the agreement of the printed endings as two independent
votes without knowing how the editors arrived at their text.

Without the nu, *μερισθεῖσα* could agree with the nominative
*συμπλήρωσις* in “πραγμάτων συμπλήρωσις” (my tentative gloss,
“fullness of things”). On that reading the recipient itself could
be described as divided. The will remains the object of “separated”
on either construction. The [study of the command](../studies/07-wills.md#whose-command-does-creation-receive)
compares two more line endings on the same page. Nothing in those
omissions licenses dropping or adding the final nu here. The apparatus
records the shorter ending as a genuine alternative.

## Which denial would a reader be granting?

On the first reading I construe the participle with “will” and follow
the Latin in taking the denial to govern *separavit*. On the second
I attach the nominative to the recipient of the command. In neither
construction have I identified the thing divided with the two
natures of Christ in union. That identification would be an
editorial step. It would still take a second step to move the denial
from the act of separating to the division expressed by the participle.

Chalcedon gives us a way to isolate the cost of that second step.
Where a reader might hear one insistence on indivisibility in two
near synonyms, the [final confession](../../sources/catalog.json#L156-L174)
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

The [comparison](../../casaubon/collation.py) checks each spelling
as a unique whole word in its own location. For these two Greek
entries `collate_apparatus_entry` also checks the intervening Latin
parallel and bracket against the proposed pair. It joins the split
lemma for comparison alone. The left column recovers the reading
text and the right changes only the selected word.

```python
from casaubon.collation import collate_apparatus_entry, collate_footnote

pair = collate_apparatus_entry("decrees-grc", "1.3", "μερισθεῖσαν", "1.4", 2, "μερισθεῖσα")
assert pair["language"] == "grc"
assert pair["reading"]["span"] == (160, 171)
assert pair["lemma"] == {"span": (244, 257), "form": "μερισθεῖ- σαν"}
assert pair["footnote"]["span"] == (271, 281)
print("".join(right or "" for left, right in pair["rows"]))

latin = collate_footnote("decrees-lat", "1.4", "numen", "1.4", 2, "nomen")
```

Offsets count Unicode characters from zero, excluding the end, in
the section and the footnote separately after whitespace normalization.
The [regression test](../../tests/test_warrant_collation.py) checks both
columns against the XML and repeats the comparison within
[Latin 1.4](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L141-L145)
with *numen* and *nomen*. Although the note and its proposed target
belong to the same section, “14 nomen HS corr. G. L.” never repeats
*numen*. The reader supplies that link in `collate_footnote`.
The stricter check is confined to the two Greek entries above.
Neither trial changes the edition.

Short excerpts from Loeschke and Heinemann, *Gelasius Kirchengeschichte*
(1918), via Open Greek and Latin, First1KGreek
[Greek edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin translation](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local edition and licensing note](../../sources/_texts/first1k/README.md#editions-and-reuse)
documents the pinned files. The XML extracts preserve their wording
apart from the labeled join. The [page image](facsimiles/gelasius-1918-193.jpg)
is an unaltered copy of [the Internet Archive scan](https://archive.org/download/gelasiuskircheng28gelauoft/page/193.jpg).
The comparison covers the printed text and apparatus on that page.
The manuscripts behind the apparatus have not been collated here.
