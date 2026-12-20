# Research questions across the collection

[The type system](../language.md) · [Historical sequence](../history.md) · [Document keys](../../sources/README.md#reading-order)

[When is a verdict enough to share?](theory.md) connects the studies
through closure, observations and admissible assignments. One criterion
explains why every minimal document support is a singleton. One
experimental rule breaks that property while preserving every individual
answer. [The executable checks](../../tests/test_structures.py) also
compare minimum messages and compatible choices of interpretation.

How much of the collection would we need to recover the differences
between readings of *hypostasis*, *nature*, *will* and *suffering*?
Two fragments suffice. A selection that keeps working after the loss
of any one fragment needs five. The gap depends on a curious feature
of the model. Sometimes the only way to tell two readings apart is
that a text rules out one and leaves the other open.

What happens if the editor changes a premise inside a document?
[An alternative mapping study](observations.md) identifies one grant
about crucifixion that changes the minimum selection from two to three.
It also asks which conclusions about Augustine survive two readings
of *unum principium*.

[Which withdrawals reduce the correction radius?](error-correction.md#which-withdrawals-reduce-the-correction-radius)
Seven of 114 single withdrawals do so. Three affect both nature phrases
and four affect “God suffered”. Leo and Cyril both support suffering in
the flesh, but only Cyril retains that answer without crucifixion.
The [copies that fit two readings](error-correction.md#which-copies-fit-two-readings-after-each-withdrawal)
show where one wrong answer can obscure the distinction between fusion
and number, or three can obscure the respect in which the Word suffered.

What counts as one copying error? When a reader
[records both will questions](error-correction.md#does-recording-both-will-questions-help)
in one fixed sense, the 44 answers have distance 4 and correction radius 1.
The 22 document pairs have distance 2 and correction radius 0.
In the order (one will, two wills), a copy might show
`681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED).
The council fits the natural reading and Cairo fits the personal reading.
If one pair was copied wrongly, either reading could be the original.
The other twenty fragments leave both questions open.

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
