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

Cyril and the council still give us reason to affirm that Christ
suffered. What have we lost, then, apart from a name on a list?
We can ask whether another argument takes the place of the one
we lost, whether the remaining witnesses let us distinguish rival
readings, and whether they can establish more together than apart.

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
(E08, compare E11). The two readings thus account for the loss in opposite ways.
On the narrower reading of Gregory a side is missing. On the fuller
reading of the council one proof serves all three witnesses and
fills both triangles.

To tell which change we have made, we need to trace a premise
back to its passage. The [reference cases](../../sources/README.md)
retain all 114 direct associations between documents and premises.
In the [parallel edition](../../sources/_editions/alternative.json)
we can replace or restore four documents independently. For each
disputed premise the [passage index](../../sources/_editions/index.md)
leads from [excerpts and context paraphrases](../../sources/_editions/passages.json)
to the [editorial decisions](../../sources/_editions/comparison.md)
they inform. Only the local packet was consulted. The
[edition credits](../../sources/_editions/README.md) identify the
external sources. The masked readings are model reconstructions
and cannot establish human consensus.

Sometimes we can agree on the very words of a passage and still
disagree about which premises it supplies. The [four adverbs](../../sources/_editions/parallel.md)
used at Chalcedon recur in the definition of Constantinople III
in 681, and the declaration of 1994 contains the same four
qualifications (E01–E03). Do the adverbs tell us how to acknowledge
two natures, or can we also cite each as a separate denial?

