# What lies beyond our grasp?

Gregory of Nazianzus fears that his hearer will accuse him of denying
God’s existence. In [Oration 28 §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L593-L599)
he has just called the nature from which all things come
*ἄληπτός τε καὶ ἀπερίληπτος* (“beyond grasp and comprehension”).
The charge seems plausible if we stop at the comma in his next words,
*οὐχ ὅτι ἔστιν, ἀλλ’ ἥτις ἐστίν* (“not that it is, but what
it is”). Which earlier words should we hear again after “not”?

The [editorial note on §5, line 11](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L631-L638)
offers two ways to complete the thought. If we supply the nearby
adjectives, Gregory calls the divine nature “beyond grasp” in one
respect. We can grasp **that** it exists, though **what** it is
eludes us. Arthur James Mason, the editor,
tentatively prefers to reach back to [the verb in §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L585-L590),
*ὑπερέχει πάντα νοῦν* (“surpasses every mind”). On this reading the
divine nature “surpasses” our understanding, yet the fact of its
existence lies within our reach.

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

Mason’s [summary of §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L675-L680)
makes clear how much that certainty includes. The order of nature
assures us that a Creator exists. Who then denies that what we have
imagined is God? On the usual reading, Mason reports, a person who
refuses to follow the inference raises this objection. In his
[note on §6, line 4](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L754-L793),
Mason objects that this reading requires us to supply a verb of
speaking. He assigns the denial to Gregory himself, who thus sets
a limit to his own argument. We can be certain of God’s creative
power without having grounds to identify God with the picture we
form from his works.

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

The council can affirm that the Father and Son share the same
divine nature without explaining what that nature is. Even a reader
who thought the comparison itself beyond us would still need grounds
for saying that the two **differ** in essence.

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
