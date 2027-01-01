# What lies beyond our grasp?

*οὐχ ὅτι ἔστιν, ἀλλ’ ἥτις ἐστίν* (“not that it is, but what
it is”). In [Oration 28 §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L593-L599)
Gregory of Nazianzus has just called the nature from which all things
come *ἄληπτός τε καὶ ἀπερίληπτος* (“beyond grasp and comprehension”).
If we stop at the comma in the opening quotation, we can see why
Gregory fears a charge of denying God’s existence. Yet in the next
section he argues that the order of nature gives us reason to
believe in a Creator.

Which earlier words should we hear again after “not”? Two ways
of completing the sentence lead to the same distinction between
knowing that God exists and knowing what God is. In §6, however,
the words we supply decide who speaks. What one reader hears as
an objection to Gregory’s argument for a Creator, another hears
as Gregory’s own warning about how far that argument takes us.

The [editorial note on §5, line 11](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L631-L638)
offers two ways to complete the thought. If we supply the nearby
adjectives, we can grasp **that** the divine nature exists, though
**what** it is remains “beyond grasp”. Arthur James Mason, the editor,
tentatively prefers to reach back to [the verb in §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L585-L590),
*ὑπερέχει πάντα νοῦν* (“surpasses every mind”). On this reading
Gregory denies that the fact of God’s existence “surpasses” our
understanding. We need not choose between the two to see his point.
Gregory closes §5 by distinguishing the conviction that something
exists from the knowledge of what it is.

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

In Mason’s [summary of §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L675-L680)
the order of nature assures us that a Creator exists. Even the
word *Creator* tells us something about what God does. Gregory
calls anyone who refuses to follow the argument that far
unreasonable. The next clause denies that what we have imagined
is God. Whose denial is it?

On the usual reading, as Mason reports it, Gregory is still
describing the hearer who refuses to infer a Creator from the
order of nature. If we supply a verb of speaking, the next clause
gives us that hearer’s objection. Even the picture we have formed
of a Creator, the hearer protests, is not God.

In his [note on §6, line 4](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L754-L793),
Mason finds it awkward to supply that verb. He gives the denial
to Gregory himself. On Mason’s reading Gregory distinguishes two
steps. The order of creation gives us grounds for certainty about
God’s creative power. To identify God with the picture we form
from his works would take a further argument. Gregory can insist
on the first step and deny that we have grounds for the second.

In favour of this reading Mason points to Gregory’s later
reminder that the human mind cannot picture the divine in its
entirety. That reminder helps explain why Gregory might draw the
distinction here, though it cannot by itself settle who speaks
in §6.

Gregory’s reference to the human mind also tells us whose limits
are at issue. In [Oration 27](reasoning-about-god.md) Gregory
weighs how much a particular hearer can bear. At the
[opening of §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L525-L526)
of Oration 28 he turns to *τὸ δὲ ἡμέτερον* (“as for our part”).
I take him to put comprehension of what God is beyond **our**
reach. Even a hearer who follows every step of the argument for
a Creator still faces that limit.

## Can we deny that two share an essence?

If we cannot comprehend the divine nature, can we still say who
shares it? In [Nicaea’s clause on the Son](../../sources/catalog.json#L32-L46)
the bishops affirm that the Son shares the Father’s essence.
Where [case 01](../studies/01-nicaea.md) asks whether the Son existed
before he was begotten, we need only the comparison with the Father.
The [mapping of the profession §1](../../sources/01-nicaea/case.json#L8-L13)
records that comparison directly as `sameessence(word,father)`,
where the Word is the Son.

The bishops make the comparison without explaining what the
divine nature is. Suppose we go further than Gregory’s words in
§5 and assume that we can tell whether two persons share an
essence only if we comprehend it. If the divine nature eludes
us, that assumption would prevent us from saying that the Father
and Son share it. It would equally prevent us from saying that
they **differ** in essence. Either answer requires the very
comparison we thought beyond our reach.

What happens if we record that difficulty as a denial? We can
see the effect both with and without the council’s testimony.
In this hypothetical exchange A has no documents and B adopts only
Nicaea (`325`). Neither begins with personal grants or special readings.
A asks (`?`) first about the claim, then about its denial (`!`).
Each speaker in turn makes the mistake of adding the denial (`-`)
to express a limit on what we can know.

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
[Agda law for reversing a question](../../agda/StatusLaws.agda#L36-L46)
asking about the denial simply exchanges the two sides, and both
remain empty. Once A adds the denial, the answer to the original
question becomes `OPPOSED`. A has now taken a position on the
very comparison we supposed we could not make.

B already has grounds for the comparison in the profession of
Nicaea. The same move takes B from `SUPPORTED` to `BOTH` because
B keeps the profession and adds a premise that contradicts it.
A denial is a commitment in its own right. It supplies no
constructive refutation, which would have to show that no proof
of the affirmation is possible from those premises.
A Python test checks [the exchange itself](../../tests/test_dossier_negative_language.py).

All four answers depend on [what follows](../../casaubon/dialogue.py#L137-L141)
from the grants. The [relation between two persons](../../casaubon/corpus.py#L12-L30)
names the Word and the Father, leaving no place for a knower or
for the question whose answer eludes that knower. With the same
grants, silence and an express limit on knowledge yield identical
answers.

A speaker who merely left the question of what God is unanswered
might still expect us to find the answer. On the reading of §5
proposed here, Gregory goes further. By putting the divine nature
beyond our grasp he tells us where the analogy with the lyre
stops. We can infer a Creator from the order of creation just as
we infer a maker from the workmanship of the lyre. We still
cannot comprehend what that Creator is.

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
