# What lies beyond our grasp?

*οὐχ ὅτι ἔστιν, ἀλλ’ ἥτις ἐστίν* (“not that it is, but what
it is”). In [Oration 28 §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L593-L599)
Gregory of Nazianzus has just called the nature from which all things
come *ἄληπτός τε καὶ ἀπερίληπτος* (“beyond grasp and comprehension”).
If we stop at the comma in the opening quotation, we can see why
Gregory fears a charge of denying God’s existence. Which earlier
words should we hear again after “not”?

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
We can infer what each does without knowing either by sight.
For Gregory, the order we see in nature likewise reveals what makes,
moves and sustains things, even if that source eludes our grasp
([§6, continuation](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L737-L743),
*διανοίᾳ περιλαμβάνηται*, “be encompassed by thought”).

In Mason’s [summary of §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L675-L680)
the order of nature assures us that a Creator exists. Gregory calls
it unreasonable to refuse to follow the argument that far. Who
then denies that what we have imagined is God? On the usual
reading, as Mason reports it, the sentence continues to describe
the person who refuses. Supply a verb of speaking and the denial
becomes that person’s objection to Gregory’s argument.

In his [note on §6, line 4](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L754-L793),
Mason finds it awkward to supply that verb. He takes Gregory
himself to be qualifying the inference he has just urged his
hearer to make. We can be certain of God’s creative power without
having grounds to identify God with the picture we form from his
works. In favour of this reading Mason points to Gregory’s later
reminder that the human mind cannot picture the divine in its
entirety. That reminder helps explain why Gregory might draw the
distinction here, though it cannot by itself settle who speaks
in §6.

In [Oration 27](reasoning-about-god.md) Gregory weighs how much a particular
hearer can bear. Here he turns at the [opening of §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L525-L526)
to *τὸ δὲ ἡμέτερον* (“as for our part”). I take him to put comprehension
of what God is beyond **our** reach. A speaker who merely left the
question unanswered might still expect us to find the answer.

## Can we deny that two share an essence?

In [Nicaea’s clause on the Son](../../sources/catalog.json#L32-L46)
the bishops compare the Son with the Father. While
[case 01](../studies/01-nicaea.md) asks whether the Son existed before
he was begotten, the [mapping of the profession §1](../../sources/01-nicaea/case.json#L8-L13)
directly records the council’s affirmation that the Son, called the Word,
shares the Father’s essence, `sameessence(word,father)`.

The bishops can say who shares the divine nature without explaining
what that nature is. Suppose we go further and doubt whether we
can even tell if the Father and Son share it. To say that the two
**differ** in essence would require us to make the very comparison
we thought beyond our reach.

In this hypothetical exchange A has no documents and B adopts only
Nicaea (`325`). Neither begins with personal grants or special readings.
A asks (`?`) first about the claim, then about its denial (`!`).
The mistake comes when each speaker adds the denial (`-`) merely
because we cannot comprehend the divine nature.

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

A gets `OPEN` because neither answer follows from A’s evidence and
the rules. Asking about the denial changes nothing. By the
[Agda law for reversing a question](../../agda/StatusLaws.agda#L36-L46)
the two sides simply trade places and both remain empty. Adding
the denial gives A `OPPOSED`. For B the same move takes `SUPPORTED`
to `BOTH`. B now accepts the denial alongside the affirmation, since
the denial supplies no constructive refutation of the proof from
the profession.
A Python test checks [the exchange itself](../../tests/test_dossier_negative_language.py).

All four answers depend on [what follows](../../casaubon/dialogue.py#L137-L141)
from the grants. The [relation between two persons](../../casaubon/corpus.py#L12-L30)
names the Word and the Father, leaving no place for a knower or
for the question whose answer eludes that knower. With the same
grants, silence and an express limit on knowledge yield identical
answers. Gregory’s words tell us where the analogy with the lyre
stops. Although we can infer a Creator from creation, the divine nature
remains beyond our grasp.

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
