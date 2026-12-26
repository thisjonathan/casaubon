# Can an adaptive examiner distinguish readings with fewer witnesses?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_minimal_questions.py)

Suppose a slip of paper preserves the word *hypostasis* and the
Alexandrian verdict SUPPORTED. Did the question concern
“one hypostasis” or “three hypostases”? At Alexandria those who
spoke of one could accept the language of three once they understood
what the other party was counting. In the local reading of
[`362`, *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md),
those who said one meant the essence the persons share, while those
who said three counted personal subsistences. Either claim fits
the slip. Had the numeral survived, we could have recovered the
intended sense from the verdict.

Without the numeral we need a witness who treats the two claims
differently. Even [`553`, anathema 1](../../sources/06-one-nature/case.json)
supports both. What makes [Tertullian, *Adversus Praxean*
25.1](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml)
useful here is how much the editor leaves open. In his gloss on
John 10:30 Tertullian speaks of *ad substantiae unitatem*. The
[local excerpt](../../sources/catalog.json#L271) (`tertullian-unity`,
The Latin Library) and [case mapping](../../sources/02-hypostasis/case.json)
supply the evidence used here. External editions were not consulted.
The editor takes unity of substance to license `count(essences,one)`
but leaves the technical count of hypostases open, even though the
English gloss supplies “person” for *unus*. So at `Tert25` one essence
receives SUPPORTED and three personal subsistences OPEN.

We could have chosen Tertullian before we heard the Alexandrian
verdict. The word *hypostasis* was enough. How much of the question
must be lost before it pays to let an earlier answer guide the
choice of a later witness?

With accurate answers, an examiner who knows the phrase needs just
one consultation. Even if only the family of the phrase survives,
such as hypostasis or will, a list chosen in advance for that family
does as well in the worst case as a sequence of questions adapted
to the replies. **Only when the family too is lost does that freedom
save two consultations**, bringing the cost down from five to three.

## What does the examiner know?

In the [fixed selection study](witnesses.md) the examiner chooses
a single list to serve across phrases. Here we let the examiner
use whatever survives of the wording before choosing the first
witness. For now we assume that every verdict is accurate. We will
return to the risk identified in the [error study](error-correction.md),
where one wrong entry can defeat even a reader with the whole
collection in hand.

The respondent chooses a registered phrase without a denial sign
and fixes its sense. The examiner’s task is to recover the claim
those choices determine. At each consultation the examiner names
one of 22 document keys and hears only the verdict on that claim
under the rules and the premises of the selected fragment. No
local assertions enter the argument. We consider each fragment
separately, since pooling Tertullian with Alexandria would supply
the very personal count whose absence made the Latin witness useful.

SUPPORTED means that only the claim follows, OPPOSED that only its
denial follows and BOTH that each sign follows. A signed denial
differs from a proof that no affirmation can be derived. OPEN means
that neither sign follows in this fragment. AMBIGUOUS belongs to
the stage before the choice of sense, so it never figures among
the replies.

We count every consultation on a fixed list. An examiner who
chooses the next key after each reply may finish sooner on some
branches of the resulting tree than on others, so we compare the
longest path with the size of the list. **When the phrase is given**,
every optimal tree has just one question. Without an answer at least
two senses would remain, but any one of the keys in the last column
distinguishes them all.

| Phrase | Adaptive depth | Fixed size | All optimal first keys |
| --- | ---: | ---: | --- |
| one hypostasis | 1 | 1 | 362, Tert25, 382, 553 |
| three hypostases | 1 | 1 | 362, Tert25, 382, 553 |
| one will | 1 | 1 | 681, 2014 |
| two wills | 1 | 1 | 681, 2014 |
| one nature | 1 | 1 | 2014 |
| one incarnate nature | 1 | 1 | 2014 |
| god suffered | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 |

The cost is the same in every row, yet a witness indispensable
in one may be useless in another. [Cairo, `2014`, §§4–5](../../sources/07-wills/case.json)
grants union and denies fusion and division. Those premises support
the weak union reading and oppose fusion while leaving an exact
count of one nature open. Cairo alone gives three distinct answers
to the nature question. It can also settle either will phrase, yet
it tells us nothing about the senses of “one hypostasis”.

