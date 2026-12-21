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
OPPOSED requires a derivation of the opposite sign. A signed denial
differs from a proof that no affirmation can be derived. AMBIGUOUS precedes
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
open. Although either will phrase also takes just one question, the
examiner needs a different key for “one hypostasis”. If the list must
be chosen before the phrase is announced but the decoder learns it,
the familiar two pairs return, `553` with either `681` or `2014`.

## When only the family is known

Suppose the note from Alexandria preserves the word *hypostasis* but
has lost the numeral. A reader who knew the numeral could settle the
sense from Alexandria alone. Without it, even SUPPORTED leaves the
two possibilities with which we began. The examiner now has to recover
both what was counted and how many there were.

The same decision procedure now starts with all distinct claims in
the [vocabulary family](../language.md).
The examiner learns the family **before** choosing any keys. A fixed
list may therefore differ from family to family, while an adaptive
examiner may also use earlier answers. In the last column a plus joins
keys in one list and a slash separates alternatives.

Family | Claims | Adaptive depth | Fixed size | All optimal first keys | All minimum fixed lists
--- | ---: | ---: | ---: | --- | ---
hypostasis | 4 | 2 | 2 | 362, Tert25, 382, 553 | 362 + Tert25 / Tert25 + 382 / Tert25 + 553
will | 4 | 2 | 2 | 681, 2014 | 681 + 2014
nature | 3 | 1 | 1 | 2014 | 2014
suffering | 2 | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 | 431 / Nestorius / Cyril12 / Leo28 / 451 / 553 / Gregory101

One bound explains all four equalities. If each question has at most
$v$ possible verdicts, a tree of depth $d$ has at most $v^d$ leaves,
since each level can multiply the number of paths by at most $v$.
Each distinct claim needs its own leaf. Whenever a separating list
reaches the least depth allowed by this bound, asking its questions
in order already attains the adaptive optimum. Here no individual
fragment gives BOTH on any candidate, so there are at most three
answers. Four claims require at least two questions, and two or three
require at least one.

The two families with four claims reach the bound in different ways.
For **hypostasis**, `362` divides the field evenly. After SUPPORTED,
`Tert25` supports one essence and leaves three personal subsistences
open. After OPPOSED, the same key opposes three essences and leaves
one personal subsistence open. In both branches it is the silence
of the Latin fragment about personal counts that breaks the tie.

For **will**, [Constantinople III, `681`, Exposition](../../sources/07-wills/case.json)
already identifies one natural will by OPPOSED and two by SUPPORTED.
Only OPEN requires a second question. Cairo (`2014`, §8) then supports
one personal will and opposes two. Beginning with the council can
therefore save a consultation on either natural reading even though
it saves nothing in the worst case.

The shorter trees explain why losing the wording need not cost
anything. [“One nature” and “one incarnate nature”](../../casaubon/dialogue.py#L53)
give the same three claims, so Cairo’s three answers above still
identify the reading. For **suffering** there was only one phrase
to begin with. In [Cyril’s second letter, `431`, suffering and personal
identity](../../sources/04-ephesus/case.json), the child’s suffering
and his identity with the Word yield SUPPORTED for suffering in
humanity, while the direct denial gives OPPOSED for suffering in divinity.

What if the examiner commits to a single list **before** learning the
family, and the reader learns it when interpreting the answers?
The only minimum list is `Tert25`, `553`, `681`, `2014`. Only the two
will witnesses distinguish any will claims, and only Tertullian
separates the opening pair. Of the three keys that can complete
the hypostasis pair, only `553` also distinguishes the two claims
about suffering, and Cairo already covers nature.

## A tree for the lost question

If even the family is lost, that four-key list fails. For example,
three personal subsistences and suffering in humanity both receive
SUPPORTED at `553` and OPEN at its three companions. Recovering all
16 phrase–sense labels is impossible because the two nature expressions
always give identical answers for the same sense. Yet the **13 distinct
typed claims** can be recovered in three adaptive questions. A fixed
list needs five.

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

By the same verdict bound, two questions can reach at most nine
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
in one step. Yet even a reader who knows the family now faces two
exact ties over all 22 keys. One essence coincides with three personal
subsistences, and three essences with one personal subsistence, since
the rule excluding three essences has lost its premise. Each tie crosses
numerals within the same family. That is why disclosing the numeral
resolves both and disclosing the family resolves neither. No tree or
fixed list can recover all four claims. Every optimum for will, nature
and suffering survives unchanged. The cost of withholding the count
shows where the editorial reading matters without deciding whether
Tertullian intended it.

## Reproduction

The [test](../../tests/test_inquiry_minimal_questions.py) partitions the
remaining claims by every key that splits them. A singleton costs zero.
Each split costs one plus its most expensive branch, and the least such
cost wins. An unsplittable non-singleton costs infinity. Every branch
shrinks, so this recurrence exhausts useful choices. The test also
replays the trees and checks the lower bounds directly. For the family
table it derives signs in rounds from each fragment’s grants and checks
the resulting rows against the [reading tables](../../casaubon/readings.py).

Fixed lists cover pairs with unequal answers. Enumeration starts empty
and finishes the first successful size. Each known phrase takes 23
subsets to check, as do nature and suffering. Hypostasis and will
each take 254. A common list covers 11 within-phrase comparisons
at size two or 16 within-family comparisons at size four (9,109
subsets). Without disclosure all 78 pairs matter (35,443 subsets
through size five). The withdrawal keeps the `Tert25` column with
an empty context. Identical complete rows certify impossibility
without a search cutoff. These finite Python results concern the
current mappings. [Agda checks emitted judgments](../../agda/README.md#what-the-check-establishes)
and leaves the choice of mappings and the optimization outside that check.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_questions
```