The difference matters if we want to establish union without fusion
or division. If we take only “without division” as a separate denial
at 681, we still need Vincent of Lérins to rule out fusion. Counting
two natures excludes a count of one, but no rule here takes us from
that count to a denial of fusion. If we accept all four denials,
the adverb excluding confusion supplies the missing premise and
the council can make [the whole argument](parallel-passages.md#sharing-an-argument-and-completing-one).

Vincent’s denial of fusion also helps us recover what a reader
meant by *one nature*. A reader asking about fusion gets a denial
from Vincent, whereas one asking about the number of natures gets
no answer either way. The same testimony that completes an argument
in one study distinguishes two readings in another.

The [historical studies](../studies/README.md) and [chronology](../history.md)
place these disputes in context. The [type system](../language.md)
specifies what a claim can mean. In the table below, a *grant* is a
premise an editor accepts directly. The grants together with their
consequences form the *closure*. A verdict tells us whether that set
contains an affirmation, its denial, both, or neither.

The first papers trace the grants back to the words an editor
kept. The studies of agreement follow those grants forward to
see which witnesses can make the same argument. The studies of
damaged records work backwards from the verdicts to recover the
question. Pooling brings the two problems together. Once we know
what several witnesses can establish together, how much can we
still attribute to each?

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

In the last two [pattern studies](../patterns/README.md), the
witnesses need not even agree on a name. Two accounts can each
give the Spirit a source while naming different sources. The
product of the two accounts pairs their choices. A potentially smaller model,
a *core* of the product, preserves the shared existential
conjunctions that say which relations have witnesses. It can lose
a stronger property of the product. Under the specified maps,
every pair of assignments from a common source determines exactly
one assignment to the product.

## What does agreement on a doctrine tell us about its grounds?

Cyril’s Twelfth Anathema asks for a confession that the Word
suffered in the flesh and was crucified in the flesh. Which clause
lets us cite Gregory alongside him? In the Early Church Texts
extracts of [Cyril’s XII](../../sources/catalog.json#L126-L139) and
[Gregory’s Letter 101](../../sources/catalog.json#L176-L189) paired in
the [evidence guide](../../sources/_editions/evidence.md), Gregory’s
adjective gives us only the capacity to suffer. The
[registered reading](../../sources/12-gregory/case.json) draws on the
wider letter for the event. Even “the crucified” (E06, Apôtre)
requires us to identify the Word as the one crucified and to
understand that he was crucified in his humanity.

The council of 553 gives us firmer ground for citing Cyril’s
second clause. [Anathema 10](../../sources/06-one-nature/case.json)
(E11, New Advent) expressly places the crucifixion in the flesh.
Whether we can also cite the council directly for the first clause
depends on whom we take to have suffered in
[Anathema 3](agreement-topology.md#what-did-the-council-itself-say)
(E08, Papal Encyclicals). We need the Word to be the subject of
those sufferings.

Suppose we keep only Cyril’s second clause. In the
[atlas](../atlas.html), **Record only crucifixion** preserves
[Cyril’s closure](theory.md#which-distinctions-between-presentations-matter-under-which-operations)
because the rule `cross` lets us infer suffering from crucifixion.
If we reason from [shared grants](theory.md#when-is-a-particular-comparison-safe),
Cyril keeps [his proof with 553](agreement-topology.md#which-proofs-travel-together).
He loses his proof with Gregory because the registered reading of
the letter gives us no crucifixion from which to start.

Even with the crucifixion in hand, two readers might disagree
about what follows. In the [Passage experiment](../visualize.md#from-the-passage-to-a-comparison)
both readers can cite suffering directly from the full text, but
only A [accepts the inference](theory.md#what-if-the-inference-itself-is-in-dispute)
from crucifixion. Once we shorten XII, neither suffering nor its
denial follows from the premises and rules they share. On that
common ground the question is OPEN.

### Can a new shared argument leave the diagram unchanged?

Suppose we keep the shorter XII and credit the council of 553
directly with suffering in Anathema 3. Gregory and the council
gain a shared argument. Yet a diagram that joins witnesses whenever
they share a proof on **any** of the questions already joins them
on Christ’s human mind. We see the new agreement if we look at
suffering separately.

The same reasoning applies to larger groups. A proof shared by a
group serves every subgroup. So when we only add proofs, the diagram
stays fixed exactly when every maximal group sharing a new proof
already lies within a group that shared an old one.

<details>
<summary>Follow the same circuit through five readings</summary>

Here we follow Cyril’s XII, Gregory, and the council of 553 among
22 witnesses. Two witnesses share a side if their common grants
prove human suffering, a human mind, or the child’s human birth
from Mary. One proof common to three witnesses fills their triangle.
The circuit is *absent* if a side is missing and a *boundary* if
it bounds a sum of filled triangles. Otherwise an intact circuit
is *nonzero*. We count independent loops over the two-element
field, so sides shared by two triangles cancel.

The first two columns of results ask about common proofs. The last
two allow different proofs of the same conclusion. “Capacity only”
withholds just the premise that Christ suffered in his humanity
from Gregory’s record. The parallel edition also withholds the
denial of suffering in divinity.

| Record | Loops on grounds | Circuit on grounds | Loops on conclusions | Circuit on conclusions |
| --- | ---: | --- | ---: | --- |
| Registered | 1 | nonzero | 1 | boundary |
| Short XII | 0 | absent | 1 | boundary |
| Add Anathema 3 at 553 | 0 | boundary | 1 | boundary |
| Both edits | 0 | absent | 1 | boundary |
| Capacity only | 0 | absent | 1 | absent |

The first three rows show why a count of zero needs interpretation.
Shortening XII breaks the circuit, while adding Anathema 3 to the
registered record fills it. Withholding Gregory’s event breaks
the same side as shortening XII, but this time Gregory also loses
the conclusion. With both edits, Gregory and the council gain a shared proof
of suffering, but Gregory and Cyril still lack one.

The two ones in the registered row count [different loops](agreement-topology.md#when-one-triangle-replaces-another).
Allowing different proofs fills the original circuit [permanently under further inclusion](agreement-topology.md#what-survives-every-exact-presentation)
(the induced map on first homology has rank zero). Now [431](../../sources/04-ephesus/case.json)
reaches suffering by `passion` from the child’s suffering and identity
with the Word, joining 553, which uses `cross`. [451](../../sources/05-chalcedon/case.json)
shares the mind with 553 and the birth with 431. No third witness
affirms that birth, so no triangles can fill this new circuit.

We can vary the question or the unit of testimony. [Mary’s title](../visualize.md#what-fills-the-triangle)
can replace the mind as the point on which Gregory and the council
agree. [Splitting XII](agreement-topology.md#what-counts-as-one-witness)
into two records removes the one witness who could offer a different
proof to each partner. In the other direction, [three libraries](common-ground.md#when-do-pairwise-proofs-suffice)
can share proofs of suffering pairwise without one common to all.
The [independent check](../../tests/test_warrant_study_guide.py)
compares intersections with [minimal proofs](../../casaubon/observations.py)
for `suffered(word,human)`, `mind(word)`, and `born(child,mary,human)`.

</details>

### Who accepts the inference?

In shortening Cyril’s confession we relied on an inference from
crucifixion to suffering. Another passage of Cyril’s shows how
readers can agree on what happened yet dispute what we can infer
about the author’s meaning.

When Christ commands a girl to rise and takes her hand,
[Cyril on John 6:53, IV, pp. 418–419](../../sources/_reception/command-and-touch.json)
calls command and touch “one kindred operation”. The iron analogy in
[Maximus, *Opusculum* 8, PG 91, 101A–D](../history/command-and-touch.md)
suggests one divine power at work in both. As iron burns through
its union with fire, so the flesh can give life through its union
with the Word. Does the power that explains the miracle also tell
us what Cyril meant by the singular?

To conclude that Cyril named the divine power alone, we need that
further inference (`power-as-referent`). In van Loon’s account,
Maximus takes the singular to cover the divine and human activities
in union. How far Maximus’s objections at [108C–109A](theory.md#when-a-convention-must-travel-between-texts)
tell against the first reading remains unsettled. Do they exclude
even the possibility that Cyril meant divine activity alone?

Sometimes the difficulty arises before we can draw any inference.
In *Opusculum* 7 a possessive can refer to Christ whether we take
the activity in question to be human or divine. The trial allows
only one reading of the possessive at a time, so the combination
receives no verdict.

The [wills dialogue](../../sources/07-wills/dialogue.txt) shows how
much we can learn by trying two senses separately. A and B begin
with the same council of 681 and no private grants or readings.
“One will” is AMBIGUOUS until we know what to count. A counts
natural faculties. The council counts two, so the claim of one
is OPPOSED. B asks how many wills belong to the person who acts.
The selected clauses neither affirm nor deny a single personal
will, leaving B’s question OPEN.

B keeps that meaning and adds [Cairo §8](../../sources/07-wills/README.md)
to 681. Cairo supplies the personal count of one, so B’s claim is
now SUPPORTED. The [eight moves](error-correction.md#two-ways-to-get-the-same-record)
let us see where each change occurs. First the evidence stays
fixed while the meaning varies. Then B alone adds evidence.

<details>
<summary>How much of a Genesis argument should an index keep?</summary>

An index that records only B’s final answer loses the part Cairo
played. In a rabbinic argument about the plural in Genesis, even
a record of the grammatical point can leave us unable to tell
which verse supplied the reply.

[*Sanhedrin* 38b](../history/babel.md#which-verb-does-the-reader-choose)
answers “let us make” in [Genesis 1:26](../history/divine-plurals.md)
with “he created” (1:27), yet reaches back from “let us descend”
(11:7) to “he descended” (11:5). The scattering (11:8) would also
supply a nearby singular, but only verse 5 repeats the verb
of the invitation. An [adequate index](theory.md#how-much-must-accompany-the-conclusions)
must distinguish the two if we want to recover that echo.

We can also lose a distinction by omitting the audience. In
[*Genesis Rabbah* 8.9](../history/divine-plurals.md#what-did-the-visitors-hear),
Samlai draws his visitors’ attention to the singular verb. Only his
students receive the account of the parents and the divine presence
at later births. If “let us make” anticipates those births, the
replies together rebut the objection and explain the plural. A
summary that credits Samlai with both achievements can thus obscure
what he left unexplained for the visitors.

An explanation of the plural may itself raise a question about
responsibility. If God invites others to descend at Babel, what
part do they play in the punishment? In Philo’s [Babel](../history/babel.md#who-takes-responsibility)
others punish so that God remains the source of good (*Confusion*
§§180–182), though §175 denies he needs help. Cyril (*Against Julian*
IV.15) hears the Trinity addressing itself in both invitations.
He also challenges Julian’s inference from the division of languages
to differences of character. Even if we grant Julian his companions,
confused speech could halt work without corrupting the builders.

The reason for assigning work to others matters at creation too.
Would a creator have reason to entrust even the animals to other
makers? In [Julian’s reading of Plato, Wright pp. 339–341](../history/divine-plurals.md#who-made-the-animals),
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

In the wills dialogue we knew what B asked and could follow the
change in the answer when B added Cairo. Suppose instead we find
a copy of the answers to another question. The heading “one nature”
survives, but Cairo’s answer is missing. The editor withheld one
premise. At Vincent of Lérins and the council of 681 the copy reads
OPEN. Can we tell whether the reader asked about fusion or about
an exact count of one nature?

The distinction between a blank and OPEN gives us a place to start.
OPEN tells us that neither the claim nor its denial follows from
the selected fragment under our rules. A blank could stand for
any verdict. We will first ask how many witnesses must distinguish
the readings for one missing answer to be harmless. Then we can
see why the answer depends on whether we know which premise the
editor withheld.

## How many differences must survive?

If only Cairo distinguishes two readings, losing Cairo makes them
indistinguishable. If two witnesses do, at least one remains.
This is the principle behind [witness selection](witnesses.md).
We count a document once whenever the readings differ there in
affirmation, denial, or both. Two differences per pair are necessary
and sufficient to distinguish every pair initially and after any
one deletion. We include the initial comparison because an empty
list has no document to delete and would otherwise pass.

A wrong answer is harder to detect than a blank. Suppose two
witnesses distinguish the readings and a copy agrees with the
first reading at one witness and the second at the other. Each
reading fits the copy if we allow one mistake. A third difference
rules out this explanation, since a single mistake in each account
can explain at most two differences.

In [Separation.agda](../../agda/Separation.agda),
`ResilientObservations.Deletion.classification` establishes the
deletion result when equality of document keys is decidable.
With decidable reading equality, `uniqueReading` shows that three
differences suffice to correct one mistake.

The [error correction study](error-correction.md) extends this
reasoning beyond those Agda results. We fix a finite selection
of documents, at least two readings, and a nonempty finite family
of admissible ways to assign premises to documents. Each rival
account uses one assignment throughout. Both must fit the same
reliable editorial note, but the note may allow different assignments.

Let D be the smallest number of places where accounts of different
readings consistent with the note disagree. We can always recover
the reading with at most e marked erasures and t wrong entries
elsewhere exactly when **D > e + 2t**. The blanks can hide at most
e differences. Each account can explain away at most t others as
mistakes, so above the bound the two cannot fit the same copy.

If the bound fails, we can construct a copy that fits both. For a
closest pair we leave min(e, D) differences blank. At most 2t
differences remain, so we can divide them into two sets of at most
t each. We copy one account on the first set and the other on the
second, keeping every entry where they agree. Each account now
requires corrections only on the set copied from its rival.

## What if the copy omits the editor’s decision?

Only three documents distinguish fusion from an exact count of
one nature in the reference edition. Vincent and [Cairo §§4–5](../../sources/07-wills/case.json)
deny fusion while leaving the number open. Constantinople III
rules out a count of one while leaving fusion open.
If both accounts use the same assignment, withholding one grant
can affect only one document. At least two
differences survive, enough to withstand the loss of Cairo’s answer.

Why might the two accounts use different assignments? The local
gloss of [Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301)
renders *non confundendo* as “without confusion”. The
[Vincent14 mapping](../../sources/05-chalcedon/case.json#L28-L37)
takes these words to deny fusion in the technical sense (`!fusion`).
A more cautious editor might retain Vincent’s description of union
while withholding that identification. At [`681`, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15),
the premise `count(natures,two)` excludes an exact count of one.
Here we omit the count to see what the record can lose. The
comparison relies on local evidence. [The Latin Library](https://thelatinlibrary.com/vicentius.html)
and the [council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
are listed for attribution and remain unconsulted.

If the copy tells us only that the editor withheld one grant,
either omission could explain the two surviving entries. With
Vincent’s denial missing, both witnesses leave fusion open. With
the council’s count missing, both leave the number open. Only
Cairo’s answer would tell these accounts apart.

| Explanation | Vincent14 | 681 | 2014 |
| --- | --- | --- | --- |
| Fusion without Vincent’s denial | OPEN | OPEN | OPPOSED |
| Number without the council’s count | OPEN | OPEN | OPEN |

The rest of the collection cannot settle the question. Both
accounts give OPPOSED at 451 and 553 and OPEN at the other
seventeen keys. Once we lose Cairo, the copies coincide.

A note saying whether the editor kept Vincent’s denial would
resolve this case. But suppose the missing answer is Vincent’s
and the account for fusion omits Cairo’s denial instead. Both
accounts now keep Vincent’s denial, so the note tells us nothing
that would distinguish them.
These are the only two conflicts across all three readings,
including union without fusion or division. In both conflicts
only the numerical account omits the council’s count. A note
saying whether `681` lost `count(natures,two)` resolves both.

How many witnesses would we need to consult if we had to choose
them before the note arrived? The [minimum lists](minimal-questions.md#how-much-must-the-editor-disclose)
contain `Vincent14`, `681`, `2014` and either `451` or `553`.
We need the first three because a common withdrawal and a missing
answer could each cost us one of them. The fourth distinguishes
union from fusion if Vincent’s denial is withheld and Cairo’s
answer is lost. Even full disclosure cannot shorten a list chosen
in advance.

For “one will”, even full disclosure can leave us with no way to
recover the reading. Only the council and Cairo distinguish the
two senses. Once 681 loses `count(naturalwills,two)`, erasing
Cairo removes the last difference.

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
hidden minimum, and deletes Cairo under every common choice as a control.

```sh
python3.12 -B -m unittest tests.test_foundations_synthesis
```

</details>

## Which changes to the observation matter?

Could we protect the record by asking about two wills as well as
one? Suppose a reader [records both will questions](error-correction.md#does-recording-both-will-questions-help)
in the same sense throughout, with all registered premises intact.
Each of the 22 documents now has a row of two answers. Only 681
and Cairo distinguish the readings, but in those rows **both**
answers differ. If we count each answer separately, the 44 answers have
distance 4 and correction radius 1. We can always correct one
wrong entry. If a copying error can replace a whole row, the
22 document pairs have distance 2 and correction radius 0.
One wrong row can already leave us in doubt.

For example, in the order “one will”, “two wills”, a copy might
give `681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED).
The first row fits the natural reading and the second the personal
reading. The other twenty leave both questions open on either
reading, so we cannot tell which row went wrong. Here each document
answers separately, as in [OneWill.certified](../../agda/Separation.agda)
for “one will”. In the dialogue B adds Cairo to 681.

A copyist can also keep every entry but abbreviate each answer.
[Translation loss](translation-loss.md) asks which distinctions
survive when we reduce a verdict to a yes or a no. If the wording
of the question is missing too, we may have to recover even the
subject of the dispute from the answers.

<details>
<summary>Which questions still distinguish the readings?</summary>

Suppose we know the question concerned wills but have lost the
numeral. [When only the family is known](minimal-questions.md#when-only-the-family-is-known),
two consultations suffice for hypostasis or will and one for
nature or suffering, even with a fixed list for each family.
Choosing the second witness in light of the first answer cannot
improve on two in the worst case. To do so the first witness
would have to settle the question alone. For hypostasis we even
need a particular witness, Tertullian, who counts one essence
but leaves the personal count open. Withholding the count at
`Tert25` leaves two pairs tied in hypostasis alone.

Once the family too is missing from an accurate copy,
[adaptive questions](minimal-questions.md) let us use an early
answer to decide which subject to pursue. In the worst case we
need three consultations where a fixed list needs five.

With [one wrong verdict](minimal-questions.md#one-wrong-verdict), even
all 22 witnesses can leave nine pairs of hidden claims indistinguishable.
Seven adaptive questions preserve the other 69 distinctions, where a
fixed list needs eight. Even a reader interested in [only four claims](minimal-questions.md#what-if-only-four-claims-matter)
faces the same cost if the other nine remain possible. Knowing in
advance that the original is one of the four brings the cost down to
five adaptive questions or six fixed.

Why should the [reading of Vincent’s *non confundendo*](minimal-questions.md#why-does-vincent-matter-to-a-question-about-wills)
matter to a question about wills? Once the subject is lost, a
claim about fusion and a count of two personal wills can be rival
explanations of the same answer. Vincent opposes fusion but leaves
both the number of natures and the number of personal wills open.
His denial therefore helps with both comparisons.

The [attribution study](attribution.md) turns from the wording
of the question to the identity of the speaker. Exchanging the
speakers preserves both what they agree on and what they can
establish together about the Son’s prior absence. One answer
attached to a name can break that symmetry.

</details>

## Why does pooling need a different theorem?

Sometimes we know the disputed claim and have lost the speakers’
names. On the reading adopted here, Arius affirms that the Son
did not exist before he was begotten. Nicaea quotes the claim
to condemn it. A joint record of affirmation and denial would
reveal the clash but leave us unable to say who took which side.

Neither witness alone gives us that clash. Could combining
documents also give us an affirmation that none supplies alone?

We have been comparing answers obtained from each document
separately. When we pool, we combine the grants **before** drawing
conclusions. One witness might supply the very premise another
lacks. To see why we can nevertheless rely on the separate answers
for each affirmation or denial in the reference edition, we need
to know how the premises of each rule are distributed.

For every registered rule we can choose one premise such that
every whole fragment establishing it already establishes the
conclusion. The choice can vary from rule to rule. Suppose a proof
from a pool first reaches a conclusion that no member can establish
alone. Every premise at that step must already have an individual
witness. The witness for our chosen premise therefore establishes
the conclusion too. That rules out any such first step.

This [supplier theorem](theory.md#one-theorem-about-all-selections)
explains two findings. Each of the [177 minimal supports](hidden-bridges.md)
for an affirmation or denial consists of one document. And if two
documents give the same answers, adding the same third document
to each side cannot distinguish them. Any new sign must come from
that third document and so appears on both sides. That is why
[all 39 ties hold in 780 comparisons](silent-pairs.md), one for
each of the 20 remaining documents per pair. A hypothetical rule
about worship and creaturehood [breaks this property](theory.md#a-rule-invisible-on-every-individual-document)
without changing individual closures.

Even with the rules fixed, the argument depends on taking whole
fragments. Suppose one speaker grants only that Mary bore the
child in his humanity and another grants nothing. Both leave
Mary’s title, Mother of God, OPEN. Suppose each consults a partner
who identifies the child with the Word and affirms the Word’s
divinity. Only the first speaker supplies the birth needed to
complete the proof. [Minimum reports](minimal-pool.md) have to
distinguish these two speakers even though their answers about
the title agree.

If we want to cite two witnesses for an argument each could make,
we have to look instead for [common ground](common-ground.md).
John 15:26 names the Father as the source from whom the Spirit
proceeds. [Augustine’s inference](observations.md#a-family-of-mappings-for-augustine)
leads to the same conclusion if we take Father and Son together
as the one principle of the Spirit. John supplies the conclusion
directly, Augustine by way of their joint origin. They share no
premise for that proof. The Latin *unum principium* alone gives
us the count and leaves the identity of the source open.

<details>
<summary>Which agreements survive a withdrawal or a change of witness?</summary>

We can see what depends on that identification by comparing
Augustine with [Florence](common-ground.md#what-disappears-when-augustine-supplies-only-the-count).
Each names one principle of the Spirit, and the count alone
excludes both two and three principles. Both also deny that the
Father alone is the source, since both name Father and Son together.
If we keep only the count in Augustine, he loses the third denial
before comparison. If we withhold only the count, the third is
the only one of these denials they still share.

Could both witnesses keep a denial yet lose the grounds for it
when we take only their common premises? Among the 46 distinct
registered grants, [each of 30 reachable denials](common-ground.md#why-do-all-the-denials-survive)
has a unique minimal support consisting of one grant. Any two
witnesses who establish that denial must share the grant. We
can therefore compare premises first or conclusions first.
Across the 114 single withdrawals neither order loses any of
the 9,520 denial matches.

What we record separately matters when a reader retracts a claim.
Suppose we credit John only with the stronger claim that the Spirit
proceeds from the Father alone. Withdrawing it costs us even the
procession from the Father. If we record that relation separately,
it survives the withdrawal. To see whether a [minimum repair](sign-repair.md#which-repairs-survive-a-separate-record-of-the-conclusion)
still works, we add the relation back to the remaining conclusions
and draw the consequences again. The repair succeeds exactly when
the pool remains free of clashes.

Even a complete record of verdicts can leave us unsure whether
every supplier changed. Suppose A exchanges Cyril’s Second
Letter (431) for Gregory and B exchanges Cyril’s XII for Leo.
Before and after the exchange the readers agree on just one
point, the Word’s human suffering.
Their individual and pooled [phrase answers](masked-consensus.md#what-do-the-phrase-answers-conceal)
miss a change in A’s argument. Cyril identifies the suffering
child with the Word. Gregory supplies the Word’s suffering directly,
and the inference from child to Word runs only one way. Asked
about the child’s suffering, A now answers OPEN where the letter
gave SUPPORTED.

That change still leaves us unsure [whether B kept XII](masked-consensus.md#can-the-answers-tell-us-whether-b-kept-cyril).
Only the proof distinguishes Cyril’s direct grant from Leo’s
inference. How much can we learn about a change of witnesses
from verdicts alone?

Suppose A and B consult disjoint libraries within each record
and their common conclusions stay the same and are nonempty.
If every supplier of each common conclusion changes, some pooled
verdict must change. We can detect a change with
two extra questions fixed in advance or one chosen after the answers
to the dialogue phrases. When both readers affirm human suffering, the
question about the child’s suffering does the work. Otherwise
we ask whether the Spirit is worshipped with the Father and Son.
Only the creed of 381 supplies that claim here, so the answer can
identify a witness to procession from the Father.

If we [omit shared worship](masked-consensus.md#what-if-the-editor-omits-shared-worship)
from the creed’s record, even full individual and pooled verdicts
can hide complete replacement. The need for a
[second fixed question](masked-consensus.md#when-does-the-second-question-matter)
also turns on editorial choices. We have taken Gregory to affirm
the event and Leo to endorse the crucifixion he reports. With
either attribution withheld, shared worship alone suffices.

</details>

Whether Leo endorses the crucifixion he reports remains a matter
for historical judgment, as does the reading of Gregory’s letter
that takes us from capacity to event. Agda checks what follows
in the supplied contexts. A signed denial requires evidence of
its own. Even a constructive
proof that we cannot derive an affirmation in one of those contexts
does not supply its denial.
