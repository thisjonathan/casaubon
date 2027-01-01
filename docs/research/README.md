# Research questions across the collection

[All investigations](#investigations) · [Shared grounds](#what-does-agreement-on-a-doctrine-tell-us-about-its-grounds) · [Damaged records](#what-can-a-reader-recover-from-a-damaged-record) · [Pooling](#why-does-pooling-need-a-different-theorem) · [Document keys](../../sources/README.md#reading-order)

## Which distinctions matter when we compare arguments?

If two writers affirm the same doctrine, could we make the same
argument on behalf of both? The answer depends in part on what we
are willing to take each writer to have said. A particularly revealing
example turns on the difference between a capacity and an event.

Gregory of Nazianzus calls Christ *capable of suffering* in the flesh.
The reference edition takes his wider letter to affirm that Christ
*did* suffer. That reading gives us grounds for citing Gregory alongside
Cyril of Alexandria, who expressly affirms the suffering of the Word.
In the [parallel reading of Letter 101](editorial-invariance.md)
we withhold the inference to the event. Since the fragment on its own
also gives us no grounds for denying that Christ suffered,
[the answer about Gregory](../../sources/12-gregory/dialogue.txt#L18)
changes from SUPPORTED to OPEN.

This is the **only change in 150 dialogue judgments**. We get a
different sense of its importance when we ask who can still cite
whom. Cyril shares the suffering itself with Gregory and the
crucifixion with the council of Constantinople in 553. Gregory and
the council in turn agree about both Mary’s title and Christ’s human
mind. Each of these last two agreements completes a triangle, so
losing the one link between Gregory and Cyril breaks both.

Three comparisons help explain why a small change in the evidence
can matter so much. The first concerns the grounds for agreement,
the second the choice of witnesses, and the third the consequences
of reading them together.

* [A shared proof or a shared conclusion?](agreement-topology.md#when-one-triangle-replaces-another)
  When we consider suffering, the mind, and the child’s birth together,
  allowing different proofs of the same conclusion replaces one loop
  with another. A count of loops alone conceals the change.
* [Which witnesses distinguish readings?](witnesses.md#why-two-become-five)
  In the reference edition, the council of 553 together with either
  Constantinople III (681) or Cairo (2014) distinguishes all eleven
  pairs of readings of seven phrases. Only the pairing with Cairo
  still works in the parallel edition. If we also require the
  distinctions to survive the loss of any one document, the minimum
  rises from five documents to six.
* [What can we prove by pooling whole documents?](hidden-bridges.md#what-the-singletons-establish)
  In either complete edition, every affirmation or denial the pool
  establishes already follows from one document. It can still take
  two witnesses to reveal a disagreement.

The [comparison of the two triangles](triangle-evidence.md#what-if-the-passion-is-only-implicit)
also gives us a reason to reread the council. Even if we accept the
wider reading of [Gregory’s worship formula and adjective](../../sources/_editions/gregory.md)
(E06, E12), we can lose both loops by crediting the council directly
with the suffering [presupposed in Anathema 3](../../sources/_editions/council.md)
(E08, compare E11). This time the loops disappear because all three
witnesses share the premise.

The [reference cases](../../sources/README.md) retain all 114 direct
associations between documents and premises. The [parallel edition](../../sources/_editions/alternative.json)
lets us replace or restore four documents independently. The
[passage index](../../sources/_editions/index.md) leads from [excerpts and context paraphrases](../../sources/_editions/passages.json)
to [editorial decisions](../../sources/_editions/comparison.md).
The [edition credits](../../sources/_editions/README.md) identify external
sources. Only the local packet was consulted. The masked readings are
model reconstructions and cannot establish human consensus.

The case of Constantinople III shows why the choice of premises
matters even when the wording looks familiar. The [four adverbs](../../sources/_editions/parallel.md)
used at Chalcedon appear again in the council’s definition of 681,
and the declaration of 1994 contains the same four qualifications
(E01–E03). If we credit the council of 681 with “without division”
alone, a proof of union still needs Vincent’s testimony against
fusion. If we credit it with all four, the council can supply
[the whole argument](parallel-passages.md#sharing-an-argument-and-completing-one).

The [historical studies](../studies/README.md) and [chronology](../history.md)
place these disputes in context. The [type system](../language.md)
specifies what a claim can mean. In the table below, a *grant* is a
premise an editor accepts directly. The grants together with their
consequences form the *closure*. A verdict tells us whether that set
contains an affirmation, its denial, both, or neither.

## Investigations

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Can we still cite Gregory alongside Cyril?](editorial-invariance.md) | The four replacements change 114 direct associations to 121 and 177 document–conclusion associations to 185. Only one dialogue answer changes. | [Edition comparison](../../tests/test_v1_invariance.py) |
| [How much of the triangle survives in the catalog?](triangle-evidence.md) | The catalog alone lacks both the mind and Mary’s title, so neither pair can be tested. Five supplementary links recover both loops. | [Census](../../tests/test_v1_census.py) · [Five warrants](../../sources/_editions/links.json) |
| [What does “without division” add?](parallel-passages.md) | With just that denial added at 681, only the pair with Vincent gains a new conclusion, qualified union. | [Passages](../../tests/test_v1_parallel.py) · [Trials](../../tests/test_v1_sensitivity.py) |
| [What can two readers count in Leo?](reading-test.md) | The independent exercise concerns Letter 28 §IV, while `Leo28` records §V. No readings have been submitted. | [Proposed comparison](reading-test.md#comparison-after-both-submissions) |
| [Which echoes of John disappear with the notes?](concordance-noise.md) | Removing notes costs eleven leads in the baseline search. In nine, only the combination of reading and notes reaches three shared words. | [Greek retrieval test](../../tests/test_inquiry_concordance_noise.py) |
| [Can catalog excerpts preserve every distinction?](catalog-sufficiency.md) | Nine of eleven survive somewhere. Restoring each witness’s distinctions takes 14 grants and recovering every phrase verdict takes 23. | [Restoration test](../../tests/test_inquiry_catalog_sufficiency.py) |
| [Does the Latin Nicaea give us a second witness?](edition-independence.md) | Counting the translation separately keeps two more grants visible after one passage loss. Only after two losses does it help distinguish pairs, adding 26. | [Deletion test](../../tests/test_inquiry_edition_independence.py) |
| [What can a triangle of agreements tell us?](agreement-topology.md) | Only two of 2,080 unions have nonzero first cohomology. The same cycle generates both and survives in the union of all three assertions. | [Independent calculation](../../tests/test_agreement_topology.py) |
| [When does agreement survive intersecting grants first?](common-ground.md) | 18 of 231 pairs lose agreement on at least one sign. Four losses share a final rule. | [Exhaustive check](../../tests/test_inquiry_common_ground.py) |
| [What can a surviving verdict hide?](shadowed-proofs.md) | 513 losses leave the verdict intact. In 25 even the minimal supports survive. | [Exhaustive check](../../tests/test_inquiry_shadowed_proofs.py) |
| [Can every source of agreement change?](masked-consensus.md) | Exactly 2, 7 or 9 common signs can survive complete replacement with unchanged pooled answers. The Passion needs sharing in at least one record, joint origin in both. | [Support test](../../tests/test_inquiry_masked_consensus.py) |
| [Do the same witnesses suffice across readings?](observations.md) | Withhold crucifixion at 553 and a distinction about suffering disappears there. One list covering baseline and every single omission at 553 takes three documents. | [Observation tests](../../tests/test_observations.py) |
| [Which witnesses distinguish the readings?](witnesses.md) | Two minimal pairs, but eighteen minimal selections that survive one loss. | [Exhaustive check](../../tests/test_research_witnesses.py) |
| [How many wrong verdicts can obscure the identity of a reading?](error-correction.md) | Only the two will phrases can be confused by one wrong verdict. All seven survive one known erasure. | [Exhaustive check](../../tests/test_inquiry_error_correction.py) |
| [Can an adaptive examiner distinguish readings with fewer witnesses?](minimal-questions.md) | One question for a known phrase. For a hidden claim, three adaptive questions or five fixed. | [Exhaustive check](../../tests/test_inquiry_minimal_questions.py) |
| [Which distinction is easiest to lose?](fragile-readings.md) | With shared evidence, will and fusion versus number each cost three grants. Cairo §8 supplies both will counts, so two passages suffice for will while fusion versus number takes three. Independent accounts still tie at two withdrawals on one side and one on the other. At [Cyril12](fragile-readings.md#two-proofs-in-one-confession) one passage supplies two proofs of the same answer. [Withholding crucifixion alone](fragile-readings.md#when-can-a-withdrawal-expose-a-difference) distinguishes the full reading from one that grants only crucifixion, though no whole passage can. | [Grant and passage costs](../../tests/test_inquiry_fragile_readings.py) |
| [Can one bit preserve a disagreement?](translation-loss.md) | For a fixed question, common assertions alone pick out the same unique test as common denials. Exactly one sign must follow for a yes. [Asserting two personal wills](translation-loss.md#what-changes-when-a-asserts-two-personal-wills) makes the claim of one personal will OPPOSED at `681` and BOTH at `2014`. When the target varies, [one objection per document](translation-loss.md#does-one-objection-per-document-suffice) can yield all four verdicts on human suffering. [Withholding Gregory’s event grant](translation-loss.md#does-capacity-alone-give-the-fourth-verdict) leaves three. No bit preserves all differences between readings. | [Exhaustive check](../../tests/test_research_translation_loss.py) |
| [Which premise has gone missing from Cyril’s argument?](grant-bundles.md) | With the phrase answers in hand, adaptive questioning takes four more questions if the Marian title is inferred and five if granted directly. | [Omission test](../../tests/test_inquiry_grant_bundles.py) |
| [How many ways can a document be reconstructed from its consequences?](alternative-grants.md) | Exact closure has a least basis. For phrase answers, six extra questions restore one across all 22 fragments. | [Reconstruction test](../../tests/test_inquiry_alternative_grants.py) |
| [How many kinds of missing evidence give the same OPEN verdict?](unknown-reasons.md) | Four kinds become five when additions need direct attestation. With one common choice of allowed premises, route counts and one question about suffering at Nestorius recover every minimal route. | [Completion and recovery test](../../tests/test_inquiry_unknown_reasons.py) |
| [Which conclusions change if silence counts as denial?](negation-policy.md) | Denying before inference puts 15 inferred affirmations in conflict and supplies a new argument for union without fusion or division in four fragments. | [Timing and minimal premises](../../tests/test_inquiry_negation_policy.py) |
| [How far can a missing premise go unnoticed?](failure-locality.md) | One withdrawal can cost three signs. Five pairs of individually silent withdrawals change recorded answers. | [Withdrawal test](../../tests/test_inquiry_failure_locality.py) |
| [Do the dialogues reveal every rule?](minimal-rule-set.md) | 18 of 61 rules suffice and are necessary. Four pairs emerge on unasked questions. | [Exhaustive check](../../tests/test_inquiry_minimal_rule_set.py) |
| [Can withdrawing a grant change the answer to “one will”?](question-order.md) | Reading and clearing Cairo commute. In 252 pairs two discharges are needed to reveal a difference. | [Order test](../../tests/test_inquiry_question_order.py) |
| [Who endorses prior absence?](attribution.md) | Shared and pooled verdicts divide nine assignments into six classes. | [Exhaustive check](../../tests/test_research_attribution.py) |
| [Does one supplier per sign preserve disagreement?](voice-compression.md) | Of 169 choices, 52 preserve pooled BOTH and 52 preserve opposition between speakers. Only 34 preserve both tests. | [Withdrawal test](../../tests/test_inquiry_voice_compression.py) |
| [How many speaker choices identify a clash?](voice-cost.md) | Three fixed pair questions suffice with exclusive grants, nine with sharing. | [Exhaustive check](../../tests/test_inquiry_voice_cost.py) |
| [Does a smallest repair preserve agreement?](sign-repair.md) | Under an exclusive reading of John, both, one or neither of two minimum withdrawals can preserve agreement across the four clashing pairs. With a hypothetical third speaker denying procession from the Father, recording that relation separately reduces three minimum repairs to two. | [Repair test](../../tests/test_inquiry_sign_repair.py) |
| [Can naming the Father carry the inference to Florence?](extra-axiom.md) | The Son’s participation takes two edits in the trial. No acyclic extension retaining the projections can make the Father premise necessary for joint origin. | [Bridge test](../../tests/test_inquiry_extra_axiom.py) |
| [Which distinctions must a report preserve?](theory.md) | Equal closures suffice for pooling. Intersecting premises can reveal a difference. | [Structural checks](../../tests/test_structures.py) |
| [Can three documents establish what every pair misses?](hidden-bridges.md) | All 177 minimal signed supports are singletons. | [Exhaustive check](../../tests/test_research_hidden_bridges.py) |
| [Can a third fragment distinguish two tied witnesses?](silent-pairs.md) | No split in 780 comparisons. | [Exhaustive check](../../tests/test_research_silent_pairs.py) |
| [How much must each speaker report for the pooled Marian title?](minimal-pool.md) | With direct birth allowed, each speaker needs 8 messages for the unrestricted verdict, 10 for the displayed birth route and 16 for all available routes. Allowing denial independently raises the verdict minimum to 16. When both solo answers are OPEN, 7 messages suffice and are necessary. With public grant counts the minimum falls to 3 for CID and 4 for CIDW. | [Exhaustive check](../../tests/test_inquiry_minimal_pool.py) |
| [Do two natural wills imply two operations?](count-bridges.md) | With two slots, a surjection from operations to wills suffices. With three, even surjections both ways can fix the number while leaving three ways to assign the operations. | [Map and omission tests](../../tests/test_inquiry_count_bridges.py) |
| [Which names force a fourth vertex?](preserving-forks.md) | In the original alignment the Spirit alone fixes the witness. Adding either Father or Son forces four vertices. With apartness even the unnamed product needs nine. | [Partial names and alignments](../../tests/test_inquiry_preserving_forks.py) |
| [Can named endpoints reveal when two paths fall out of step?](synchronous-paths.md) | The six alignments expose all 12 losses among the three acyclic graphs. With a two-cycle and an inward fork, every named atom agrees yet a common successor disappears. Two identical two-cycles agree on all existential conjunctions. | [Path and alignment test](../../tests/test_inquiry_synchronous_paths.py) |

The [pattern studies](../patterns/README.md) ask whether witnesses exist
for the same relations. A core preserves shared existential conjunctions,
but only the product is guaranteed to pair every two assignments uniquely
under the specified maps.

## What does agreement on a doctrine tell us about its grounds?

The [evidence guide](../../sources/_editions/evidence.md) pairs the Early Church
Texts extracts of [Cyril’s XII](../../sources/catalog.json#L126-L139) and
[Gregory’s Letter 101](../../sources/catalog.json#L176-L189).
Gregory’s [registered reading](../../sources/12-gregory/case.json) goes beyond the adjective.
Even “the crucified” (E06, Apôtre) requires identifying the Word and
supplying the human respect. At 553, [Anathema 10](../../sources/06-one-nature/case.json)
(E11, New Advent) gives crucifixion in flesh. To grant suffering at
[Anathema 3](agreement-topology.md#what-did-the-council-itself-say)
(E08, Papal Encyclicals) we take the Word as the subject of the sufferings.

In the [atlas](../atlas.html), **Record only crucifixion** preserves
[Cyril’s closure](theory.md#which-distinctions-between-presentations-matter-under-which-operations)
because `cross` gives suffering. On [shared grants](theory.md#when-is-a-particular-comparison-safe)
Cyril keeps [his proof with 553](agreement-topology.md#which-proofs-travel-together)
but loses it with Gregory, who lacks crucifixion.

In the [Passage experiment](../visualize.md#from-the-passage-to-a-comparison)
both readers can cite the full text but only A [accepts the inference](theory.md#what-if-the-inference-itself-is-in-dispute).
After the cut suffering is OPEN on their common premises and rules.

### Can a new shared argument leave the diagram unchanged?

Yes. After shortening XII, granting suffering at 553 gives Gregory
and the council a new shared argument. The mind already joins them.
For additions alone, the diagram stays fixed exactly when each maximal
new group lies in an old group, since subgroups inherit proofs.

<details>
<summary>Follow the same circuit through five readings</summary>

Join two witnesses if their common grants prove human suffering,
a human mind or the child’s human birth from Mary. Fill a triangle
if one proof serves all three. The circuit through XII, Gregory and
553 is *absent* with a missing side, a *boundary* if filled and
*nonzero* otherwise. Counts cover 22 witnesses over the two-element
field, where repeated sides cancel. The last columns allow different
proofs of one conclusion. “Capacity only” withholds just Gregory’s
human event. The parallel edition also withholds the denial of suffering in divinity.

| Record | Loops on grounds | Circuit on grounds | Loops on conclusions | Circuit on conclusions |
| --- | ---: | --- | ---: | --- |
| Registered | 1 | nonzero | 1 | boundary |
| Short XII | 0 | absent | 1 | boundary |
| Add Anathema 3 at 553 | 0 | boundary | 1 | boundary |
| Both edits | 0 | absent | 1 | boundary |
| Capacity only | 0 | absent | 1 | absent |

Shortening XII breaks the circuit, while adding Anathema 3 fills it.
Withholding Gregory’s event reproduces the cut on grounds but costs
him the conclusion too. On suffering alone, adding Anathema 3 after
the cut reveals the new side hidden in the combined diagram.

The two ones in the registered row count [different loops](agreement-topology.md#when-one-triangle-replaces-another).
Allowing different proofs fills the original circuit [permanently under further inclusion](agreement-topology.md#what-survives-every-exact-presentation)
(the induced map on first homology has rank zero). Now [431](../../sources/04-ephesus/case.json)
reaches suffering by `passion` from the child’s suffering and identity
with the Word, joining 553, which uses `cross`. [451](../../sources/05-chalcedon/case.json)
shares the mind with 553 and the birth with 431. No third witness
affirms that birth, so no triangles can fill this new circuit.

[Mary’s title](../visualize.md#what-fills-the-triangle) can replace the
mind in the original circuit. [Splitting XII](agreement-topology.md#what-counts-as-one-witness)
removes the witness connecting two proofs, while [three libraries](common-ground.md#when-do-pairwise-proofs-suffice)
can share proofs of suffering pairwise without one common to all.
The [independent check](../../tests/test_warrant_study_guide.py)
compares intersections with [minimal proofs](../../casaubon/observations.py)
for `suffered(word,human)`, `mind(word)` and `born(child,mary,human)`.

</details>

### Who accepts the inference?

[Cyril on John 6:53, IV, pp. 418–419](../../sources/_reception/command-and-touch.json)
calls command and touch “one kindred operation”. The iron analogy in
[Maximus, *Opusculum* 8, PG 91, 101A–D](../history/command-and-touch.md)
suggests one divine power in both. Making that power alone the referent
requires `power-as-referent`. In van Loon’s account, Maximus takes
the singular to cover both activities in union. Whether [108C–109A](theory.md#when-a-convention-must-travel-between-texts)
excludes even divine activity alone, weakening the first reading,
remains unsettled. In the *Opusculum* 7 trial two rival senses of
one possessive cannot be assigned together. That combination has no verdict.

In the [wills dialogue](../../sources/07-wills/dialogue.txt), A and B share
681 with no private grants or readings. “One will” is AMBIGUOUS
until A counts natural faculties (OPPOSED by the council’s two).
B counts personal wills (OPEN). Only B adds [Cairo §8](../../sources/07-wills/README.md)
to 681 (SUPPORTED). The [eight moves](error-correction.md#two-ways-to-get-the-same-record)
preserve the distinction between choosing a sense and adding evidence.

<details>
<summary>How much of a Genesis argument should an index keep?</summary>

[*Sanhedrin* 38b](../history/babel.md#which-verb-does-the-reader-choose)
answers “let us make” in [Genesis 1:26](../history/divine-plurals.md)
with “he created” (1:27), yet reaches back from “let us descend”
(11:7) to “he descended” (11:5). Substituting the scattering (11:8)
keeps a nearby singular but loses the echo. If the verb matters,
an [adequate index](theory.md#how-much-must-accompany-the-conclusions) must distinguish the two.

We can also lose a distinction by omitting the audience. In
[*Genesis Rabbah* 8.9](../history/divine-plurals.md#what-did-the-visitors-hear),
Samlai draws his visitors’ attention to the singular verb. Only his
students receive the account of the parents and the divine presence
at later births. If “let us make” anticipates those births, the
replies together rebut the objection and explain the plural. A
summary that credits Samlai with both achievements can thus obscure
what he left unexplained for the visitors.

In Philo’s [Babel](../history/babel.md#who-takes-responsibility) others
punish so God remains the source of good (*Confusion* §§180–182),
though §175 denies he needs help. Cyril (*Against Julian* IV.15)
hears the Trinity addressing itself in both invitations. Even granting
Julian his companions, confused speech could halt work without corrupting
the builders.

These explanations of why a creator might employ others come apart
in the case of animals. In [Julian’s reading of Plato, Wright pp. 339–341](../history/divine-plurals.md#who-made-the-animals),
mortality alone gives us reason to expect subordinate makers.
If, with Philo, we appeal to the possibility of culpable choice
(*Creation* §73), we have no such reason in the case of an animal.

The resemblance between the accounts becomes clearer when we turn
from the reason for dividing the work to the division itself. In
Philo’s [*Flight* §§68–72](../history/divine-plurals.md#why-would-a-creator-employ-help),
God supplies the rational part and the powers supply the mortal part
of the soul. In [Domaradzki’s account of Proclus](../history/divine-plurals.md#who-made-the-animals)
(*In Timaeum* III.233.13–234.5 and 236.31–237.14), the Demiurge
supplies the rational part and the young gods supply the perishable
constituents. Here the parallel has a limit. Philo’s passage gives
us no counterpart to the Demiurge’s first vehicle.

The comparison concerns the roles these agents play. It leaves open
who addresses whom, who delegates the work, and who bears responsibility.
It gives us no reason to identify the agents or to attribute a reading
of Genesis to Proclus. This account relies on local paraphrases. The
linked editions and Domaradzki’s study remain unconsulted.

</details>

## What can a reader recover from a damaged record?

A copy lacks Cairo’s answer to “one nature”. The editor withheld
one grant. Can we still tell whether the question concerned fusion
or an exact count of one? A blank can conceal a difference that OPEN
would reveal. OPEN records that neither sign follows from this
fragment under these rules.

## How many differences must survive?

For [witness selection](witnesses.md), count the documents where two
readings differ in affirmation or denial. At least two differences per pair
are necessary and sufficient to distinguish the readings initially
and after any one deletion. Without the initial test even an empty
list would pass. In [Separation.agda](../../agda/Separation.agda),
`ResilientObservations.Deletion.classification` uses decidable key
equality. With decidable reading equality, `uniqueReading` shows
three differences suffice to correct one mistake.

The [error correction study](error-correction.md) explains why a mistake
costs twice as much as a blank. Fix a finite selection, at least two
readings and a nonempty finite family of admissible mappings. Each
rival uses one mapping throughout, consistent with the same reliable
note. If D is the least distance across rival readings, recovery with
at most e marked erasures and t other substitutions is guaranteed
exactly when **D > e + 2t**. Blanks hide at most e differences and
each rival can explain away t more. If the bound fails, erase min(e, D)
differences from a closest pair and split the rest into two sets of
at most t. Copy one rival on each set and both fit. This extension
goes beyond the Agda results.

## What if the copy omits the editor’s decision?

The local gloss of [Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301)
renders *non confundendo* as “without confusion”. The
[Vincent14 mapping](../../sources/05-chalcedon/case.json#L28-L37)
takes these words to deny fusion in the technical sense (`!fusion`).
A more cautious editor might retain Vincent’s description of union
while withholding that identification. At [`681`, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15),
the premise `count(natures,two)` excludes an exact count of one.
Omitting this count tests what the record can lose. The comparison
relies on local evidence, with [The Latin Library](https://thelatinlibrary.com/vicentius.html)
and the [council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
listed for attribution and left unconsulted.

Only Vincent, 681 and [Cairo §§4–5](../../sources/07-wills/case.json)
distinguish fusion from number. A common withdrawal costs at most one
difference. With independent choices the cost can reach two.

| Explanation | Vincent14 | 681 | 2014 |
| --- | --- | --- | --- |
| Fusion without Vincent’s denial | OPEN | OPEN | OPPOSED |
| Number without the council’s count | OPEN | OPEN | OPEN |

Both accounts give OPPOSED at 451 and 553 and OPEN at the other
seventeen keys. Erase Cairo and they coincide. Swap Vincent and
Cairo in the withdrawals and erasure for the only other conflict
across all three readings (including union without fusion or division).
Reporting Vincent’s choice misses this second conflict. Reporting
whether `681` lost `count(natures,two)` resolves both.

[Minimum lists](minimal-questions.md#how-much-must-the-editor-disclose)
chosen before that note arrives contain `Vincent14`, `681`, `2014` and either `451` or `553`.
Even full disclosure cannot shorten that list. For “one will”, once
681 loses `count(naturalwills,two)`, erasing Cairo defeats recovery
even when the editor identifies the withdrawal.

<details>
<summary>Distances for all eleven comparisons and the offline check</summary>

The [withdrawal study](error-correction.md#which-withdrawals-reduce-the-correction-radius)
finds seven of 114 withdrawals that reduce the number of errors a
reader can correct. Three affect both nature phrases and four affect
suffering. For instance, Leo and Cyril both support suffering in the
flesh, but only Cyril retains that answer without crucifixion. The
[ambiguous copies](error-correction.md#which-copies-fit-two-readings-after-each-withdrawal)
in that study assume a common withdrawal. The table below shows how
far the minimum distance can fall across all 22 documents when we
relax that assumption. The reported column considers the baseline and
all 114 single withdrawals in turn. The hidden column admits all
115 × 115 ordered choices, including those where the rivals agree.

| Phrase | Readings | Registered | Reported | Hidden |
| --- | --- | ---: | ---: | ---: |
| one hypostasis | essence / person | 4 | 3 | 3 |
| three hypostases | essence / person | 4 | 3 | 3 |
| one will | natural / personal | 2 | 1 | 1 |
| two wills | natural / personal | 2 | 1 | 1 |
| one nature | union / fusion | 4 | 3 | 3 |
| one nature | union / number | 4 | 3 | 2 |
| one nature | fusion / number | 3 | 2 | 1 |
| one incarnate nature | union / fusion | 4 | 3 | 3 |
| one incarnate nature | union / number | 4 | 3 | 2 |
| one incarnate nature | fusion / number | 3 | 2 | 1 |
| god suffered | flesh / divinity | 7 | 6 | 5 |

For fusion versus number, the fall from 2 to 1 explains why losing
Cairo can obscure the reading only when the choice is hidden.
For “one will” both columns already show 1. Even perfect knowledge of the withdrawal
cannot replace the last distinguishing answer.

The [offline check](../../tests/test_foundations_synthesis.py) recomputes
affirmations and denials in rounds, compares distinct records for the
hidden minimum and deletes Cairo under every common choice as a control.

```sh
python3.12 -B -m unittest tests.test_foundations_synthesis
```

</details>

## Which changes to the observation matter?

When a copy [records both will questions](error-correction.md#does-recording-both-will-questions-help)
in one sense, the 44 answers have distance 4 and correction radius 1.
If the answers travel together, the 22 document pairs have distance 2 and correction radius 0.
In the order “one will”, “two wills”, `681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED)
fit the natural and personal readings respectively. The other twenty
leave both open, so either pair could be wrong. [OneWill.certified](../../agda/Separation.agda)
checks “one will” separately at each document. B in the dialogue
adds Cairo to 681.

[Translation loss](translation-loss.md) asks how little of each answer
we can keep. When part of the question itself is lost, the order of
consultation matters.

<details>
<summary>Which questions still distinguish the readings?</summary>

[Adaptive questions](minimal-questions.md) save two consultations when
the claim’s family is missing from an accurate copy.
[When only the family is known](minimal-questions.md#when-only-the-family-is-known),
two consultations suffice for hypostasis or will and one for nature
or suffering, even with a fixed list for each family. To improve on
two, the first witness would have to settle the question alone.
Withholding the count at `Tert25` leaves two pairs tied in hypostasis alone.

With [one wrong verdict](minimal-questions.md#one-wrong-verdict), even
all 22 witnesses can leave nine pairs of hidden claims indistinguishable.
Seven adaptive questions preserve the other 69 distinctions, where a
fixed list needs eight. Even a reader interested in [only four claims](minimal-questions.md#what-if-only-four-claims-matter)
faces the same cost if the other nine remain possible. Knowing in
advance that the original is one of the four brings the cost down to
five adaptive questions or six fixed.

The [reading of Vincent’s *non confundendo*](minimal-questions.md#why-does-vincent-matter-to-a-question-about-wills)
matters twice here. It helps distinguish fusion both from a count
of one nature and from a count of two personal wills.

In the [attribution study](attribution.md), the unknown
is the identity of the speaker. Exchanging the speakers preserves their
shared and pooled answers about prior absence, a symmetry that a named
witness can break.

</details>

## Why does pooling need a different theorem?

Pooling combines grants before inference. The [supplier theorem](theory.md#one-theorem-about-all-selections)
explains the [177 singleton supports](hidden-bridges.md) and why
[780 ties hold](silent-pairs.md) when we add the same documents to
witnesses tied on a sign. For each registered rule we can choose a
premise such that every whole fragment proving it already proves the
conclusion. Even the first
step that seems to require a pool therefore has a single witness.
A hypothetical rule about worship and creaturehood [breaks this property](theory.md#a-rule-invisible-on-every-individual-document)
without changing individual closures.

Dividing premises between speakers changes the result. A speaker who
grants only that Mary bore the child in his humanity and one who grants
nothing both leave her title OPEN. Only the first can complete a proof
with a partner who identifies the child with the Word and affirms his
divinity. [Minimum reports](minimal-pool.md) must distinguish these cases.

For [common ground](common-ground.md), compare John’s direct affirmation
of procession from the Father with [Augustine’s inference](observations.md#a-family-of-mappings-for-augustine).
They agree without shared premises if *unum principium* counts Father
and Son together. The Latin alone leaves their identity open.

<details>
<summary>Which agreements survive a withdrawal or a change of witness?</summary>

In Augustine and [Florence](common-ground.md#what-disappears-when-augustine-supplies-only-the-count)
the count alone excludes both two and three principles. Retain only
Augustine’s count and agreement against the Father as sole origin
disappears before comparison. Withhold only the count and just that
agreement survives. Among 46 direct grants, [each of 30 reachable denials](common-ground.md#why-do-all-the-denials-survive)
has a unique minimal support of one grant. Hence neither order loses
any of the 9,520 denial matches across the 114 single withdrawals.

On an exclusive reading of John, withdrawing exclusivity also costs
procession unless recorded separately. A [minimum repair](sign-repair.md#which-repairs-survive-a-separate-record-of-the-conclusion)
still works exactly when adding the relation back to the remaining
conclusions and closing again leaves no pooled clash.

Even a complete record of verdicts can leave us unsure whether every supplier changed.
When A moves from 431 to Gregory and B from XII to Leo, the sole
agreement remains the Word’s human suffering. Their individual and
pooled [phrase answers](masked-consensus.md#what-do-the-phrase-answers-conceal)
miss A’s change on the child’s suffering from SUPPORTED to OPEN.
Inference runs only from child to Word. Even that change leaves open
[whether B kept XII](masked-consensus.md#can-the-answers-tell-us-whether-b-kept-cyril).
Only the proof distinguishes B’s direct grant from Leo’s inference.

For disjoint libraries within each record and unchanged nonempty
common conclusions, complete replacement must change a pooled verdict.
Detect a change with two extra questions fixed in advance or one chosen after the answers
to the phrases. If both affirm human suffering, ask about the child’s
suffering. Otherwise ask about shared worship, unique here to 381
and hence evidence of a supplier of procession from the Father.
[Omit worship](masked-consensus.md#what-if-the-editor-omits-shared-worship)
and even full individual and pooled verdicts can hide complete replacement.
The [second fixed question](masked-consensus.md#when-does-the-second-question-matter)
depends on Gregory affirming the event and Leo endorsing the crucifixion
he reports. With either attribution withheld, shared worship alone suffices.

</details>

Agda checks consequences in the supplied contexts. A signed denial
differs from a constructive proof that the affirmation cannot be derived.
The historian decides which premises to accept.