Suppose the examiner must choose a single list before the phrase
is announced and only the reader learns it when interpreting the
answers. If just two witnesses are to cover every row, one must
settle the will questions. Since neither witness for will can help
with hypostasis or suffering, the other must serve for both.
Only `553` does. Paired with either `681` or `2014`, it also
distinguishes union from its rivals while its companion separates
fusion from number. These are the two minimum lists of the fixed
selection study.

## When only the family is known

If the slip preserves *hypostasis* but loses the numeral, the
examiner must recover both what was counted and how many there
were. Even after SUPPORTED at Alexandria we still face the choice
between one essence and three personal subsistences.

Every distinct claim in the [vocabulary family](../language.md)
is now a candidate. Since both examiners learn the family **before**
choosing any keys, even the fixed list can vary from one row to the
next. Only the adaptive examiner can take earlier verdicts into
account as well. In the last column a plus joins keys in one list
and a slash separates alternatives.

Family | Claims | Adaptive depth | Fixed size | All optimal first keys | All minimum fixed lists
--- | ---: | ---: | ---: | --- | ---
hypostasis | 4 | 2 | 2 | 362, Tert25, 382, 553 | 362 + Tert25 / Tert25 + 382 / Tert25 + 553
will | 4 | 2 | 2 | 681, 2014 | 681 + 2014
nature | 3 | 1 | 1 | 2014 | 2014
suffering | 2 | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 | 431 / Nestorius / Cyril12 / Leo28 / 451 / 553 / Gregory101

The equality of the two costs follows from a simple bound.
**If a minimum fixed list has size at most two, the optimal adaptive
depth equals that size.** Asking the list in order gives the upper
bound. Any shorter tree could ask at most one question, leaving
no occasion for an answer to influence the choice of witness.
Its questions would themselves form a shorter fixed list. The same
argument covers every known phrase above, however many verdicts
the examiner allows.

Equal costs need not give the two examiners the same choice of
first witness. When two questions are needed, a key can come first
in an optimal tree exactly when each group of claims still tied
after its verdict can be separated by a single further key. The
choice may depend on the reply. For a fixed pair, one key must
work on every unresolved branch. In these families every optimal
first key admits such a common choice.

The two four-claim families show how this happens. An opening
question can divide the claims into two pairs, or it can identify
two claims outright and leave only the other pair tied.

For **hypostasis**, `362` divides the field evenly. After SUPPORTED,
`Tert25` supports one essence and leaves three personal subsistences
open. After OPPOSED, the same key opposes three essences and leaves
one personal subsistence open. The Latin fragment’s silence about
personal counts breaks the tie on either branch. If we begin with
`Tert25` instead, SUPPORTED identifies one essence and OPPOSED three.
Only OPEN leaves us to choose between one and three personal
subsistences, a question any of `362`, `382` and `553` can settle.

For **will**, [Constantinople III, `681`, Exposition](../../sources/07-wills/case.json)
counts two natural wills. Since an exact count excludes a rival
number on the same axis, OPPOSED identifies one natural will and
SUPPORTED two. Only OPEN calls for a second witness.
Cairo (`2014`, §8) supports one personal will and opposes two.
Beginning with the council therefore saves a consultation on either
natural reading, although the longest path still takes two.

Beginning with Cairo leaves a tie whichever answer we hear. Cairo
supports both two natural wills and one personal will, and opposes
both one natural will and two personal wills. Like Tertullian in
the Alexandrian example, the council separates either pair by
leaving the personal count open.

