# Does “all things” include the Spirit?

Gregory of Nazianzus is willing to concede that if the Spirit came
into being, it was through Christ. Why offer so much to someone
who wants to count the Spirit among creatures? The force of the
concession comes out when we put it beside an argument in which
Athanasius uses the same Gospel verse to take the Word out of the
reckoning altogether.

In the [prologue to John, 1:1–3](../../sources/_texts/john-wh.txt#L1-L3)
the narrator has just introduced the Word when we read
*παντα δι αυτου εγενετο* (“all things came into being through him”). The pronoun
points back to the Word. Neither the Word nor the Spirit speaks here.
The [local Westcott and Hort text of 1881](../../sources/_texts/README.md)
has no punctuation or accents. The two orators both give “him” a
name, and neither repeats the clause verbatim.

## Who stands outside “all”?

In [*Against the Arians* III §64](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L2666-L2679)
Athanasius has put the whole creation among things that came to be
by an act of will. Into his own argument he now brings
*πάντα δὲ διὰ τοῦ Λόγου γέγονεν* (“but all things have come into being
through the Word”). Bright’s margin marks “John i. 3.” Where the
local verse has an aorist, Athanasius uses a perfect. The “but”
that joins the clause to his argument sets what the Father willed
beside the one through whom he accomplished it.

The first consequence is that the Word stands outside the class
of things produced by will. Athanasius then calls him the
*ζῶσα βουλὴ τοῦ Πατρὸς* (“living counsel of the Father”). Why
exclude him? After an appeal to David, Athanasius presses his
opponents to say through whom the Word himself came to be.
They would have to say *διʼ ἑαυτοῦ γεγονέναι* (“to have come into
being through himself”) or find someone else for the work.
The absurdity Athanasius sees in those alternatives explains why
the word “through” can carry so much of his argument.

That difficulty would scarcely trouble a reader who proposed to
count the **Spirit** among the things made through the Son. The
maker and the thing made would already be distinct. In
[Oration 31 §12](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1119-L1153)
Gregory anticipates just this use of the verse. Mason’s footnote
identifies “John i 3.” Where Athanasius makes an assertion, Gregory
reports what he has no fear of hearing said. After
*πάντα διὰ τοῦ υἱοῦ* come two infinitives, *γεγονέναι λέγεσθαι*,
so that the whole phrase reads
“that all things are said to have come into being through the Son.”
Gregory supplies the objection in his own voice. We have no separate
testimony here to an opponent’s words.

If “all” means everything without exception, the Spirit’s inclusion looks assured.
Gregory tests that reading with the Father, *οὐδὲ γὰρ ὁ πατήρ*
(“for neither is the Father [included]”). His alternative,
*πάντα γὰρ ὅσα γέγονεν* (“for all things that have come into being”),
restricts the range of “all”. Now the objector must establish the
very point the verse was meant to prove. Gregory makes the order
explicit with *δείξας οὖν ὅτι γέγονε* (“having shown, then, that it
came into being”). Only then may the hearer count the Spirit among
creatures. Mason’s apparatus records *δεῖξον* (“show”)
for *δείξας* in df. The imperative would make the challenge more
direct. Either way the proof must come first.

Gregory can thus concede the Son’s agency without conceding the
Spirit’s createdness. His closing contrast between a fellow servant
and one who shares equal honour gives good reason to read him as
rejecting the creaturely status of the Spirit. To attribute that
rejection to the prologue alone would lose the distinction between
defeating an objection and making a positive case for
[the Spirit’s rank](spirit-names.md).

## What would an editor have to supply?

The [mapping of Constantinople I, document `381`](../../sources/03-constantinople/case.json#L4-L19)
lets us test the difference on a separate witness. Its Son clause
directly denies that the Word was created, so `created(word)` is
`OPPOSED`. Although its Spirit clause grants procession and common
worship, `created(spirit)` remains `OPEN` in this fragment. A reader
who accepts the objection as a premise gets `SUPPORTED` instead.
That answer belongs to the reader.

The reason extends to either person. The last step of a
[derivation](../../agda/Closure.agda#L19-L22) either cites a grant or applies a rule, and no
[registered rule](../../casaubon/corpus.py#L62-L105) concludes either
sign of createdness. The vocabulary has no relation for coming into
being through an agent. The trial below can show the cost of accepting
the disputed conclusion, but cannot reproduce Gregory’s restriction
of “all” or Athanasius’s dilemma.

## Reading offline

The unchanged Greek excerpts come from Open Greek and Latin’s
First1KGreek transcriptions of [William Bright (1884)](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml)
and [Arthur James Mason (1899)](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and licensing note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
The English glosses are my tentative renderings. I consulted the local
files only. Neither the printed pages nor manuscripts were checked,
and the parallel establishes no borrowing.

The reader omits the notes. Neither key supplies a grant. In the
separate hypothetical dialogue A starts without commitments, selects
the creed and then adopts the objection. The `+` line reports the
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
