# Does “all things” include the Spirit?

In the [prologue to John, 1:1–3](../../sources/_texts/john-wh.txt#L1-L3),
the narrator has just introduced the Word when we read
*παντα δι αυτου εγενετο* (“all things came into being through him”).
“Him” points back to the Word. Neither the Word nor the Spirit
speaks here. Yet when Gregory of Nazianzus applies the verse to the
Holy Spirit, he adds a condition. *If* the Spirit came into being,
he concedes, it was through Christ. Why leave room for an *if* when
the narrator says *παντα*, “all”?

Athanasius argues that the Word cannot be among the things made
precisely because they all came into being through him.
We can see why Gregory turns to John’s verb by asking how far
Athanasius’s argument will take us in the case of the Spirit.

## Who stands outside “all”?

Neither Athanasius nor Gregory repeats the clause verbatim as it
stands in the [local Westcott and Hort text of 1881](../../sources/_texts/README.md).
Where John says “him”, Athanasius names the Word and Gregory
the Son. The two names refer to the same person.

In [*Against the Arians* III §64](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L2666-L2679),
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
to be. Athanasius finds both answers absurd. He challenges anyone
who takes the second course to invent another Word.

Suppose instead that the **Spirit** were one of the things made.
We can now answer Athanasius’s question without either difficulty.
The Spirit would have come into being through the Son.
Since the Son is distinct from the Spirit, we need neither
suppose that the Spirit came into being through himself nor look
for a second Word. An objector could grant Athanasius his
conclusion about the Word and still appeal to the same verse
as evidence that the Spirit was created.

In [Oration 31 §12](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1119-L1153),
Gregory anticipates just this use of the verse. Mason’s footnote
identifies “John i 3.” Where does Gregory’s account of what John
says end and the objection begin? Gregory first tells us what he
has no fear of hearing said. After
*πάντα διὰ τοῦ υἱοῦ* come two infinitives, *γεγονέναι λέγεσθαι*,
so that the whole phrase reads
“that all things are said to have come into being through the Son.”

Gregory can accept that much. John’s clause never names the
Spirit. Only in the next phrase does Gregory mention the Holy
Spirit, and there he gives us the objector’s reading, as if the
Spirit too were one of those things. We have only Gregory’s
account of the objection, no independent record here of an
opponent’s words.

Could the objector justify including the Spirit simply by pointing
to the word “all”? If it includes everything without exception,
the Spirit must have come into being through the Son. But so must
the Father. Gregory counts on his hearer to reject that consequence,
*οὐδὲ γὰρ ὁ πατήρ* (“for neither is the Father [included]”).
The hearer could grant him the exception and still count the Spirit
among the things made. What in John’s words would tell us
where to draw the limit of “all”?

Gregory finds the limit in the verb. In the first clause of John 1:3,
*came into being* is what the narrator says of all things. In
Gregory’s explanation, *πάντα γὰρ ὅσα γέγονεν*
(“for all things that have come into being”), the verb now falls
within a relative clause that tells us which things to count.
The reason for leaving out the Father would apply equally to
anything else that never came into being.

The objector starts by including the Spirit and infers that the
Spirit came into being. Gregory reverses the order. On his reading,
John tells us **through whom** all creatures came into being.
To count the Spirit among them, the objector must first show
**that the Spirit came into being**. An appeal to the verse for
that proof would assume the very point at issue.

We can hear that order in Gregory’s challenge to the objector.
He begins with *δείξας οὖν ὅτι γέγονε*
(“having shown, then, that it came into being”). Only then does
he invite the objector to count the Spirit among creatures. Mason’s
apparatus records *δεῖξον* (“show”) for *δείξας* in df. The imperative would
make the challenge more direct without changing the order.

That is why Gregory can say *if*. If the Spirit came into being,
Gregory agrees that it was through Christ. If the Spirit never
came into being, the Spirit falls outside the scope of the verse.

The failure of the objection alone cannot prove that the Spirit
is uncreated. To see where Gregory himself places the Spirit,
we have to read on. His closing contrast between a fellow servant
and one who shares equal honour gives us good reason to think
he excludes the Spirit from the ranks of creatures.
His positive case for [the Spirit’s rank](spirit-names.md) takes us
beyond the Gospel quotation.

## What would an editor have to supply?

Casaubon can record the claim that the Spirit was created. It
cannot express coming into being *through* someone, so the
dialogue cannot reproduce Athanasius’s dilemma or Gregory’s
restriction of “all”. We can still see what difference it makes
to accept the objector’s conclusion as a premise.

We begin with a separate witness, the creed of 381, because its
clauses let us ask the same question about the Word and the Spirit.

In the
[mapping of Constantinople I, document `381`](../../sources/03-constantinople/case.json#L4-L19),
the editor takes the article on the Son to deny directly that
the Word was created, so `created(word)` is `OPPOSED`. The Spirit
clause says that the Spirit proceeds from the Father and receives
worship with Father and Son.
Whether the Spirit was created, `created(spirit)`, remains `OPEN`.
Neither the claim nor its denial follows from this fragment under
the rules in use.

Why can’t we extend the denial to the Spirit on the strength
of the worship he receives with the Son? Every
[derivation](../../agda/Closure.agda#L19-L22) ends with a premise
accepted directly or with a rule, and no
[registered rule](../../casaubon/corpus.py#L62-L105) affirms or denies
that anyone was created. Each denial would need a premise of
its own.

If we keep the same clauses of the creed and add `created(spirit)`,
the answer becomes `SUPPORTED`. Since the affirmation can only
come from a direct premise, we can trace it to our own commitment
alone. We have supplied precisely what Gregory asks the objector
to prove.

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

The first two commands display the passages from Athanasius and
Gregory without the editors’ notes. Neither reader key supplies a
premise. In the separate hypothetical dialogue, A starts with no
documents, commitments, or chosen readings. A selects the creed,
asks about the Word and the Spirit, and then adopts the objector’s
conclusion. The `+` line reports the answer before adding the premise.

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