In the other two families losing the wording costs nothing.
[“One nature” and “one incarnate nature”](../../casaubon/dialogue.py#L53)
give the same three claims, so Cairo’s three answers still identify
the reading. For **suffering** there was only one phrase to begin
with. In [Cyril’s second letter, `431`, suffering and personal
identity](../../sources/04-ephesus/case.json), the child’s suffering
and his identity with the Word together yield SUPPORTED for suffering
in humanity. The direct denial yields OPPOSED for suffering in divinity.

The number of possible replies gives us a lower bound that will
still apply when we lose the family name. With at most $v$ verdicts
per question, each level can multiply the number of paths by at
most $v$, giving at most $v^d$ leaves at depth $d$. Each distinct
claim needs its own leaf. Here no individual fragment gives BOTH
on any candidate, so there are at most three replies. Four claims
require at least two questions and two or three claims at least
one. In each family a fixed list reaches that bound.

Suppose now that only the reader learns the family, after the
examiner has committed to a single list. The only minimum list is `Tert25`, `553`, `681`, `2014`.
Both will witnesses are indispensable, and Cairo already covers
nature. Only Tertullian separates the pair on the Alexandrian slip.
Of his three possible companions for hypostasis, only `553` also
distinguishes the two readings of suffering. The reader can put
that one entry to either use so long as the family name survives.

## A tree for the lost question

Once the family name is gone, how is the reader to interpret
SUPPORTED at `553` and OPEN at its three companions? The record
fits three personal subsistences just as well as suffering in
humanity. A list that served every family now fails to distinguish
claims from different families.

Even the entire collection cannot recover all 16 phrase–sense
labels, since the two nature expressions always agree for the same
sense. For the **13 distinct typed claims**, however, three adaptive
questions suffice where a fixed list needs five.

The very witness whose answer we could read two ways makes a good
first choice. At `553` all the will claims fall on the OPEN branch,
so only there need we consult Constantinople III about natural
wills. The two claims on the Alexandrian slip fall together on
the SUPPORTED branch, where the next question is whether Alexandria
itself supports the claim.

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

With at most nine leaves, two questions could never distinguish
all the claims. The tree therefore has the least possible depth,
and only `553` and `2014` can start a depth-three solution. Across
its branches the tree uses five different witnesses. Taken
together they form one of eight smallest fixed lists.

Why must a fixed list include so many witnesses when no path
visits more than three? Three pairs leave us no choice of witness.

- One essence and three personal subsistences require `Tert25`.
- One natural will and two personal wills require `681`.
- One and two personal wills require `2014`.

To separate one from three personal subsistences we still need
`362`, `382` or `553`. To separate one personal will from `united`
we need `451` or `553`. If we had room for just one more witness,
only `553` could do both jobs. But those four keys give us exactly
the record we could read two ways at the start of this section.
A fifth key is unavoidable. The tree saves two consultations by
choosing between Constantinople III and Alexandria on the second
question and between Cairo and Tertullian on the third. No path
needs both the question about natural wills and the appeal to
Tertullian.

## What if unity carries no exact count?

The force of that appeal depends on how much we hear in Tertullian’s
language of unity. As the [source note](../../sources/02-hypostasis/README.md#compare-tertullian-on-substance)
suggests, *non ad numeri singularitatem* gives us reason to take
unity as a description of what the three share without specifying
a number of essences. If we withhold the sole grant of `Tert25` on
that reading, we lose both the affirmation of one essence and the
premise from which the rule excludes three.

The consequence depends on what survives of the wording. Given
the phrase, we can still identify every sense in one step. Given
only the family, we face two ties across all 22 keys. One essence
coincides with three personal subsistences, and three essences
with one personal subsistence. Each tie crosses numerals within
the same family, so disclosing the numeral resolves both and
disclosing the family resolves neither. No tree or fixed list can
recover all four claims, although every optimum for will, nature
and suffering survives unchanged. The trial tells us what depends
on the editorial choice without settling whether Tertullian
intended an exact count.

## One wrong verdict

Even a reader who accepts the count may have reason to hesitate
over a slip marked OPEN at `Tert25`. It could be a faithful copy
for three personal subsistences or a miscopy of SUPPORTED for one
essence. Since the other 21 entries agree, the examiner would follow
the same path on either account, however ingeniously the next
question was chosen.

The mistake belongs to the copy. The respondent holds one of the
13 claims throughout, and each document has one entry. At most one
entry can be replaced by any other verdict, including BOTH. Since
consulting the same copy again would repeat its mistake, no path
asks the same key twice. A fresh answer on every visit would pose
a different problem.

The [distance argument](error-correction.md#how-far-apart-are-the-readings)
explains which distinctions we can still ask the examiner to preserve.
Two claims form a **robust pair** if their answers differ at three
or more keys. A single copy could explain away at most two differences,
one charged to each original, as in
[Agda’s pairwise incompatibility proof](../../agda/Separation.agda#L65-L83).
Conversely, where the originals differ at only one or two keys, we
can divide those differences between them to make a copy compatible
with both. The argument works across phrases just as it does within
one phrase.

Of the 78 pairs, five differ at just one key and four at two.
Grouping the nine vulnerable pairs by those keys brings out a
difficulty that survives even when the copyist gets Cairo right.

Differing keys | Claims that can yield the same copy
--- | ---
`Tert25` | One essence and three personal subsistences, or three essences and one personal subsistence
`681` | One natural will and two personal wills, or two natural wills and one personal will
`2014` | One personal will and two personal wills
`681`, `2014` | One natural and one personal will, one and two natural wills, or two natural and two personal wills
`451`, `553` | One personal will and the weak union reading (`united`)

In the last row Cairo supports both claims, one through its
personal count in §8 and the other through its account of union in
§§4–5. Only `451` and `553` support `united` while leaving that count
open. A copy reporting SUPPORTED at one and OPEN at the other fits
either claim, depending on which entry we take to be wrong. Knowing
that the question concerned will would have dismissed union at
once. Without that knowledge, even consulting both witnesses cannot
guarantee a choice between them.

### How much can a seventh question settle?

With all 13 candidates in play, several claims may still fit the
answers. The most we can demand is that no two members of a robust
pair survive together. **Seven adaptive questions or eight fixed
preserve all 69 robust pairs.** Here the examiner can commit to
the first six witnesses in advance and still get the full benefit
of adapting the last question.

The first six keys are `362`, `431`, `451`, `Vincent14`, `553`, `2014`,
in that order. With OPEN written as `.`, OPPOSED as `-`, SUPPORTED as
`+` and BOTH as `*`, the four prefixes
`....+.`, `-...+.`, `++..+.`, `+...-.` lead to `382`. Every other
prefix leads to `681`. The reader retains each claim agreeing with at
least six of the seven entries.

Consider `....+.`. Either claim on the Alexandrian slip fits if
the entry at `362` is wrong, and suffering in humanity fits if the
entry at `431` is wrong. On each account the copyist has already
made the one allowed error. We can trust the seventh entry.

At `681` all three claims would receive OPEN. At `382`, SUPPORTED
leaves the opening pair together, whereas OPEN identifies suffering
in humanity. Across 871 records, counting each original with its
clean copy and 66 possible changes, the tree reaches 226 paths
and leaves exactly the nine vulnerable pairs tied somewhere.

A fixed list has to provide for both kinds of ending. Whenever a
pair differs in exactly three places, omitting even one would let
a single error obscure the distinction. One versus three personal
subsistences therefore forces `362`, `382` and `553`. Fusion versus
one nature by number forces `Vincent14`, `681` and `2014`, while
fusion versus two personal wills also requires `451`. Of those seven
keys only `362` and `382` distinguish three personal subsistences
from suffering in humanity. We need an eighth, and only `431` and
`Gregory101` complete the list for all 69 pairs.

For **exact identification**, then, what would a reader have to
know in advance? The candidate set must contain at most one member
of each vulnerable pair. That condition suffices because the same
tree separates every other pair.

We can read off the maximal sets from the table of vulnerable
pairs. A set is maximal if adding any further claim would spoil
the guarantee. Since fusion, one nature by number and both readings
of suffering occur in no collision, every maximal set includes all
four. It also contains one claim from each of the two `Tert25` pairs
and exactly one of the four will claims, since any two will claims
can collide. Only the choice of one personal will excludes `united`,
which we must otherwise include for maximality.

This gives four sets of seven and twelve of eight. Even with the
set disclosed, each requires seven adaptive questions or eight fixed.
Here knowing more makes the answer unique without reducing the
worst-case cost.

### What if only four claims matter?

The four claims common to every maximal set can be recognized
from the full record even when the reader has no such set in hand.
Fusion and one nature by number each differ from their nearest
rival at three keys. For suffering in humanity the distance rises
to six, and for suffering in divinity it is five. A single error
cannot disguise any of the four as another claim.

The cost of recognizing them depends on what the reader can rule
out. If the examiner knows that the original belongs to these four,
the six pairs take five adaptive questions or six fixed. In an
unsorted collection the reader must also be able to answer
“none of the four”. Each target must then be distinguished from nine
other possible originals as well as from the other three targets.
The resulting 42 pairs still require seven adaptive questions or eight fixed.
Permission to leave the other nine unnamed saves nothing unless
some can be ruled out in advance.

Just three additional possibilities suffice to explain why both
lower bounds persist. Suppose the note could also have concerned
one essence, three essences or one natural will. Even allowing these
three to share an answer, the search finds no depth-six tree for
the resulting 18 pairs. Any tree for the 42 pairs must work on
this smaller collection too, while the tree for all 69 already
supplies the upper bound.

For a fixed list we can see the obstruction in the passages.
Fusion and one nature by number still require `Vincent14`, `681`
and `2014`. Since `681` opposes both one natural will and one nature
by number, the distinction between those claims rests entirely on
`451`, `553` and `2014`, forcing two more keys. Yet of the five
witnesses now required, `553` supports both one essence and suffering
in humanity and the other four leave both open. All three witnesses
needed to protect that distinction must come from elsewhere.

### Why does Vincent matter to a question about wills?

Vincent’s fragment leaves the number of wills open. What forces
him onto the fixed list when we compare fusion with two personal
wills is a denial about the manner of union.

In [Vincent of Lérins, *Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html),
the analogy of soul and flesh describes the Word’s union with humanity
as *uniendo se homini, non confundendo*. The [catalog](../../sources/catalog.json#L286-L300)
credits The Latin Library for the excerpt and supplies the local
gloss “without confusion” for the latter phrase.
The [mapping for `Vincent14`](../../sources/05-chalcedon/README.md#compare-vincent-on-union)
takes it to deny fusion. A reader could accept the description of
how the Word unites himself to humanity while declining to identify
confusion with the technical predicate `fusion`.

Withholding only `!fusion` retains `union` and `!changed`. Fusion moves
from OPPOSED to OPEN at Vincent, where both numerical questions were
already open. Against one nature by number this leaves only `681`
and `2014`, the [loss within a phrase](error-correction.md#what-does-one-latin-clause-contribute).
Against two personal wills it leaves **a different pair**, `451` and
`553`. Both oppose fusion and leave the personal count open. Cairo
cannot help here because it denies fusion and counts one personal
will, opposing both claims. Vincent’s silence about that count is
precisely what made his denial useful.

Only these two distinctions lose their protection. The remaining
67 take six adaptive questions or seven fixed. The apparent saving
comes from asking less of the evidence. The trial changes the
editorial mapping before any copying error and gives us no reason
to prefer either reading of Vincent. What can a reader recover
without knowing which reading the editor adopted?

## How much must the editor disclose?

Suppose the heading still says “one nature” and the copyist has
marked the place of one missing answer. The editor may have kept
the registered mapping or withheld any one of its 114 direct grants.
Each of the 115 assignments admits all three readings. The examiner
commits to a fixed list of witnesses before seeing the editor’s
note, which reaches the reader intact.

The editor can leave Vincent’s *non confundendo* unexplained.
It suffices to report **whether `681` lost `count(natures,two)`**.
The [Exposition following the five synods](../../sources/07-wills/case.json#L8-L15)
supplies a count of two that excludes exactly one nature. Withholding
that premise leaves the number open. To see why a note about the
council settles a difficulty raised by Vincent, we need to find
the editorial choices that could lead a reader to mistake one
reading for another.

### When do two assignments need different labels?

Once the list of witnesses is fixed, each assignment gives us
a row of separate verdicts for every reading it admits. The distance
between two rows counts the positions where they disagree. If the
editor gives two assignments the same label, the surviving entries
alone must distinguish **different readings**. Two accounts that
yield the same reading can safely remain indistinguishable.

How far apart can two originals be if both fit the same copy?
With up to $e$ marked erasures and $t$ arbitrary changes elsewhere,
they can disagree only at the erased positions or at entries that
one account or the other charges as errors. That allows at most
$e + 2t$ disagreements. Conversely, given that many or fewer,
erasing up to $e$ of them leaves at most $2t$. We can split the
remainder into two groups of at most $t$ and copy a different
original on each group. The resulting copy fits both.

For decidable reading equality we can now apply the
[Agda coloring criterion](../../agda/Manifestation.agda#L139-L157)
to the conflicts identified by this
[distance argument](README.md#how-many-differences-must-survive).
Each vertex of the graph represents an assignment. An edge joins
two assignments if they admit different readings with rows at
distance at most $e + 2t$. A reliable label depending only on the
assignment permits recovery of the reading **exactly when it differs
across every edge**. Equal labels on an edge would require two
answers to the same input. Conversely, if the endpoints always
receive different labels, all explanations matching a copy and its
label agree on the reading, so any match supplies the answer.

The least number of labels is therefore the least number of colors
needed for this graph. A self-loop makes recovery impossible even
with full disclosure, since an assignment always receives the same
label as itself. For one marked loss the test within each label
reduces to [two distinct witnesses](../../agda/Separation.agda#L107-L121)
for every rival pair.

### Why the council’s count suffices

For each of the three pairs of readings, the
[calculation](../../tests/test_inquiry_minimal_questions.py) compares
13,225 ordered pairs of assignments across all 22 keys. Rows for
different readings never coincide. Only two comparisons differ at
a single key, so only these two can leave the reader in doubt after
one marked loss.

Grant withheld for fusion | Grant withheld for exactly one nature | Only differing key
--- | --- | ---
`Vincent14` · `!fusion` | `681` · `count(natures,two)` | `2014`
`2014` · `!fusion` | `681` · `count(natures,two)` | `Vincent14`

In the first row, losing Cairo conceals the last opposition to
fusion that the numerical reading does not also face. A note
about Vincent would distinguish those two accounts, since only
the account for fusion withholds Vincent’s denial. In the second
row both editors retain that denial, and the missing entry could
be Vincent’s own. The same note would then be useless.

The council’s count divides the accounts in both rows. In each,
the assignment for the numerical reading withholds the count and
the assignment for fusion retains it. One bit about the council
therefore separates both pairs of accounts, while a constant label
fails on either. We have reached that conclusion with the whole
collection in view. How many witnesses must the examiner actually
consult?

### Why four witnesses are necessary

The only minimum lists contain `Vincent14`, `681`, `2014` and either `451` or `553`.
Even a reader told the whole assignment needs the first three on
a list fixed in advance. At baseline they alone distinguish fusion
from one nature by number. Each can lose that distinction if both
accounts withhold the relevant denial or count. With only two
of the three on the list, a shared withdrawal could remove one
difference and a single erasure the other.

The need for a fourth appears when both accounts withhold Vincent’s
denial. Weak union and fusion are then OPEN both there and at the
council, so erasing Cairo leaves a tie. Only
[Chalcedon, final confession](../../sources/05-chalcedon/case.json)
and [Constantinople II, anathemas 4–5 and 7–8](../../sources/06-one-nature/case.json)
can break it. Each supplies union together with denials of fusion
and division, supporting `united` while opposing fusion.

To see why either list suffices, we need two differences for
each pair of readings whenever the council bits agree. For fusion
against number, the first three witnesses already provide them.
Losing two differences would require withdrawing the council’s
count on the numerical reading and a denial of fusion on the other,
precisely the two comparisons the bit excludes.

For union against either rival the fourth witness gives SUPPORTED
against OPPOSED at baseline. To make those answers coincide, both
accounts must spend their withdrawal there. That leaves two intact
differences elsewhere, Vincent and Cairo against fusion, the council
and Cairo against number.

If the fourth witness still distinguishes the readings, we need
only one of those other two differences to survive. Against fusion,
Vincent leaves weak union open because he supplies no denial of
division. To leave fusion open there too, the fusion account must
withdraw his denial of fusion. Cairo then still opposes fusion,
whereas the union account can at worst fall from SUPPORTED to OPEN
there. Against number, losing the distinction at the council requires
withdrawal of its count. The matching bit forces the union account
to make that same withdrawal, leaving Cairo intact. The exhaustive
check confirms both lists.

The limit of what an editor can tell us emerges if the heading
reads “one will”. Suppose both accounts withdraw
`count(naturalwills,two)` from [`681`, Exposition on natural volitions](../../sources/07-wills/case.json).
The council loses its ground for opposing one natural will and
still leaves the personal count open. Only [Cairo §8](../../sources/07-wills/README.md)
now distinguishes them, opposing one natural will and supporting
one personal will. Erasing `2014` leaves identical records under
the very same assignment. This is the self-loop that no editorial
note can cure.

On the Alexandrian slip, knowing the numeral would have settled
the sense of *hypostasis*. The word alone told us enough to choose
Tertullian in advance. Only when the family name was lost as well
could an examiner with accurate answers improve on a fixed list
in the worst case by letting one verdict guide the next question.

The editor’s note narrows the field in a different way. For the
nature question it rules out rival accounts that depend on different
treatments of the council’s count. Where the accounts agree on every
editorial choice, as they do for the natural and personal readings
of will after the withdrawal, only a surviving witness can tell
them apart.

## Reproduction

For accurate answers the [test](../../tests/test_inquiry_minimal_questions.py)
tries every key that partitions the remaining claims into smaller
groups by verdict. A singleton costs zero and an unsplittable
non-singleton costs infinity. Each split costs one plus the cost
of its most expensive branch. Taking the least such cost exhausts
the useful choices because every branch shrinks. The test replays
the trees and checks the lower bounds directly. For the family
table it derives signs in rounds from each fragment’s grants and
checks the resulting rows against the [reading tables](../../casaubon/readings.py).

A fixed list must cover each required pair with at least one key
giving unequal answers. Enumeration starts with the empty list and
checks every subset through the first successful size. Each known
phrase takes 23 subsets to check, as do nature and suffering.
Hypostasis and will each take 254. A common list covers 11
within-phrase comparisons at size two or 16 within-family comparisons
at size four (9,109 subsets). Without disclosure all 78 pairs matter
(35,443 subsets through size five).

In the trial without the essence count, the test keeps the `Tert25`
column with an empty context. Identical complete rows certify
impossibility without a search cutoff. These finite Python results
concern the current mappings. [Agda checks emitted judgments](../../agda/README.md#what-the-check-establishes)
and leaves the choice of mappings and the optimization outside that check.

For one possible error, the test distinguishes candidates with no
discrepancy so far from those with one. A mismatch moves a candidate
from the first group to the second or removes it from the second.
A branch succeeds as soon as no required pair remains. Otherwise some
unused key must succeed for all four replies within the remaining depth.
A key that gives every remaining candidate the same verdict can
always receive its truthful answer and make no progress.

If a surviving pair can still absorb as many discrepancies between
them as there are questions left, the examiner can be forced to fail.
At each disagreement the reply can favour one candidate while
charging the other a discrepancy. The test checks the winning depth
and the one below it, which also excludes all shorter trees. It
checks fixed lists through the first winning size after including
the forced keys, and examines all 8,191 nonempty subsets for maximality.

For disclosure the test recomputes the affected fragment’s signed
closure after each withdrawal and reuses the other 21 unchanged.
For every pair of readings it collects the sets of differing keys
under equal labels, first with the assignment itself as label and
then with the council bit. In each case it checks all 9,109 subsets
through size four for two hits on every such set. The will control
also compares the surviving entries directly after deleting Cairo.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_questions
```
