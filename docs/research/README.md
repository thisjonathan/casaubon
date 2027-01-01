# Comparing arguments

Two readers may reach the same conclusion by different routes.
If all that survives is a list of their conclusions, which
comparisons can we still make? The [mathematical introduction](what-survives.md)
works through one example. The [introduction to modelling disputes](first-reading.md)
explains how we arrive at the premises in the first place.

## Investigations

* [Evidence and interpretation](#evidence-and-interpretation). What
  licenses the step from a passage to a premise?
* [Agreement](#agreement). Which conclusions can two readers reach
  on grounds they share?
* [Distinguishing readings](#distinguishing-readings). How much
  evidence would a third reader need to tell the readings apart?
* [Premises and rules](#premises-and-rules). How much of an
  argument can we reconstruct from its answers?
* [Disagreement](#disagreement). Who accepts the disputed claim,
  and what would that speaker have to give up to withdraw it?
* [Pooling evidence](#pooling-evidence). What follows if we can
  draw on all the speakers at once?

Each row leads to the full argument and the calculation behind it.
The [document index](../../sources/README.md#reading-order) identifies
the witnesses. We call a claim accepted directly a *grant*. The
grants together with what follows from them form their *closure*.

### Evidence and interpretation

What changes with the edition? The comparisons trace changes in
[shared proofs](editorial-invariance.md#two-ways-to-lose-the-same-agreement),
[the number of witnesses needed](editorial-invariance.md#why-the-price-of-losing-a-witness-rises),
and [the argument linking Gregory and Vincent](editorial-invariance.md#what-can-a-pool-still-reveal).

The [passage index](../../sources/_editions/index.md) links each
disputed reading to the evidence behind it. The [comparison of
editions](../../sources/_editions/comparison.md) separates three
questions about [Gregory’s language](../../sources/_editions/gregory.md),
[the council’s pronoun](../../sources/_editions/council.md), and
[parallel clauses](../../sources/_editions/parallel.md).
The [source notes](../../sources/_editions/evidence.md) explain
the limits of these reconstructions.

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Can we still cite Gregory alongside Cyril?](editorial-invariance.md) | The four replacements change 114 direct associations to 121 and 177 document–conclusion associations to 185. Only one dialogue answer changes. | [Edition comparison](../../tests/test_v1_invariance.py) |
| [How much of the triangle survives in the catalog?](triangle-evidence.md) | The catalog alone lacks both the mind and Mary’s title, so neither pair can be tested. Five supplementary links recover both loops. | [Census](../../tests/test_v1_census.py) · [Five warrants](../../sources/_editions/links.json) |
| [What does “without division” add?](parallel-passages.md) | With just that denial added at 681, only the pair with Vincent gains a new conclusion, qualified union. | [Passages](../../tests/test_v1_parallel.py) · [Trials](../../tests/test_v1_sensitivity.py) |
| [What can two readers count in Leo?](reading-test.md) | The independent exercise concerns Letter 28 §IV, while `Leo28` records §V. No readings have been submitted. | [Proposed comparison](reading-test.md#comparison-after-both-submissions) |
| [Which echoes of John disappear with the notes?](concordance-noise.md) | Removing notes costs eleven leads in the baseline search. In nine, only the combination of reading and notes reaches three shared words. | [Greek retrieval test](../../tests/test_inquiry_concordance_noise.py) |
| [Can catalog excerpts preserve every distinction?](catalog-sufficiency.md) | Nine of eleven survive somewhere. Restoring each witness’s distinctions takes 14 grants and recovering every phrase verdict takes 23. | [Restoration test](../../tests/test_inquiry_catalog_sufficiency.py) |
| [Does the Latin Nicaea give us a second witness?](edition-independence.md) | Counting the translation separately keeps two more grants visible after one passage loss. Only after two losses does it help distinguish pairs, adding 26. | [Deletion test](../../tests/test_inquiry_edition_independence.py) |

### Agreement

The [atlas](../atlas.html) lets us follow a [passage into a proof](../visualize.md#from-the-passage-to-a-comparison).
A change to one premise can affect [which proofs travel together](agreement-topology.md#which-proofs-travel-together).
That leaves two questions. [Who accepts the inference](theory.md#what-if-the-inference-itself-is-in-dispute)?
And [when do pairwise proofs suffice](common-ground.md#when-do-pairwise-proofs-suffice)
to establish agreement across the group? The answer can depend
on whether we are comparing [affirmations or denials](common-ground.md#why-do-all-the-denials-survive).

| Question | Finding | Reproduction |
| --- | --- | --- |
| [What can a triangle of agreements tell us?](agreement-topology.md) | Only two of 2,080 unions have nonzero first cohomology. The same cycle generates both and survives in the union of all three assertions. | [Independent calculation](../../tests/test_agreement_topology.py) |
| [When does agreement survive intersecting grants first?](common-ground.md) | 18 of 231 pairs lose agreement on at least one sign. Four losses share a final rule. | [Exhaustive check](../../tests/test_inquiry_common_ground.py) |
| [What can a surviving verdict hide?](shadowed-proofs.md) | 513 losses leave the verdict intact. In 25 even the minimal supports survive. | [Exhaustive check](../../tests/test_inquiry_shadowed_proofs.py) |
| [Can every source of agreement change?](masked-consensus.md) | Exactly 2, 7 or 9 common signs can survive complete replacement with unchanged pooled answers. The Passion needs sharing in at least one record, joint origin in both. | [Support test](../../tests/test_inquiry_masked_consensus.py) |

<details>
<summary>How five readings affect one circuit of agreement</summary>

The [geometry study](agreement-topology.md) follows Cyril’s Twelfth
Anathema, Gregory, and the council of 553 among 22 witnesses. Two witnesses share a side if their common grants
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

The two entries of 1 in the first row count [different loops](agreement-topology.md#when-one-triangle-replaces-another).
The [atlas guide](../visualize.md#what-fills-the-triangle) explains
the difference between losing a side and filling the triangle.
The [replay](../../tests/test_warrant_study_guide.py) checks the five
rows against the documents.

</details>

### Distinguishing readings

The [minimum selection](witnesses.md#why-two-become-five) depends on
what a reader might lose. The [worked comparison below](#what-can-a-reader-recover-from-a-damaged-record)
asks how much harder it is to identify a reading when a copy omits
both an answer and a note about the edition.

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Do the same witnesses suffice across readings?](observations.md) | Withhold crucifixion at 553 and a distinction about suffering disappears there. One list covering baseline and every single omission at 553 takes three documents. | [Observation tests](../../tests/test_observations.py) |
| [Which witnesses distinguish the readings?](witnesses.md) | Two minimal pairs, but eighteen minimal selections that survive one loss. | [Exhaustive check](../../tests/test_research_witnesses.py) |
| [How many wrong verdicts can obscure the identity of a reading?](error-correction.md) | Only the two will phrases can be confused by one wrong verdict. All seven survive one known erasure. | [Exhaustive check](../../tests/test_inquiry_error_correction.py) |
| [Can an adaptive examiner distinguish readings with fewer witnesses?](minimal-questions.md) | One question for a known phrase. For a hidden claim, three adaptive questions or five fixed. | [Exhaustive check](../../tests/test_inquiry_minimal_questions.py) |
| [Which distinction is easiest to lose?](fragile-readings.md) | With shared evidence, will and fusion versus number each cost three grants. Cairo §8 supplies both will counts, so two passages suffice for will while fusion versus number takes three. Independent accounts still tie at two withdrawals on one side and one on the other. At [Cyril12](fragile-readings.md#two-proofs-in-one-confession) one passage supplies two proofs of the same answer. [Withholding crucifixion alone](fragile-readings.md#when-can-a-withdrawal-expose-a-difference) distinguishes the full reading from one that grants only crucifixion, though no whole passage can. | [Grant and passage costs](../../tests/test_inquiry_fragile_readings.py) |
| [Can one bit preserve a disagreement?](translation-loss.md) | For a fixed question, common assertions alone pick out the same unique test as common denials. Exactly one sign must follow for a yes. [Asserting two personal wills](translation-loss.md#what-changes-when-a-asserts-two-personal-wills) makes the claim of one personal will OPPOSED at `681` and BOTH at `2014`. When the target varies, [one objection per document](translation-loss.md#does-one-objection-per-document-suffice) can yield all four verdicts on human suffering. [Withholding Gregory’s event grant](translation-loss.md#does-capacity-alone-give-the-fourth-verdict) leaves three. No bit preserves all differences between readings. | [Exhaustive check](../../tests/test_research_translation_loss.py) |

The [study of shared witnesses](masked-consensus.md#what-do-the-phrase-answers-conceal)
asks whether a change of sources would be apparent in the answers.
The result depends on what we credit the creed with saying
[about worship](masked-consensus.md#what-if-the-editor-omits-shared-worship)
and [how we read Gregory and Leo](masked-consensus.md#when-does-the-second-question-matter).

### Premises and rules

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Which premise has gone missing from Cyril’s argument?](grant-bundles.md) | With the phrase answers in hand, adaptive questioning takes four more questions if the Marian title is inferred and five if granted directly. | [Omission test](../../tests/test_inquiry_grant_bundles.py) |
| [How many ways can a document be reconstructed from its consequences?](alternative-grants.md) | Exact closure has a least basis. For phrase answers, six extra questions restore one across all 22 fragments. | [Reconstruction test](../../tests/test_inquiry_alternative_grants.py) |
| [How many kinds of missing evidence give the same OPEN verdict?](unknown-reasons.md) | Four kinds become five when additions need direct attestation. With one common choice of allowed premises, route counts and one question about suffering at Nestorius recover every minimal route. | [Completion and recovery test](../../tests/test_inquiry_unknown_reasons.py) |
| [Which conclusions change if silence counts as denial?](negation-policy.md) | Denying before inference puts 15 inferred affirmations in conflict and supplies a new argument for union without fusion or division in four fragments. | [Timing and minimal premises](../../tests/test_inquiry_negation_policy.py) |
| [How far can a missing premise go unnoticed?](failure-locality.md) | One withdrawal can cost three signs. Five pairs of individually silent withdrawals change recorded answers. | [Withdrawal test](../../tests/test_inquiry_failure_locality.py) |
| [Do the dialogues reveal every rule?](minimal-rule-set.md) | 18 of 61 rules suffice and are necessary. Four pairs emerge on unasked questions. | [Exhaustive check](../../tests/test_inquiry_minimal_rule_set.py) |
| [Can withdrawing a grant change the answer to “one will”?](question-order.md) | Reading and clearing Cairo commute. In 252 pairs two discharges are needed to reveal a difference. | [Order test](../../tests/test_inquiry_question_order.py) |

### Disagreement

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Who endorses prior absence?](attribution.md) | Shared and pooled verdicts divide nine assignments into six classes. | [Exhaustive check](../../tests/test_research_attribution.py) |
| [Does one supplier per sign preserve disagreement?](voice-compression.md) | Of 169 choices, 52 preserve pooled BOTH and 52 preserve opposition between speakers. Only 34 preserve both tests. | [Withdrawal test](../../tests/test_inquiry_voice_compression.py) |
| [How many speaker choices identify a clash?](voice-cost.md) | Three fixed pair questions suffice with exclusive grants, nine with sharing. | [Exhaustive check](../../tests/test_inquiry_voice_cost.py) |
| [Does a smallest repair preserve agreement?](sign-repair.md) | Under an exclusive reading of John, both, one or neither of two minimum withdrawals can preserve agreement across the four clashing pairs. With a hypothetical third speaker denying procession from the Father, recording that relation separately reduces three minimum repairs to two. | [Repair test](../../tests/test_inquiry_sign_repair.py) |

### Pooling evidence

The [criterion for sharing premises](theory.md#when-is-a-particular-comparison-safe)
differs from the one for [pooling whole documents](hidden-bridges.md#what-the-singletons-establish).
When even the names differ, the last two studies compare
[relational patterns](../patterns/README.md) that the texts have
in common.

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Can naming the Father carry the inference to Florence?](extra-axiom.md) | The Son’s participation takes two edits in the trial. No acyclic extension retaining the projections can make the Father premise necessary for joint origin. | [Bridge test](../../tests/test_inquiry_extra_axiom.py) |
| [Which distinctions must a report preserve?](theory.md) | Equal closures suffice for pooling. Intersecting premises can reveal a difference. | [Structural checks](../../tests/test_structures.py) |
| [Can three documents establish what every pair misses?](hidden-bridges.md) | All 177 minimal signed supports are singletons. | [Exhaustive check](../../tests/test_research_hidden_bridges.py) |
| [Can a third fragment distinguish two tied witnesses?](silent-pairs.md) | No split in 780 comparisons. | [Exhaustive check](../../tests/test_research_silent_pairs.py) |
| [How much must each speaker report for the pooled Marian title?](minimal-pool.md) | With direct birth allowed, each speaker needs 8 messages for the unrestricted verdict, 10 for the displayed birth route and 16 for all available routes. Allowing denial independently raises the verdict minimum to 16. When both solo answers are OPEN, 7 messages suffice and are necessary. With public grant counts the minimum falls to 3 for CID and 4 for CIDW. | [Exhaustive check](../../tests/test_inquiry_minimal_pool.py) |
| [Do two natural wills imply two operations?](count-bridges.md) | With two slots, a surjection from operations to wills suffices. With three, even surjections both ways can fix the number while leaving three ways to assign the operations. | [Map and omission tests](../../tests/test_inquiry_count_bridges.py) |
| [Which names force a fourth vertex?](preserving-forks.md) | In the original alignment the Spirit alone fixes the witness. Adding either Father or Son forces four vertices. With apartness even the unnamed product needs nine. | [Partial names and alignments](../../tests/test_inquiry_preserving_forks.py) |
| [Can named endpoints reveal when two paths fall out of step?](synchronous-paths.md) | The six alignments expose all 12 losses among the three acyclic graphs. With a two-cycle and an inward fork, every named atom agrees yet a common successor disappears. Two identical two-cycles agree on all existential conjunctions. | [Path and alignment test](../../tests/test_inquiry_synchronous_paths.py) |

## What can a reader recover from a damaged record?

Suppose we find a copy of the answers to a question about Christ.
The heading “one nature” survives, but the answer from the Cairo
statement of 2014 is missing. The editor withheld one premise.
At Vincent of Lérins and the council of 681 the copy reads OPEN.
Can we tell whether the reader asked about fusion or about an
exact count of one nature?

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
contain `Vincent14`, `681`, `2014`, and either `451` or `553`.
We need the first three because a common withdrawal and a missing
answer could each cost us one of them. The fourth distinguishes
union from fusion if Vincent’s denial is withheld and Cairo’s
answer is lost. Even full disclosure cannot shorten a list chosen
in advance.

For “one will”, even full disclosure can leave us with no way to
recover the reading. Only the council and Cairo distinguish the
two senses. Once 681 loses `count(naturalwills,two)`, erasing
Cairo removes the last difference. Could we recover it by
[asking about two wills as well](error-correction.md#does-recording-both-will-questions-help)?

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

The [study of questions](minimal-questions.md#when-only-the-family-is-known)
asks how far we can shorten a list of witnesses if we already know
which family of phrases the reader had in mind. Two other trials
allow [one wrong answer](minimal-questions.md#one-wrong-verdict)
or narrow the inquiry to [four possible claims](minimal-questions.md#what-if-only-four-claims-matter).

[Historical essays](../history/README.md) · [Case studies](../studies/README.md) · [Guide to Casaubon](../README.md)
