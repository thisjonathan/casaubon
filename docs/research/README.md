# Research questions across the collection

[The type system](../language.md) · [Historical sequence](../history.md) · [Document keys](../../sources/README.md#reading-order)

Can a reader recover the chosen sense of “one nature” from an otherwise
accurate copy of all 22 answers with Cairo’s entry missing?
**Yes if the editor identifies the one grant withheld.
No in general if the editor leaves that choice unrecorded.** The same
21 surviving answers can then describe fusion or an exact count.

## How many differences must survive?

[Witness selection](witnesses.md) and [error correction](error-correction.md)
ask the same question at different thresholds. Each selected document
is closed separately under the signed rules. For one known phrase, a
reading gives a vector of verdicts, one per distinct key. A coordinate
records both signs. OPEN means neither follows in this fragment and
counts as an answer. An erasure leaves a known gap.

The nearest theorem is
[ResilientObservations.Deletion.classification](../../agda/Separation.agda).
With decidable key equality, initial separation together with survival
of any one key loss is equivalent to two distinct witnesses per pair.
Initial separation matters for the empty selection. In the same module
`uniqueReading` gives uniqueness with three witnesses per pair and at
most one error, assuming decidable reading equality.

**A common criterion.** Fix a finite selection and a nonempty finite
family of admissible mappings. For a phrase with at least two readings,
compare explanations that give different
readings of the same phrase. When the mapping is reported, rivals must
use the same mapping. When it is hidden, each rival may use any one
admissible mapping for its entire record. Let D be the least number of
unequal coordinates over these comparisons. Recovery of the reading
from every possible copy with at most e marked erasures and t arbitrary
substitutions elsewhere is possible exactly when **D > e + 2t**.

Indeed, two explanations of one copy agree outside the blanks and
their two sets of errors. Conversely, suppose D ≤ e + 2t. Blanking
min(e, D) differences of a closest pair leaves at most 2t differences.
A copy can take one original’s answers on up to t of these and the
other’s on the rest, retaining all agreements. Both fit. This finite
argument extends the fixed-table cases above. It leaves the identity
of the mapping unresolved. The mixed bound and hidden mappings are paper arguments
outside the Agda proofs.

At the registered mapping D ≥ 1 for all eleven within-phrase comparisons
requires just two well-chosen documents. D ≥ 2 requires five.
The [observation study](observations.md) asks for D ≥ 1 uniformly over
the baseline and single omissions at `553` with a common mapping for
each comparison. Withholding the crucifixion grant in anathema 10 loses
the distinction on suffering and raises the minimum to three. Even a
selection that works for every reported mapping needs a further check
when the mapping is hidden.

## What if the copy omits the editor’s decision?

In [Vincent of Lérins, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301),
the catalog gloss renders *non confundendo* as “without confusion”.
The [Vincent14 mapping](../../sources/05-chalcedon/case.json#L28-L37)
takes this as the technical denial `!fusion`. A cautious reader could
retain the description of union without making that identification.
At [`681`, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15),
`count(natures,two)` rules out one by exact-count exclusion. Omitting
this count is a stress test of the record. Only local evidence was
consulted. [The Latin Library](https://thelatinlibrary.com/vicentius.html)
and the [council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
identify sources and were not consulted.

Fusion and number differ at exactly `Vincent14`, `681` and `2014`.
More generally, a registered distance d falls no lower than d − 1
under a common withdrawal, since only one key can change. With hidden
choices the lower bound is d − 2, since each rival can change one key.
Both bounds are sharp here. Withholding Vincent’s denial alone removes
one difference. Two rival accounts can each lose a different witness.

| Explanation | Vincent14 | 681 | 2014 |
| --- | --- | --- | --- |
| Fusion without Vincent’s denial | OPEN | OPEN | OPPOSED |
| Number without the council’s count | OPEN | OPEN | OPEN |

Both give OPPOSED at `451` and `553` and OPEN at the other seventeen
keys. Erasing [Cairo §§4–5](../../sources/07-wills/case.json) now makes
the records identical. Neither explanation withdraws two grants.
Vincent’s words stay fixed. What changes is whether a copy can identify
the reading without a record of the editorial decision.

The [withdrawal study](error-correction.md#which-withdrawals-reduce-the-correction-radius)
finds seven of 114 withdrawals that lower a correction radius. Three
affect both nature phrases and four affect suffering. Leo and Cyril
both support suffering in the flesh, but only Cyril retains that answer
without crucifixion. Its [ambiguous copies](error-correction.md#which-copies-fit-two-readings-after-each-withdrawal)
assume the same withdrawal on both sides. The missing comparison is
between different choices. Here each column gives distances on all
22 keys. Reported takes the minimum across the baseline and all 114
single withdrawals. Hidden allows all 115 × 115 ordered choices,
including agreement.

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

The [offline check](../../tests/test_foundations_synthesis.py) recomputes
signed closure in rounds, compares distinct records for the hidden
minimum and deletes Cairo directly under every common choice as a control.

```sh
python3.12 -B -m unittest tests.test_foundations_synthesis
```

## Which changes to the observation matter?

What counts as one copying error? When a reader
[records both will questions](error-correction.md#does-recording-both-will-questions-help)
in one fixed sense, the 44 answers have distance 4 and correction radius 1.
The 22 document pairs have distance 2 and correction radius 0.
In the order (one will, two wills), a copy might show
`681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED).
The council fits the natural reading and Cairo fits the personal reading.
If one pair was copied wrongly, either reading could be the original.
The other twenty fragments leave both questions open.

The [original exchange](../../sources/07-wills/dialogue.txt) and its
[eight-move reduction](error-correction.md#two-ways-to-get-the-same-record)
start with no local grants or readings. Both speakers share `681`.
Only B adds Cairo. The four replies to “one will” are AMBIGUOUS,
OPPOSED, OPEN and SUPPORTED. The distance calculation instead observes
each key alone. [OneWill.certified](../../agda/Separation.agda)
checks the separate one-will verdicts against the specified contexts.

[Translation loss](translation-loss.md) changes which answers count as
equal. [Adaptive questions](minimal-questions.md) let the next coordinate
depend on the last answer, so a fixed selection does not give a lower
bound on tree depth. [Attribution](attribution.md) changes the unknown
itself. Swapping the two voices preserves shared and pooled answers
about prior absence. A named witness can break that symmetry.

## Why does pooling need a different theorem?

[Hidden bridges](hidden-bridges.md) asks who can prove a sign together.
The [closure theorem](theory.md#one-theorem-about-all-selections) applies
because for every registered rule some premise has all its individual
suppliers among the head’s suppliers. Thus pooling whole documents takes
the union of their consequences. This explains both the 177 singleton
supports and [silent pairs](silent-pairs.md). Equal verdicts on fixed
queries remain equal after taking coordinatewise OR with any common
document selection. The latter conclusion goes beyond the 780 comparisons.
The [theory study](theory.md) and its [checks](../../tests/test_structures.py)
also show how a hypothetical rule about worship and creaturehood can
invalidate this union law while preserving every individual closure.

Splitting grants among speakers breaks that argument. A speaker with
the child’s birth and an empty speaker both leave Mary’s title OPEN.
Adding identity and divinity proves the title only in the first case.
[Minimum reports](minimal-pool.md) must therefore distinguish what
a partner can complete. [Common ground](common-ground.md) asks about
intersection instead. John grants procession from the Father directly
and Augustine can derive it from joint origin. Their agreement survives
comparison of consequences but disappears on intersecting grants first.
Neither calculation decides whether *unum principium* warrants the
[contextual reading](observations.md#a-family-of-mappings-for-augustine).
A signed denial also differs from a constructive proof excluding a
derivation. Agda checks the specified contexts, leaving the historical
choice of grants to the reader.

## Investigations

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Which witnesses distinguish the readings?](witnesses.md) | Two minimal pairs, but eighteen minimal selections that survive one loss. | [Exhaustive check](../../tests/test_research_witnesses.py) |
| [Can an adaptive examiner distinguish readings with fewer witnesses?](minimal-questions.md) | One question for a known phrase. For a hidden claim, three adaptive questions or five fixed. | [Exhaustive check](../../tests/test_inquiry_minimal_questions.py) |
| [How many wrong verdicts can obscure the identity of a reading?](error-correction.md) | Only the two will phrases can be confused by one wrong verdict. All seven survive one known erasure. | [Exhaustive check](../../tests/test_inquiry_error_correction.py) |
| [Can one bit preserve a disagreement?](translation-loss.md) | Asking whether exactly one sign follows preserves fixed-question distinctions under a common denial or assertion. [Asserting two personal wills](translation-loss.md#what-changes-when-a-asserts-two-personal-wills) changes two answers. When the target varies, [one objection per document](translation-loss.md#does-one-objection-per-document-suffice) can yield all four verdicts on human suffering. [Withholding Gregory’s event grant](translation-loss.md#does-capacity-alone-give-the-fourth-verdict) leaves three. No bit preserves all differences between readings. | [Exhaustive check](../../tests/test_research_translation_loss.py) |
| [Can a third fragment distinguish two tied witnesses?](silent-pairs.md) | No split in 780 comparisons. | [Exhaustive check](../../tests/test_research_silent_pairs.py) |
| [Can three documents establish what every pair misses?](hidden-bridges.md) | All 177 minimal signed supports are singletons. | [Exhaustive check](../../tests/test_research_hidden_bridges.py) |
| [When does agreement survive intersecting grants first?](common-ground.md) | 18 of 231 pairs lose agreement on at least one sign. Four losses share a final rule. | [Exhaustive check](../../tests/test_inquiry_common_ground.py) |
| [Who endorses prior absence?](attribution.md) | Shared and pooled verdicts divide nine assignments into six classes. | [Exhaustive check](../../tests/test_research_attribution.py) |
| [How much must each speaker report for the pooled Marian title?](minimal-pool.md) | 8 messages each, even with a direct birth of the Word. Allowing denial raises the minimum to 16. | [Exhaustive check](../../tests/test_inquiry_minimal_pool.py) |

These studies compare witnesses across the collection or within a case. Each
identifies a domain, a way to test an alternative explanation and a
limit on what the result establishes. The [historical studies](../studies/README.md)
take individual passages as their starting points.
