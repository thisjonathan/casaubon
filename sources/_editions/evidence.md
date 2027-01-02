# What can we cite together? · Parallel edition, v1

Cyril says that the Word suffered “in flesh” and that he was crucified “in
flesh”. If crucifixion already implies suffering, why preserve both clauses?
The shorter quotation still lets us infer that the Word suffered. What we may
lose is the chance to cite Cyril and Gregory together for a direct assertion of
it.

The four arguments in this [guide to the evidence behind Casaubon](../../README.md) turn on choices
about what we can cite together. The links below lead to local excerpts and
glosses or, where indicated, to secondary accounts only. The editions credited
in the records and essays were not consulted externally. Each context note
paraphrases the surrounding argument. A **grant** is a premise the editor
accepts on the strength of the text. Returning to the linked case files
reverses the changes made in these trials.

## Two ways around one triangle

In [cyril-cross](../catalog.json#L125-L140), Early Church Texts,
Anathema XII, *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* describe
the Word as having suffered and been crucified in flesh.
[Cyril12](../04-ephesus/case.json) takes flesh as humanity in both.
Call these grants **P** (`suffered(word,human)`) and **X**
(`crucified(word,human)`). The [rule cross](../../casaubon/corpus.py#L68-L77)
lets X prove P in one direction.

[Gregory101](../12-gregory/case.json) grants P on a reading of the
wider letter. Yet [gregory-passion](../catalog.json#L175-L190),
Early Church Texts, Letter 101, says *παθητὸν σαρκί*, “capable of
suffering in flesh”. [E12](passages.json#L101-L109) repeats that
evidence. Even “the crucified one” in the worship formula
([E06](passages.json#L47-L55), Apôtre) lacks the identification with
the Word and the qualification “in flesh”. Withhold just P from
Gregory and the event is OPEN here. Neither it nor its denial follows.

Keep the stronger reading to see what links the two writers to
[Constantinople II, 553](../06-one-nature/case.json). The first
column opens the excerpt and context, the second the proposed
gloss and warrant. Each of these five additions to the catalog is
already a grant in the reference cases. The masked readings in the
[Gregory](gregory.md) and [council](council.md) notes explore
alternatives and cannot establish human consensus.

| Passage and edition | Document and grant | What the reading assumes |
| --- | --- | --- |
| [E04](passages.json#L29-L37) Apôtre, Letter 101, Mary | [E04 · Gregory101](links.json#L2-L8) `theotokos(mary)` | The condition voices a dissenter. The reported sanction makes Mother of God a requirement. |
| [E10](passages.json#L83-L91) Azbyka, Anathema 6 | [E10 · 553](links.json#L23-L29) `theotokos(mary)` | The note identifies “her” as Mary and condemns refusal. The bare title loses the insistence on its literal truth. |
| [E05](passages.json#L38-L46) Apôtre, Letter 101, before the healing maxim | [E05 · Gregory101](links.json#L9-L15) `mind(word)` | The rebuke concerns the lack of a human intellect. “Foolish” would leave possession of a mind undecided. |
| [E09](passages.json#L74-L82) Papal Encyclicals, Anathema 4 | [E09 · 553](links.json#L16-L22) `mind(word)` | A “rational and intellectual soul” belongs to the humanity assumed by the Word. The phrase could fall inside the account rejected. |
| [E11](passages.json#L92-L100) New Advent, Anathema 10 | [E11 · 553](links.json#L30-L36) X | The confession presupposes crucifixion in flesh. Identifying Jesus with the Word draws on 2–3. “True God” alone cannot name the person. |

For each group of witnesses, draw consequences from the grants they
share. Cyril and Gregory share P, Cyril and 553 share X, and Gregory
and 553 close the circuit either by Mary’s title or by the human mind.
A triangle fills when all three can prove one of the two claims
from common grants. Since P is all Cyril and Gregory share and no
third record grants P directly, no filled triangle can cancel their edge.

The [census](../../docs/research/triangle-evidence.md) pairs the 65
affirmations and denials reachable from the 114 registered associations.
Only two of 2,080 pairs leave a loop, P with the title and P with
the mind. With the 32 catalog associations alone neither title nor
mind is reachable. Adding the five links restores both loops among
496 pairs. [Omit E11](../../tests/test_v1_links.py) from that supplement
and both lose the Cyril–553 side. Omit either title link and only
the mind loop remains, and conversely for either mind link.

In the full cases, [shortening Cyril to X](../../tests/test_agreement_topology.py#L247-L255)
erases the Gregory side.
By contrast, [E08](passages.json#L65-L73) (Papal Encyclicals,
Anathema 3) mentions “the sufferings which he voluntarily underwent
in the flesh”. If “he” is the Word, granting P directly at 553 fills
both triangles. Each edit alone preserves every individual conclusion.
[Remove Anathema 10](../../tests/test_v1_council.py) and the difference
becomes visible even in 553 alone, OPEN on P unless we grant it at 3.

## When two replies make one argument

A shared proof requires common premises. Samlai’s replies instead
invite us to **pool** what different hearers received.
The [local essay](../../docs/history/divine-plurals.md)
glosses Genesis 1:26–27 as “let us make” and “he created”.
For [Genesis Rabbah 8.9](../../docs/history/divine-plurals.md#what-did-the-visitors-hear)
we have only a paraphrase. According to the [summary of 8.9](../../docs/history/divine-plurals.md#what-does-consultation-settle),
Samlai points the visitors to the singular verb and possessive.
After they leave, he distinguishes for his students the making of
Adam and Eve from later births involving a man, a woman and the
divine presence.

The [separate experiment](../../casaubon/plurals.py#L120-L156)
counts the verb as rebutting the inference to several gods. If “us”
anticipates descendants, the second reply explains the plural.
Pooling then accomplishes both tasks, though neither reply does so alone.
Restrict the proposal to the first pair and even the pool yields only
rebuttal. [Withhold either fact about generation](../../tests/test_warrant_adequacy.py)
and anticipation likewise fails. Withhold the verb instead and only
explanation survives. The test gives the possessive no independent
force. We lack a sentence specifying the students’ question or
extending the proposal to later births.

## What did the parties accept at Alexandria?

Even an exchange of explanations need not imply joint assent.
The [local account](../02-hypostasis/README.md) of Athanasius,
*Tomus ad Antiochenos* §§5–6, reports three real subsistences
without three gods in §5 and one essence in §6. Each party accepted
the other’s explanation, but we lack the text of the exchange that
might establish joint assent. [362](../02-hypostasis/case.json)
credits the synod with `count(hypostases,three)`, `count(essences,one)`
and separately `sameessence(word,father)`. Neither count names the
bearers. [Mutual accommodation](../../docs/studies/02-hypostasis.md) could
leave both joint counts open.

The [invented dialogue](../02-hypostasis/dialogue.txt) reverses the
order of explanations. With 362 shared and no prior readings, Lucian’s
“one hypostasis” is AMBIGUOUS. It is SUPPORTED as essence, OPPOSED
when he temporarily counts persons and SUPPORTED again on return.
Only [rival totals on one axis](../../casaubon/corpus.py#L94-L101)
exclude each other.

For the [missing-premise control](../../docs/studies/02-hypostasis.md#reproduction--can-the-other-two-alexandrian-grants-recover-three),
start empty and omit the count of three. Keep the personal
reading fixed. Both questions are OPEN until 362 supplies three,
after which three is SUPPORTED and one OPPOSED.

```dialogue
A + count(essences,one)
A + sameessence(word,father)
A read hypostasis person
A ? three hypostases
A ? one hypostasis
A uses 362
A ? three hypostases
A ? one hypostasis
```

## Can Mary’s title supply a missing count?

In [vincent-union](../catalog.json#L285-L301), *Commonitorium* XIV,
The Latin Library, *uniendo se homini* means “uniting himself to
humanity”. [Vincent14](../05-chalcedon/case.json) grants `union`
alongside denials of change and confusion. Combine it with Gregory’s
title grant at E04. The registered rules still leave `count(subjects,one)` OPEN.
By the [supplier criterion](../../docs/research/theory.md#one-theorem-about-all-selections),
a trial inference from union and title to one subject needs a pool
supplying both premises but lacking the count. [Only this pair of 231](../../tests/test_reading_probes.py)
gains it. Withhold either the title or union and even that pool
fails the test. Grant one subject to either author and the trial adds
nothing.

The [historical account](../../docs/history/gregory-and-vincent.md#what-the-excerpts-leave-out)
reports Gregory’s “one and the same” and rejection of two Sons.
Continuity alone need not settle number. The essay reports that Vincent
XV starts from unity **at conception** to justify the title, excluding
a retrospective use like “the bishop’s mother”. The undated count
cannot express that distinction. The local XIV excerpt stops short of XV.

**Front-page limit.** Present the triangles and the unique pair as
results conditional on these readings. Attribute Samlai’s exchange,
the synod’s acceptance and Vincent’s reverse argument to the local
accounts. The missing sentences prevent us from claiming independent
confirmation of those interpretations or attributing the trial rule
to either writer.

## Replay from the repository root

The [route test](../../tests/test_v1_frontier.py) also replays the
control above. The remaining tests check the comparisons and their controls.

```sh
python3.12 -B -m casaubon run 02
python3.12 -B -m unittest tests.test_v1_frontier tests.test_v1_links tests.test_v1_census tests.test_agreement_topology tests.test_v1_council
python3.12 -B -m unittest tests.test_warrant_adequacy tests.test_warrant_warrant_362 tests.test_reading_probes
```
