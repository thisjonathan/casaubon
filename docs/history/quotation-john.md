# Does “all things” include the Spirit?

In the [prologue to John, 1:1–3](../../sources/_texts/john-wh.txt#L1-L3),
the narrator has just introduced the Word when we read
*παντα δι αυτου εγενετο* (“all things came into being through him”).
“Him” points back to the Word. Neither the Word nor the Spirit
speaks here. Yet when Gregory of Nazianzus applies the verse to the
Holy Spirit, he adds a condition. *If* the Spirit came into being,
he concedes, it was through Christ. Why leave room for an *if* when
the narrator says *παντα*, “all”?

Neither Athanasius nor Gregory repeats the clause verbatim as it
stands in the [local Westcott and Hort text of 1881](../../sources/_texts/README.md).
Both give “him” a name, the Word or the Son. For Athanasius the
difficulty is whether the Word himself can be one of the things
made through him.

## Who stands outside “all”?

In [*Against the Arians* III §64](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L2666-L2679)
Athanasius says that the whole creation came into being by an act
of will. He continues,
*πάντα δὲ διὰ τοῦ Λόγου γέγονεν* (“but all things have come into being
through the Word”). Bright’s margin marks “John i. 3.” Where the
local verse has an aorist (“came into being”), Athanasius uses a perfect
(“have come into being”). His “but” turns our attention from
what the Father willed to the one through whom he accomplished it.

Athanasius at once excludes the Word from the things produced by
will and calls him the *ζῶσα βουλὴ τοῦ Πατρὸς* (“living counsel of the Father”).
His reason emerges after an appeal to David. Suppose the Word
himself were one of the things made. Through whom, then, did he
come into being? If *all* came through the Word, his opponents
would have to say *διʼ ἑαυτοῦ γεγονέναι* (“to have come into being
through himself”) or find someone else through whom the Word came
to be. Athanasius finds both answers absurd.

Put the **Spirit** among the things made through the Son and the
difficulty vanishes. The maker and the thing made are already
distinct. An objector can therefore grant Athanasius his conclusion
about the Word and still appeal to the same verse against the Spirit.

In [Oration 31 §12](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1119-L1153)
Gregory anticipates just this use of the verse. Mason’s footnote
identifies “John i 3.” Gregory tells us what he has no fear of
hearing said. After
*πάντα διὰ τοῦ υἱοῦ* come two infinitives, *γεγονέναι λέγεσθαι*,
so that the whole phrase reads
“that all things are said to have come into being through the Son.”
Only in the phrase that follows does Gregory bring the Spirit into
the objection, as if the Holy Spirit too were one of those things.
John’s clause leaves that step to the reader.
We have only Gregory’s account of the objection, no independent
record here of an opponent’s words.

If “all” includes everything without exception, the Spirit must
have come into being through the Son. But so must the Father.
Gregory counts on his hearer to reject that consequence,
*οὐδὲ γὰρ ὁ πατήρ* (“for neither is the Father [included]”).
The hearer could grant him the exception and still count the Spirit
among the things made. The example of the Father shows only that
“all” alone cannot decide whom to include.

Gregory finds the limit in the verb. In the first clause of John 1:3,
*came into being* is what the narrator says of all things. In
Gregory’s explanation, *πάντα γὰρ ὅσα γέγονεν*
(“for all things that have come into being”), the verb now falls
within a relative clause that tells us which things to count.
On this reading, John tells us **through whom** all creatures came
into being. Before applying the verse to the Spirit, the objector
must show **that the Spirit came into being**. That was the very
point the verse was meant to prove.

Gregory insists on this order with *δείξας οὖν ὅτι γέγονε*
(“having shown, then, that it came into being”). Only then may
the hearer count the Spirit among creatures. Mason’s apparatus
records *δεῖξον* (“show”) for *δείξας* in df. The imperative would
make the challenge more direct. Either way the proof must come first.

Gregory can therefore concede the Son’s agency without conceding
that the Spirit is a creature. Nor would the failure of the objection
prove that the Spirit is uncreated. Gregory’s closing contrast between
a fellow servant and one who shares equal honour gives us good
reason to think he excludes the Spirit from the ranks of creatures.
His positive case for [the Spirit’s rank](spirit-names.md) takes us
beyond the Gospel quotation.

## What would an editor have to supply?

In Casaubon a reader can accept the objector’s conclusion that the
Spirit was created. To see what the reader contributes, begin with
a separate witness. In the
[mapping of Constantinople I, document `381`](../../sources/03-constantinople/case.json#L4-L19),
the editor records a direct denial that the Word was created, so
`created(word)` is `OPPOSED`. The Spirit clause says that the Spirit
proceeds from the Father and receives worship with Father and Son.
Whether the Spirit was created, `created(spirit)`, remains `OPEN`.
Neither the claim nor its denial follows from this fragment under
the rules in use.

Every [derivation](../../agda/Closure.agda#L19-L22) ends with a premise
accepted directly or with a rule, and no
[registered rule](../../casaubon/corpus.py#L62-L105) affirms or denies
that anyone was created. When the reader adds `created(spirit)`
and the answer becomes `SUPPORTED`, its sole source is therefore
the reader’s commitment. What the objector hoped to derive from
John now stands as a premise, precisely the one Gregory asks the
objector to prove. Casaubon cannot express coming into being through
someone, so it cannot reproduce Athanasius’s dilemma or Gregory’s
restriction of “all”.

## Reading offline

The local Greek text of John has no punctuation or accents. The
unchanged excerpts from Athanasius and Gregory come from Open Greek and Latin’s
First1KGreek transcriptions of [William Bright (1884)](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml)
and [Arthur James Mason (1899)](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and licensing note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
The English glosses are my tentative renderings. I consulted the local
files only. Neither the printed pages nor manuscripts were checked,
and the parallel establishes no borrowing.

The offline reader omits the editors’ notes. Neither key supplies a
premise. In the separate hypothetical dialogue A starts with no
documents, commitments or chosen readings. A selects the creed
and then adopts the objection. The `+` line reports the
answer before adding the premise.

```sh
python3.12 -B -m casaubon.patristics arians-3 64
python3.12 -B -m casaubon.patristics oration-31 12
python3.12 -B dialogue.py <<'EOF'
A uses 381
A ? created(word)
A ? created(spirit)
A + created(spirit)
A ? created(spirit)
EOF
```
