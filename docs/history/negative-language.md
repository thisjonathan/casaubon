# What lies beyond our grasp?

Gregory of Nazianzus has just called the nature from which all things
come *ἄληπτός τε καὶ ἀπερίληπτος* (“beyond grasp and comprehension”)
when he interrupts himself. In [Oration 28 §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L593-L599)
he adds *οὐχ ὅτι ἔστιν, ἀλλ’ ἥτις ἐστίν* (“not that it is, but what
it is”). Taken just up to the comma, the first half could sound like
the very denial of God’s existence that Gregory fears his hearer will
impute to him. What falls under the negative?

The [editorial note on §5, line 11](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L631-L638)
offers two ways to complete the thought. The nearer words are the two
adjectives. On that reading Gregory does predicate something negative
of the divine nature, its inaccessibility to understanding, and then
specifies in what respect. The note tentatively prefers to reach back
to [the verb in §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L585-L590),
*ὑπερέχει πάντα νοῦν* (“surpasses every mind”). What surpasses the
mind is what that nature is. Its existence falls outside the scope
of “surpasses” on this reading, just as it falls outside the scope
of “beyond grasp” on the first.

According to [Mason’s summary of §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L576-L579),
all we can affirm with certainty is that God exists. Does that leave
us uncertain even about what God does? In
[Gregory’s example in §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L661-L673)
the sight of a well-made lyre or the sound of its music brings to
mind *τὸν τῆς κιθάρας δημιουργὸν* (“the
maker of the lyre”) and the player. We can infer what each does
without knowing either by sight. So too, Gregory argues, we can discern
what makes, moves and sustains things even if it eludes the mind’s
grasp ([§6, continuation](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L737-L743),
*διανοίᾳ περιλαμβάνηται*, “be encompassed by thought”).

Mason’s [summary of §6](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L675-L680)
clarifies what he means by existence. The order of nature assures
us that a Creator exists. Who then denies that what we have imagined
is God? On the reading Mason reports as usual, the person
who refuses to follow the inference voices this objection.
In his [note on §6, line 4](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L754-L793),
Mason objects that this reading requires us to supply a verb of
speaking. He assigns the denial to Gregory himself. On Mason’s
reading, we can be certain that God has creative power while lacking
grounds to identify God with the conception we form from his works.
The very speaker who draws the inference from the lyre thus sets
a limit to what it proves.

Where [Oration 27](reasoning-about-god.md) weighs what a hearer can
bear, the turn to *τὸ δὲ ἡμέτερον* (“as for our part”) at the
[opening of §5](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L525-L526)
sets the bounds of the claim I take Gregory to make here. He expressly
puts comprehension of what God is beyond our reach. Silence about
the answer would commit him to considerably less.

## Can we deny that two share an essence?

To see the risk of carrying the negative over to another question,
consider [Nicaea’s clause on the Son](../../sources/catalog.json#L32-L46).
Where [case 01](../studies/01-nicaea.md) asks about the Son’s existence
before generation, the [mapping of the profession §1](../../sources/01-nicaea/case.json#L8-L13)
directly grants that the Word shares the Father’s essence,
`sameessence(word,father)`. Saying that two share an essence need
give no account of what that essence is. Even a reader who thought
such a comparison beyond us would still need a reason to say that
the two **differ** in essence.

In a hypothetical exchange, A starts without documents and B adopts
only Nicaea (`325`). Neither starts with personal grants or special
readings. Each tries the same editorial mistake, entering a limit on
understanding as a denial of shared essence.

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

A gets `OPEN` even on reversing the question. Neither sign follows
from this fragment and its rules. Only the added denial gives A
`OPPOSED`. For B the same move takes `SUPPORTED` to `BOTH`, since
the denial supplies no constructive refutation of the derivation from
the profession.
The [Agda law for reversing a question](../../agda/StatusLaws.agda#L36-L46)
explains A’s first two answers. Reversal exchanges the two signs and
leaves an empty pair empty. The [exchange itself](../../tests/test_dossier_negative_language.py)
is a Python test.

All [four answers](../../casaubon/dialogue.py#L137-L141) record which
signs follow. None can distinguish a witness who passes over a
question from one who expressly says that its answer is inaccessible
to us, if both supply the same grants. The [relation between two
persons](../../casaubon/corpus.py#L12-L30) has no argument for a knower
or for the question whose answer eludes that knower. Gregory’s
qualification belongs in the account of his argument even where it
changes no verdict.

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
