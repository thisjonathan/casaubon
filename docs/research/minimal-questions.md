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
records. Can the examiner save a question by choosing the next fragment
after seeing the last verdict? With accurate answers, that freedom saves
two consultations when the entire question is lost. If one entry may
be wrong, even the full collection can leave the reader uncertain.
The saving then depends on which distinctions we ask the reader to recover.

A respondent holds one unsigned registered phrase with a fixed sense.
Each question names one of 22 keys and returns only that fragment’s verdict
on the resulting claim. Each fragment starts afresh with its mapped grants
and no local assertions. The cost is the longest path, counting each
consultation once. OPEN means neither sign follows in that fragment.
OPPOSED requires a derivation of the opposite sign. A signed denial
differs from a proof that no affirmation can be derived. AMBIGUOUS precedes
the choice of sense and never occurs as an answer in this game.

We begin with accurate answers. **When the phrase is given**, every
optimal tree has just one question.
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

## One wrong verdict

Even if we accept Tertullian’s count, a single copying error can undo
its work. Suppose the entry for `Tert25` reads OPEN. The reader may
have copied the answer for three personal subsistences faithfully or
miscopied SUPPORTED for one essence. Since the other 21 entries agree,
no choice of the next witness can settle which happened.

The respondent still holds one of the 13 claims throughout. Each
document has one entry, and at most one entry can be replaced by any
other verdict, including BOTH. No path asks the same key twice.
Reading the same copy again would repeat its mistake. A fresh answer
on every visit would pose a different problem.

