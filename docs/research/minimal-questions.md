# Can an adaptive examiner distinguish readings with fewer witnesses?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_minimal_questions.py)

At Alexandria, [`362`, *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md),
the mapping records agreement on one essence and three hypostases.
Suppose a slip of paper records only SUPPORTED. Was the question
“one hypostasis” read as essence, or “three hypostases” read as persons?
Even [`553`, anathema 1](../../sources/06-one-nature/case.json) gives
the same answer to both.

One Latin phrase makes the difference. In [Tertullian, *Adversus Praxean*
25.1](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml),
the gloss on John 10:30 speaks of *ad substantiae unitatem*. The
[local excerpt](../../sources/catalog.json#L271) (`tertullian-unity`,
The Latin Library) and [case mapping](../../sources/02-hypostasis/case.json)
are the evidence used here. External editions were not consulted.
The editor takes unity of substance to license `count(essences,one)`.
The gloss supplies “person” for *unus*. The mapping leaves the technical
count of hypostases open. Thus `Tert25` gives SUPPORTED for the first
claim and OPEN for the second.

## What does the examiner know?

The [fixed selection study](witnesses.md) asks for one list that works
across phrases. The [error study](error-correction.md) asks about damaged
records. Here the record is accurate. Can the examiner save a question
by choosing the next fragment after seeing the last verdict? Perhaps
every useful tree can be replaced by a list of the same length.

A respondent holds one unsigned registered phrase with a fixed sense.
Each question names one of 22 keys and returns only that fragment’s verdict
on the resulting claim. Each fragment starts afresh with its mapped grants
and no local assertions. The cost is the longest path, counting each
consultation once. OPEN means neither sign follows in that fragment.
OPPOSED requires evidence for the opposite sign. AMBIGUOUS precedes
the choice of sense and never occurs as an answer in this game.

**When the phrase is given**, every optimal tree has just one question.
Each listed key works alone. Zero questions would leave at least two senses.

| Phrase | Adaptive depth | Fixed size | All optimal first keys |
| --- | ---: | ---: | --- |
| one hypostasis | 1 | 1 | 362, Tert25, 382, 553 |
| three hypostases | 1 | 1 | 362, Tert25, 382, 553 |
| one will | 1 | 1 | 681, 2014 |
| two wills | 1 | 1 | 681, 2014 |
| one nature | 1 | 1 | 2014 |
| one incarnate nature | 1 | 1 | 2014 |
| god suffered | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 |

For example, [Cairo, `2014`, §§4–5](../../sources/07-wills/case.json)
grants union and denies fusion and division. Hence the weak union
reading is supported, fusion opposed and an exact count of one nature
open. If the list must be chosen before the phrase is announced but the
decoder learns it, the familiar two pairs return, `553` with either
`681` or `2014`.

**When the phrase stays hidden**, recovering all 16 phrase–sense labels
is impossible. [Both nature phrases](../../casaubon/dialogue.py#L53)
share the same three elaborations. Identical claims give identical
answers even along an adaptive path. Recovering the **13 distinct typed
claims** is possible in three questions. A fixed list needs five.

## A tree for the lost question

The first key is `553`. Its verdict determines the next step.

- **OPEN** leads to `681`. OPPOSED identifies one natural will and
  SUPPORTED two natural wills. On OPEN, `2014` gives SUPPORTED for one
  personal will, OPPOSED for two and OPEN for suffering in divinity.
- **OPPOSED** leads to `362`. Another OPPOSED sends us to `Tert25`,
  where OPPOSED means three essences and OPEN one hypostasis counted
  as a person. If `362` gives OPEN, `2014` opposes fusion and leaves
  one nature by number open.
- **SUPPORTED** also leads to `362`. Another SUPPORTED gives the opening
  puzzle. At `Tert25`, SUPPORTED means one essence and OPEN three
  personal subsistences. If `362` gives OPEN, `2014` supports `united`
  and leaves suffering in humanity open.

No cell yields BOTH. Two questions can therefore reach at most nine
leaves. Only `553` and `2014` can start a depth-three solution.
The five keys used across this tree form one of eight smallest fixed lists.

Why can no four do? Three pairs each have just one separating key.

- One essence and three personal subsistences require `Tert25`.
- One natural will and two personal wills require `681`.
- One and two personal wills require `2014`.

All three keys miss the following distinctions. One versus three personal
subsistences needs one of `362`, `382`, `553`. One personal will versus
`united` needs `451` or `553`. The only common choice, `553`, supports
both three personal subsistences and suffering in humanity. A fifth key
is unavoidable. The tree saves two consultations because the questions
about wills and the question about Tertullian arise on different paths.

## What if unity carries no exact count?

The [source note](../../sources/02-hypostasis/README.md#compare-tertullian-on-substance)
also takes seriously *non ad numeri singularitatem*. Unity could describe
what the three share without specifying a number of essences. Withholding
the sole grant of `Tert25` in a trial leaves every known phrase solvable
in one step. Across phrases exactly two pairs now tie over all 22 keys.
The opening pair loses its sole distinction. So do three essences and
one personal subsistence, since the rule excluding three essences has
lost its premise. No choice of later question can repair either loss.

## Reproduction

The [test](../../tests/test_inquiry_minimal_questions.py) partitions the
remaining claims by every key that splits them. A singleton costs zero.
Each split costs one plus its most expensive branch, and the least such
cost wins. An unsplittable non-singleton costs infinity. Every branch
shrinks, so this recurrence exhausts useful choices. The test also
replays the displayed tree and checks the lower bounds directly.

Fixed lists cover pairs with unequal answers. Enumeration starts empty
and finishes the first successful size, through one per phrase, two for
the 11 within-phrase comparisons and five for the 78 cross-collection
pairs (35,443 subsets in the last search). These are finite Python
results about the current mappings. They establish neither authorial
intent nor a general advantage for adaptive questioning.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_questions
```
