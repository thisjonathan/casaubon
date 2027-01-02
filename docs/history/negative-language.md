# What lies beyond our grasp?

*οὐχ ὅτι ἔστιν, ἀλλ’ ἥτις ἐστίν* (“not that it is, but what
it is”). In [Oration 28 §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L593-L599)
Gregory of Nazianzus has just called the nature from which all things
come *ἄληπτός τε καὶ ἀπερίληπτος* (“beyond grasp and comprehension”).
If we stop at the comma in the opening quotation, Gregory seems
to deny that the divine nature exists. He himself anticipates
the charge. Yet in the next section he argues that the order of
nature gives us reason to believe in a Creator.

Which earlier words should we hear again after “not”? In his
[editorial note on §5, line 11](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L631-L638),
Arthur James Mason offers two ways to complete the thought.
If we supply the nearby adjectives, we can grasp **that** the
divine nature exists, though **what** it is remains “beyond grasp”.
Mason tentatively prefers to reach back to [the verb in §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L585-L590),
*ὑπερέχει πάντα νοῦν* (“surpasses every mind”). On this reading
Gregory denies that the fact of God’s existence “surpasses” our
understanding. Either reading fits the distinction Gregory draws
at the close of §5 between the conviction that something exists
and the knowledge of what it is.

If, as [Mason’s summary of §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L576-L579)
suggests, all we can affirm with certainty is that God exists, how
can we know anything about what God does? In
[Gregory’s example in §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L661-L673)
seeing a well-made lyre or hearing its music brings to mind
*τὸν τῆς κιθάρας δημιουργὸν* (“the maker of the lyre”) and the player.
We can tell from the instrument and the music what each has done
without knowing either by sight. For Gregory, the order we see
in nature likewise reveals what makes, moves, and sustains things,
even if that source eludes our grasp
([§6, continuation](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L737-L743),
*διανοίᾳ περιλαμβάνηται*, “be encompassed by thought”).

In Mason’s [summary of §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L675-L680),
the order of nature assures us that a Creator exists. The word
*Creator*, like *maker* in the example of the lyre, already
tells us something about what the agent has done.

Gregory calls anyone who refuses to infer a Creator from the
order of nature unreasonable. The next clause denies that what
we have imagined is God. Here the words we supply can change
who speaks. Is the hearer objecting to Gregory’s argument, or
is Gregory himself warning us how far that argument takes us?

On the usual reading, as Mason reports it, Gregory is still
describing the reluctant hearer. If we supply a verb of speaking,
the clause gives us that hearer’s objection. Even the picture
we have formed of a Creator, the hearer protests, is not God.

In his [note on §6, line 4](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L754-L793),
Mason finds it awkward to supply that verb. He gives the denial
to Gregory himself. On Mason’s reading, the order of creation
gives us grounds for certainty about God’s creative power. It gives
us no such grounds for identifying God with the picture we form
from his works. That identification would take a further argument.

In favour of this reading Mason points to Gregory’s later
reminder that the human mind cannot picture the divine in its
entirety. That reminder helps explain why Gregory might draw the
distinction here, though it cannot by itself settle who speaks
in §6.

When Gregory speaks of the limits of the human mind, does he
allow that a better-prepared hearer might grasp what eludes
another? In [Oration 27](reasoning-about-god.md) Gregory
weighs how much a particular hearer can bear. At the
[opening of §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L525-L526)
of Oration 28 he turns to *τὸ δὲ ἡμέτερον* (“as for our part”).
I take him to put comprehension of what God is beyond **our**
reach. Even a hearer who follows every step of the argument for
a Creator still faces that limit.

## Can we deny that two share an essence?

If we cannot comprehend the divine nature, can we still say who
shares it? In [Nicaea’s clause on the Son](../../sources/catalog.json#L32-L46)
the bishops affirm that the Son shares the Father’s essence
without explaining what that essence is. In [case 01](../studies/01-nicaea.md)
we ask whether the Son existed before he was begotten. Here we
need only the bishops’ comparison of the Son with the Father.
The [mapping of the profession §1](../../sources/01-nicaea/case.json#L8-L13)
records that comparison directly as `sameessence(word,father)`,
where the Word is the Son.

To conclude that the bishops have claimed to know more than
Gregory allows, we would need a premise he does not supply in
§5. Suppose we can tell whether two persons share an essence
only if we comprehend it. If the divine nature eludes us, we
could then no more say that the Father and the Son **differ**
in essence than say that they share it. Either answer would
require the very comprehension we lack.

What happens if we record our inability to decide as a denial
of the bishops’ claim? In this hypothetical exchange in Casaubon,
A has no documents and B adopts only Nicaea (`325`). Neither
begins with personal grants or special readings. A asks (`?`)
first about the claim, then about its denial (`!`). Both speakers
ask about the claim before and after adding the denial (`-`).
That lets us see what the denial commits each of them to, with
and without the council’s testimony.

```text
A ? sameessence(word,father)
A ? !sameessence(word,father)
A - sameessence(word,father)
A ? sameessence(word,father)
B uses 325
B ? sameessence(word,father)
B - sameessence(word,father)
B ? sameessence(word,father)
```

A gets `OPEN` on both questions because neither the affirmation
nor the denial follows from A’s evidence under the rules. By the
[Agda law for reversing a question](../../agda/StatusLaws.agda#L36-L46),
asking about the denial simply exchanges the two sides, and both
remain empty. Once A adds the denial, the answer to the original
question becomes `OPPOSED`. We have made A say that the Son
and the Father **differ** in essence.

B already has grounds for affirming that the Son and the Father
share an essence. The same move takes B from `SUPPORTED` to `BOTH`
because B keeps the profession of Nicaea and adds a premise
that contradicts it. A denial is a commitment in its own right.
It supplies no constructive refutation, which would have to
show that no proof of the affirmation is possible from B’s
premises. B can still cite the profession as proof.
A Python test checks [the exchange itself](../../tests/test_dossier_negative_language.py).

Can we tell from either speaker’s answers whether the speaker
thinks the question lies beyond human understanding? Casaubon’s
four verdicts depend on [what follows](../../casaubon/dialogue.py#L137-L141)
from the grants. The [relation between two persons](../../casaubon/corpus.py#L12-L30)
names the Word and the Father, leaving no place for a knower or
for the question whose answer eludes that knower. If we keep
the grants fixed, Casaubon gives the same answer whether the
speaker expresses a limit on knowledge or remains silent.

A speaker who merely left the question of what God is unanswered
might still expect us to find the answer. On the reading of §5
proposed here, Gregory goes further. We can infer a Creator from
the order of creation just as we infer a maker from the workmanship
of the lyre. But here the analogy stops. We may simply never
have seen the maker. Gregory holds that we cannot comprehend
what the Creator is.

## Reading the passages offline

```sh
python3.12 -B -m casaubon.patristics oration-28 5
python3.12 -B -m casaubon.patristics oration-28 6
python3.12 -B -m casaubon source 325 'sameessence(word,father)'
```

The Greek excerpts are unchanged from [Arthur James Mason’s edition
(1899)](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml)
via Open Greek and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local licensing and reader note](../../sources/_texts/first1k/README.md#editions-and-reuse)
explains the omission of editorial notes from the reading text.
Mason’s note on §6 cites §12 for Gregory’s return to his opening
claim. The [corresponding passage](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L1422-L1424)
falls in [§11 of the local XML](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L1354).
The English glosses are my tentative renderings. Only local files
were consulted. The reader key `oration-28` supplies no document or grant.