The [distance argument](error-correction.md#how-far-apart-are-the-readings)
applies across phrases as well as within them. Two claims form a
**robust pair** if their answers differ at three or more keys. A copy
within one change of each could account for at most two differences,
as in [Agda’s pairwise incompatibility proof](../../agda/Separation.agda#L65-L83).
Conversely, one or two differences can be divided between the two
originals to make a common copy. Any adaptive examiner following that
copy takes the same path in either case.

Of the 78 pairs, five differ at just one key and four at two.
The table groups the nine vulnerable pairs by the keys that distinguish them.

Differing keys | Claims that can yield the same copy
--- | ---
`Tert25` | One essence and three personal subsistences, or three essences and one personal subsistence
`681` | One natural will and two personal wills, or two natural wills and one personal will
`2014` | One personal will and two personal wills
`681`, `2014` | One natural and one personal will, one and two natural wills, or two natural and two personal wills
`451`, `553` | One personal will and the weak union reading (`united`)

The last pair shows what losing the phrase costs. Cairo supports
both claims, one through its personal count in §8 and the other through
its account of union in §§4–5. Only `451` and `553` support `united` while
leaving that count open. A copy reporting SUPPORTED at one and OPEN
at the other fits either claim. A reader who knew the question concerned
will could dismiss union before consulting either witness.

### How much can a seventh question settle?

With all 13 candidates in play, the strongest possible demand is that
no two claims in a robust pair survive together. **Seven adaptive
questions or eight fixed preserve all 69 robust pairs.** A reader may
still finish with several candidates.

The first six keys are `362`, `431`, `451`, `Vincent14`, `553`, `2014`,
in that order. With OPEN written as `.`, OPPOSED as `-`, SUPPORTED as
`+` and BOTH as `*`, the four prefixes
`....+.`, `-...+.`, `++..+.`, `+...-.` lead to `382`. Every other
prefix leads to `681`. The reader retains each claim agreeing with at
least six of the seven entries.

For example, `....+.` fits the opening pair if the entry at `362` is
wrong. It also fits suffering in humanity if the entry at `431` is
wrong. Each explanation has spent its one error, so the answer at
`382` must be accurate. SUPPORTED leaves the opening pair together,
whereas OPEN identifies suffering. The council of `681` would leave
all three open. Across 871 records, counting each original with its
clean copy and 66 possible changes, the tree reaches 226 paths and
leaves exactly the nine pairs above tied somewhere.

A fixed list must include every key on which a distance-three pair
differs. One versus three personal subsistences forces `362`, `382`
and `553`. Fusion versus one nature by number forces `Vincent14`,
`681` and `2014`, while fusion versus two personal wills also requires
`451`. These seven keys distinguish three personal subsistences from
suffering in humanity only at `362` and `382`. An eighth is necessary.
Only `431` and `Gregory101` complete the list for all 69 pairs.

What would the reader have to know in advance for **exact identification**
to be possible? The candidate set must contain at most one member of
each vulnerable pair. That condition also suffices, since the tree
separates every other pair.

The table tells us when such a set has no room for another claim.
Fusion, one nature by number and both readings of suffering occur in
no collision, so every maximal set includes all four. Each also takes
one claim from each of the two `Tert25` pairs and exactly one of the
four will claims, since any two will claims can collide. Only the choice
of one personal will excludes `united`, which otherwise must be included
for maximality. This gives four sets of seven and twelve of eight.
Even with the set disclosed, each requires seven adaptive questions
or eight fixed. Knowing the set makes the answer unique without
reducing the worst-case cost.

### What if only four claims matter?

The four claims common to every maximal set have a special property.
Even without knowing the set, a reader with the full record can always
identify any of the four despite one error. Fusion and one nature by
number each differ from their nearest rival at three keys. For suffering
in humanity the distance rises to six, and for suffering in divinity
it is five.

If the examiner knows in advance that the original is one of these
four, the six pairs take five adaptive questions or six fixed. But a
reader looking for those same four claims in an unsorted collection
must also be able to answer “none of the four”. Each target must now
be distinguished from nine other possible originals as well as from
the other three targets. The resulting 42 pairs still require seven
adaptive questions or eight fixed. Allowing the reader to leave the
other nine unnamed saves nothing unless some can be ruled out in advance.

Just three additional possibilities suffice to explain both lower
bounds. Suppose the note could also have concerned one essence,
three essences or one natural will. Even if these three can share an
answer, the search finds no depth-six tree for the resulting 18 pairs.
Every tree for the 42 pairs must work on this smaller collection too,
and the tree for all 69 already supplies the upper bound.

For a fixed list the obstruction is visible in the passages. The
comparison of fusion with one nature by number still requires
`Vincent14`, `681` and `2014`. One natural will and one nature by
number both meet opposition at `681`. They differ only at `451`,
`553` and `2014`, forcing two more keys. Yet none of the five distinguishes
one essence from suffering in humanity. Only `553` supports both,
and the other four leave both open. Three
further witnesses are therefore needed to protect that distinction.

### Why does Vincent matter to a question about wills?

Vincent owes his place on the fixed list to a clause about the
manner of union. Its force depends on how we read a single denial.

In [Vincent of Lérins, *Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html),
the analogy of soul and flesh describes the Word’s union with humanity
as *uniendo se homini, non confundendo*. The [catalog](../../sources/catalog.json#L286-L300)
credits The Latin Library for the excerpt and supplies the local
gloss “without confusion” for the latter phrase.
The [mapping for `Vincent14`](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
takes it to deny fusion. A reader might accept Vincent’s description
of how the Word unites himself to humanity while declining to identify
confusion with the technical predicate `fusion`.

Withholding only `!fusion` retains `union` and `!changed`. Fusion moves
from OPPOSED to OPEN at Vincent, where both numerical questions were
already open. For fusion against one nature by number this leaves
only `681` and `2014`, the [loss within a phrase](error-correction.md#what-does-one-latin-clause-contribute).
Against two personal wills it leaves **a different pair**, `451` and
`553`. Both oppose fusion and leave the personal count open, whereas
Cairo opposes both claims because it denies fusion and counts one
personal will. Vincent’s contribution here depends precisely on his
silence about that count.

These are the only two distinctions lost. The remaining 67 take six
adaptive questions or seven fixed. The apparent saving comes from
asking less of the evidence. The trial changes the editorial mapping
before any copying error and gives no reason to prefer either reading
of Vincent.

## Reproduction

For accurate answers the [test](../../tests/test_inquiry_minimal_questions.py) partitions the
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

For one possible error, the test distinguishes candidates with no
discrepancy so far from those with one. A mismatch moves a candidate
from the first group to the second or removes it from the second.
A branch succeeds as soon as no required pair remains. Otherwise some
unused key must succeed for all four replies within the remaining depth.
A constant key can always receive its truthful answer and make no
progress. If a surviving pair can still absorb as many discrepancies
between them as there are questions left, the examiner can be forced
to fail by answering each disagreement in favour of one candidate
while charging the other. The test checks the winning depth and the
one below it, which also excludes all shorter trees. It checks fixed
lists through the first winning size after including the forced keys,
and examines all 8,191 nonempty subsets for maximality.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_questions
```
