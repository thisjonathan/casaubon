# Comparing arguments

Suppose a reader has written “opposed” beside “one nature”
in a list of answers from the Second Council of Constantinople
(553). Did the reader take the council to deny that Christ had
exactly one nature, or to deny that his humanity and divinity
had fused? On our reading the council rejects both claims.
A writer who counts one nature but rejects fusion would disagree
with the council about the number alone.

The [introduction to modelling disputes](first-reading.md) shows
how a speaker’s reply can tell us what the speaker meant to count.
The [mathematical introduction](what-survives.md) asks how much of
an argument we can recover when only the conclusions survive.
After the guide to the studies below, we return to “one nature”
to see whether the other entries in a damaged list can tell us
which question the reader asked.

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

In the tables below, each question leads to a study. The last
column gives the evidence or the calculation behind the finding.
The [document index](../../sources/README.md#reading-order) identifies
the 22 witnesses in the reference edition. We call each affirmation
or denial that we accept as a starting premise a *grant*. A document’s
grants together with everything that follows from them under our
rules form its *closure*.

### Evidence and interpretation

In his Twelfth Anathema, Cyril of Alexandria asks his readers to
confess that the Word suffered in the flesh. The Word is the Son
of God, whom Cyril identifies with Jesus Christ. Gregory of
Nazianzus calls Christ *capable* of suffering in the flesh. Does
his Letter 101 also affirm that Christ suffered?

Elsewhere in the letter Gregory calls for worship of “the crucified”.
To use those words as evidence for the event, we have to identify
the crucified one as the Word and supply “in the flesh” from the
other passage. In Casaubon’s reference edition we count Gregory
alongside Cyril as a witness to the Word’s suffering in the flesh. If we
withhold that judgment, the two writers lose a shared premise.

The study of [shared proofs](editorial-invariance.md#two-ways-to-lose-the-same-agreement)
asks how these choices affect [the number of witnesses needed](editorial-invariance.md#why-the-price-of-losing-a-witness-rises)
to distinguish rival readings after one witness is lost. The same
study considers a [hypothetical argument linking Gregory and Vincent](editorial-invariance.md#what-can-a-pool-still-reveal)
of Lérins. Could Gregory’s insistence on Mary’s title as Mother of
God and Vincent’s account of union together warrant counting one
subject in Christ?

The [passage index](../../sources/_editions/index.md) gives the local
evidence for a [comparison of editions](../../sources/_editions/comparison.md).
In a second, parallel edition we revise the premises we take
from four documents. Our more cautious reading of [Gregory’s language](../../sources/_editions/gregory.md) withholds
both the affirmation that the Word suffered in his humanity and
the denial that he suffered in his divinity. In the dialogue,
the reader who has only Gregory’s letter can no longer establish
that Christ suffered in his humanity.

At the Second Council of Constantinople (553), the event is already
in view. Anathema 3 speaks of “the sufferings which he voluntarily
underwent in the flesh”. If we take [the council’s pronoun](../../sources/_editions/council.md)
to refer to the child identified as the Word in the surrounding
account, we can credit the council with the premise that the Word
suffered in the flesh. This adds a premise without changing what
we can conclude. Our rules already let us infer suffering from
the Word’s crucifixion in the flesh in Anathema 10.

The last two replacements concern [parallel clauses](../../sources/_editions/parallel.md)
at the Third Council of Constantinople (681) and in the Catholic–Assyrian
declaration of 1994. In each record the parallel edition adds four
denials, excluding fusion, change, division, and separation. Both
records already affirm union, so each now also establishes union
without fusion or division.

Counting each starting premise, or *grant*, once per document,
we gain nine and lose two. If we include everything we can infer
from those premises, the two later texts gain five conclusions
apiece, Gregory loses two, and the council of 553 retains exactly
the same conclusions. The
[source notes](../../sources/_editions/evidence.md) explain the limits
of these reconstructions from local excerpts and context notes.

Which agreements can we trace in the Greek and Latin catalog
alone? In the reference edition we can join Cyril, Gregory,
and the council of 553 in a triangle by looking for shared proofs
of either suffering or Mary’s title. We can also ask about
Christ’s human mind in place of the title.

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

Could two readers of Cyril of Alexandria’s Twelfth Anathema make
the same argument for Christ’s suffering? One keeps only Cyril’s
affirmation that Christ suffered in the flesh. The other keeps only
the next clause, which affirms crucifixion in the flesh, and
infers suffering from it. They agree, yet share no premise for their conclusion.

In the [atlas](../atlas.html) we can follow a [passage into a proof](../visualize.md#from-the-passage-to-a-comparison)
and see how changing one premise can affect [which proofs travel together](agreement-topology.md#which-proofs-travel-together).
Even if two writers attest the crucifixion, we can still ask
[who accepts the inference](theory.md#what-if-the-inference-itself-is-in-dispute)
from crucifixion to suffering.

With three writers, each pair might share a different proof.
So [when do pairwise proofs suffice](common-ground.md#when-do-pairwise-proofs-suffice)
to establish agreement across the group? The answer can depend
on whether we are comparing [affirmations or denials](common-ground.md#why-do-all-the-denials-survive).
The 22 documents give us 231 pairs of witnesses. Counting each
affirmation or denial as a separate *sign*, we find 65 signs
among the premises and their consequences. For each of the 2,080
pairs of signs we can join witnesses who share a proof of either
one. A loop in the resulting diagram can reveal where we have
to change arguments to get from one witness to the next.

| Question | Finding | Reproduction |
| --- | --- | --- |
| [What can a triangle of agreements tell us?](agreement-topology.md) | Only two of 2,080 unions have nonzero first cohomology. The same cycle generates both and survives in the union of all three assertions. | [Independent calculation](../../tests/test_agreement_topology.py) |
| [When does agreement survive intersecting grants first?](common-ground.md) | 18 of 231 pairs lose agreement on at least one sign. Four losses share a final rule. | [Exhaustive check](../../tests/test_inquiry_common_ground.py) |
| [What can a surviving verdict hide?](shadowed-proofs.md) | 513 losses leave the verdict intact. In 25 even the minimal supports survive. | [Exhaustive check](../../tests/test_inquiry_shadowed_proofs.py) |
| [Can every source of agreement change?](masked-consensus.md) | Exactly 2, 7 or 9 common signs can survive complete replacement with unchanged pooled answers. The Passion needs sharing in at least one record, joint origin in both. | [Support test](../../tests/test_inquiry_masked_consensus.py) |

<details>
<summary>How five readings affect one circuit of agreement</summary>

The [geometry study](agreement-topology.md) follows a circuit joining
Cyril’s Twelfth Anathema, Gregory of Nazianzus’s Letter 101, and
the Second Council of Constantinople (553). We draw a side between
two witnesses if their shared premises establish that the Word,
God’s Son, suffered in his humanity, that he had a human mind,
or that Mary bore the child in his humanity.
One proof common to three witnesses fills their triangle.
The circuit is *absent* if a side is missing and a *boundary* if
it bounds a sum of filled triangles. Otherwise an intact circuit
is *nonzero*. We count independent loops over the two-element
field, so sides shared by two triangles cancel.

The first two columns of results require common proofs. The last
two allow different proofs of the same conclusion. Each count covers
all 22 witnesses. We track the named circuit separately.
“Short XII” keeps Cyril’s crucifixion clause alone. Adding Anathema 3 gives
the council a direct premise about suffering. “Both edits” combines
those changes. “Capacity only” changes Gregory alone, withholding
just the premise that Christ suffered in his humanity. The parallel
edition also withholds the denial of suffering in divinity.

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

Why might the Second Council of Constantinople (553) oppose
“one nature”? On our reading the council rejects a fusion of
Christ’s humanity and divinity and counts two natures. The
Cairo statement of 2014 rejects fusion but leaves the count open.
If a reader put the same question to both texts and recorded
opposition in both cases, we could identify the question as
one about fusion.

The dialogues compare readings of seven phrases. For instance,
*one will* and *two wills* can refer to natural faculties or personal
wills. For each reading we ask which of two signs, affirmation
and denial, follow from the selected passages under our rules.
Affirmation alone gives SUPPORTED, denial alone gives OPPOSED,
both signs give BOTH, and neither gives OPEN.

If Cairo’s answer goes missing, we need another witness.
The [minimum selection](witnesses.md#why-two-become-five) depends
on which losses we want the list to withstand. In the
[worked comparison below](#what-can-a-reader-recover-from-a-damaged-record)
we also lose the note identifying the premise an editor withheld
before the reader recorded any answers.

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Do the same witnesses suffice across readings?](observations.md) | Withhold crucifixion at 553 and a distinction about suffering disappears there. One list covering baseline and every single omission at 553 takes three documents. | [Observation tests](../../tests/test_observations.py) |
| [Which witnesses distinguish the readings?](witnesses.md) | Two minimal pairs, but eighteen minimal selections that survive one loss. | [Exhaustive check](../../tests/test_research_witnesses.py) |
| [How many wrong verdicts can obscure the identity of a reading?](error-correction.md) | Only the two will phrases can be confused by one wrong verdict. All seven survive one known erasure. | [Exhaustive check](../../tests/test_inquiry_error_correction.py) |
| [Can an adaptive examiner distinguish readings with fewer witnesses?](minimal-questions.md) | One question for a known phrase. For a hidden claim, three adaptive questions or five fixed. | [Exhaustive check](../../tests/test_inquiry_minimal_questions.py) |
| [Which distinction is easiest to lose?](fragile-readings.md) | With shared evidence, will and fusion versus number each cost three grants. Cairo §8 supplies both will counts, so two passages suffice for will while fusion versus number takes three. Independent accounts still tie at two withdrawals on one side and one on the other. At [Cyril12](fragile-readings.md#two-proofs-in-one-confession) one passage supplies two proofs of the same answer. [Withholding crucifixion alone](fragile-readings.md#when-can-a-withdrawal-expose-a-difference) distinguishes the full reading from one that grants only crucifixion, though no whole passage can. | [Grant and passage costs](../../tests/test_inquiry_fragile_readings.py) |
| [Can one bit preserve a disagreement?](translation-loss.md) | For a fixed question, common assertions alone pick out the same unique test as common denials. Exactly one sign must follow for a yes. [Asserting two personal wills](translation-loss.md#what-changes-when-a-asserts-two-personal-wills) makes the claim of one personal will OPPOSED at `681` and BOTH at `2014`. When the target varies, [one objection per document](translation-loss.md#does-one-objection-per-document-suffice) can yield all four verdicts on human suffering. [Withholding Gregory’s event grant](translation-loss.md#does-capacity-alone-give-the-fourth-verdict) leaves three. No bit preserves all differences between readings. | [Exhaustive check](../../tests/test_research_translation_loss.py) |

Can the same answers conceal a change of sources? The [study of shared witnesses](masked-consensus.md#what-do-the-phrase-answers-conceal)
considers two readers who consult separate documents. For each
shared conclusion we list every document in their collections
that could establish it alone. If we replace all those sources
while preserving exactly what the readers agree on, some conclusion
they can reach together must change. Yet the seven dialogue phrases
can miss the change even if we question the readers separately
as well as together. Which further question reveals it depends
on what we credit the creed of 381 with saying
[about worship](masked-consensus.md#what-if-the-editor-omits-shared-worship)
and [how we read Gregory and Leo](masked-consensus.md#when-does-the-second-question-matter).

### Premises and rules

In his second letter to Nestorius, Cyril of Alexandria calls Mary
Mother of God. In our reference edition we leave the title to
be inferred. Cyril identifies the child born of Mary with the
Word, the Son of God. On that reading Mary bore the Word in his
humanity. To infer the title we need one further premise, that
the Word is God.

If we lose the premise about the Word’s divinity, the title
becomes OPEN. Under our rules the remaining passages establish
neither the title nor its denial. An editor who records Cyril’s
use of the title as a premise in its own right, a *grant*, can
still establish it. Could we tell from the answers alone which
premise had gone missing?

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

In his letter to Eusebius, Arius mentions the claim that the
Son of God did not exist before he was begotten. The bishops at
Nicaea quote the claim in their closing condemnations. We take
Arius to be speaking for himself here, having finished reporting
an opponent’s teaching. On that reading Arius affirms the Son’s
prior absence and the bishops deny it.

A record that pools the affirmation and denial gives us BOTH.
If we lost the names, how could we rule out a single speaker
supplying both signs?

Withdrawing a premise can settle a clash at the cost of an
agreement. Suppose one reader takes John 15:26 to say that the
Holy Spirit proceeds from the Father alone. Another includes
the Son. If the first reader withdraws the entire premise, can
both still affirm procession from the Father?

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Who endorses prior absence?](attribution.md) | Shared and pooled verdicts divide nine assignments into six classes. | [Exhaustive check](../../tests/test_research_attribution.py) |
| [Does one supplier per sign preserve disagreement?](voice-compression.md) | Of 169 choices, 52 preserve pooled BOTH and 52 preserve opposition between speakers. Only 34 preserve both tests. | [Withdrawal test](../../tests/test_inquiry_voice_compression.py) |
| [How many speaker choices identify a clash?](voice-cost.md) | Three fixed pair questions suffice with exclusive grants, nine with sharing. | [Exhaustive check](../../tests/test_inquiry_voice_cost.py) |
| [Does a smallest repair preserve agreement?](sign-repair.md) | Under an exclusive reading of John, both, one or neither of two minimum withdrawals can preserve agreement across the four clashing pairs. With a hypothetical third speaker denying procession from the Father, recording that relation separately reduces three minimum repairs to two. | [Repair test](../../tests/test_inquiry_sign_repair.py) |

### Pooling evidence

Suppose one writer tells us that Mary bore the Word, God’s Son,
in his humanity and another that the Word is God. Together they
give us grounds to call Mary Mother of God. To show that both
writers could make that argument, we would need both premises
from each. This is why
the [criterion for sharing premises](theory.md#when-is-a-particular-comparison-safe)
differs from the one for [pooling whole documents](hidden-bridges.md#what-the-singletons-establish).
In any pool of whole documents from the 22 in the reference
edition, each affirmation or denial already follows from one
document in the pool.

How much must speakers report when we divide the evidence for
Mary’s title between them? The child’s human birth from Mary (C)
and his identity with the Word (I) establish the Word’s human
birth (W). To infer the title we also need the Word’s divinity (D).
The study compares the three premises C, I, and D (CID) with
the same three plus the option of granting W directly (CIDW).

The last two studies ask what [relational patterns](../patterns/README.md)
two accounts can share even when the names differ. For instance,
if we draw arrows from the Father to the Son and to the Spirit
to represent their origins, can we find the same fork in a
second account?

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

Suppose a reader chose one meaning of “one nature” and recorded
what followed from each of 22 documents taken separately. The
heading survives in our copy, but we have lost the reader’s gloss.
Did the reader ask whether Christ’s divinity and humanity fused,
or whether Christ had exactly one nature?

Beside Vincent of Lérins and the Third Council of Constantinople
(681) we find OPEN. Each entry tells us that neither the claim
the reader chose nor its denial follows from the selected passages
under our rules. Beside the Cairo statement of 2014 we find a blank.
The blank tells us only where an answer is missing. The surviving
entries may still tell us what could have stood there.

We know the editor withheld one premise before the reader began,
but the note identifying it is lost. To see why the note matters,
we first compare two complete lists of answers and ask what a
copyist could obscure. Then we can ask which lists the editor’s
choice could have produced.

## How many differences must survive?

If a copyist leaves one answer blank, can we still tell which
meaning a reader gave a disputed phrase?
For each reading we fix the premises assigned to each document and
list the answers. We count a document once if the answers differ in
affirmation, denial, or both. If the 2014 Cairo statement alone
distinguishes the readings, losing its answer makes the copies
indistinguishable. If two witnesses distinguish them, at least
one difference survives any single loss.

This is the principle behind [witness selection](witnesses.md).
To distinguish every pair of readings both initially and after
any one deletion, we need at least two differences per pair,
and two suffice. We include the initial comparison because an
empty list has no document to delete and would otherwise pass.

A blank shows us where the loss occurred. A wrong answer can
pass for an accurate copy. Suppose exactly two
witnesses distinguish the readings and a copy agrees with the
first reading at one witness and the second at the other. Everywhere
else the copy agrees with both. Each reading fits the copy if
we allow one mistake. A third difference rules out this
explanation, since a single mistake in each account can explain
at most two differences.

In [Separation.agda](../../agda/Separation.agda),
`ResilientObservations.Deletion.classification` establishes the
deletion result when equality of document keys is decidable.
With decidable reading equality, `uniqueReading` shows that three
differences suffice to correct one mistake.

What if we are unsure which premises the editor assigned to each
document? The [error correction study](error-correction.md) extends
the argument beyond those Agda results. We fix a finite selection
of documents, at least two readings, and a nonempty finite family
of possible assignments of premises to documents. An *account*
pairs a reading with one assignment used throughout the list.

A reliable editorial note can restrict the choices. If it names
the premise withheld, both accounts must omit that premise from
the same document. Without the note, we can try a different
omission for each reading.

Among all allowed pairs of accounts for different readings, let D
be the smallest number of documents on which their answers differ.
We can always recover the reading with at most e marked erasures
and t wrong entries elsewhere exactly when **D > e + 2t**.
The blanks can hide at most e differences. Each account can
explain away at most t others as mistakes, so above the bound
the two cannot fit the same copy.

If the bound fails, we can construct a copy that fits both. For a
closest pair we leave min(e, D) differences blank. At most 2t
differences remain, so we can divide them into two sets of at most
t each. We copy one account on the first set and the other on the
second, keeping every entry where they agree. Each account now
requires corrections only on the set copied from its rival.

## What if the copy omits the editor’s decision?

A reader recorded each document’s answer to “one nature”. Was
the reader asking whether Christ’s humanity and divinity fused
or whether Christ had exactly one nature? We know the editor
withheld one premise before the reader began. The note identifying
it is missing, and so is the answer for the Cairo statement of 2014.

In the reference edition just three documents distinguish fusion
from an exact count of one nature. Vincent of Lérins and [Cairo §§4–5](../../sources/07-wills/case.json) deny fusion
while leaving the number open. The Third Council of Constantinople
(681) counts two natures, ruling out exactly one, and leaves
fusion open.

Yet beside both Vincent and the council of 681 our copy reads OPEN.
Neither the claim the reader chose nor its denial follows from
either fragment under our rules. Which missing premise could
account for those two entries?

If the editor tells us which premise was withheld, we remove it
from the same document for both readings. Since we read each
document separately, that can cost us at most one of the three
differences. Even after we lose Cairo’s answer, at least one
other witness still distinguishes the readings.

Without the note, each reading can suggest a different omission.
The local gloss of [Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301)
renders *non confundendo* as “without confusion”. The
[Vincent14 mapping](../../sources/05-chalcedon/case.json#L28-L37)
takes these words to deny fusion in the technical sense (`!fusion`).
A more cautious editor might retain Vincent’s description of union
while withholding that identification. At [`681`, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15),
the premise `count(natures,two)` excludes an exact count of one.
We omit that count only as a hypothetical test of what the record
can lose. The comparison relies on local evidence.
[The Latin Library](https://thelatinlibrary.com/vicentius.html)
and the [council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
are listed for attribution and remain unconsulted.

For fusion to be OPEN at both witnesses, the editor must have
withheld Vincent’s denial. For the number to be OPEN at both,
the editor must have withheld the council’s count. Either choice
uses up the one omission, leaving Cairo’s premises intact.
Cairo denies fusion (OPPOSED) and leaves the number open (OPEN).

| Explanation | Vincent14 | 681 | 2014 |
| --- | --- | --- | --- |
| Fusion without Vincent’s denial | OPEN | OPEN | OPPOSED |
| Number without the council’s count | OPEN | OPEN | OPEN |

Of the 22 documents, the table accounts for three. Chalcedon (451)
and Constantinople II (553) both deny fusion and count two natures,
so both accounts give OPPOSED at each council. The remaining
seventeen documents give OPEN on both readings. Only Cairo’s
missing answer could have told the two accounts apart.

A note saying whether the editor kept Vincent’s denial would
resolve this case. But suppose we lose Vincent’s answer instead.
The account for fusion now omits Cairo’s denial, while the numerical
account still omits the council’s count. Both give OPEN at Cairo
and the council. Both keep Vincent’s denial, so a note about
Vincent no longer helps.

Would a note about the council’s count always suffice? We now
include a third reading of “one nature”, union without fusion or
division. The reference edition assigns 114 premises, or grants,
to the 22 documents. The editor may now keep all 114 or withhold
any one of them. That gives 115 assignments for each reading.
For each of the three pairs of readings we compare all
115 × 115 pairs of assignments across the 22 documents. Only the
two cases just described can produce identical copies after one
answer goes missing. In both cases only the numerical account
omits the council’s count. A note saying whether `681` lost
`count(natures,two)` resolves both.

Suppose we must choose our witnesses before that note arrives.
How many do we need if any one answer can go missing? The
[minimum lists](minimal-questions.md#how-much-must-the-editor-disclose)
contain `Vincent14`, `681`, `2014`, and either `451` or `553`.
Only the first three distinguish fusion from number in the
reference edition. If we chose just two of them, a common
withdrawal could remove one difference and a blank the other.

To see why we need a fourth witness, suppose both accounts omit
Vincent’s denial and we lose Cairo’s answer. This time we compare
fusion with union without fusion or division. Vincent and the
council of 681 now give OPEN on both readings. Of the remaining
witnesses, only 451 and 553 support that qualified union while
opposing fusion. In each example the rivals omit the same
premise. Naming it would leave both accounts possible, so even
full disclosure cannot shorten a list chosen in advance.

For “one will”, even full disclosure can leave us with no way to
recover the reading. Was the reader counting natural faculties
or asking whether Christ has one personal will? Only the council
of 681 and Cairo distinguish the two senses. Both count two
natural wills, but only Cairo affirms one personal will. Once
we withhold the council’s count of two natural wills,
`count(naturalwills,two)`, both readings give OPEN at 681.
Erasing Cairo’s answer removes the last difference. Could we recover it by
[asking about two wills as well](error-correction.md#does-recording-both-will-questions-help)?

<details>
<summary>Distances for all eleven comparisons and the offline check</summary>

Five of the seven dialogue phrases have two readings each. Each of the
two nature phrases has three readings and hence three pairs to
compare. That gives eleven comparisons in all.

The [withdrawal study](error-correction.md#which-withdrawals-reduce-the-correction-radius)
finds seven of 114 withdrawals that reduce the number of errors a
reader can correct. Three affect both nature phrases and four affect
suffering. For instance, we take Leo’s Letter 28 §V and Cyril’s
Twelfth Anathema to support suffering in the flesh. Only Cyril
states it directly, so only his record retains that answer when
we withhold crucifixion. The
[ambiguous copies](error-correction.md#which-copies-fit-two-readings-after-each-withdrawal)
in that study assume a common withdrawal. The table below shows how
far the minimum distance can fall across all 22 documents when we
relax that assumption. Each entry counts documents where the
answers differ. Registered uses the reference edition. Reported
takes the minimum over the unchanged edition and all 114 single
withdrawals, with the same choice for both readings. Hidden takes
the minimum over all 115 × 115 ordered choices, including those
where the rivals agree.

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
For “one will” both columns already show 1. Even perfect knowledge
of the withdrawal cannot replace the last distinguishing answer.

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
