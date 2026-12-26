# Can an adaptive examiner distinguish readings with fewer witnesses?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_minimal_questions.py)

At Alexandria, those who spoke of “one hypostasis” could accept
“three hypostases” once they understood what the other party
was counting. In the local reading of [`362`, *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md),
those who said one meant the essence the persons share, while those
who said three counted personal subsistences. Suppose a slip of
paper preserves the Alexandrian verdict SUPPORTED. A reader who
knows the numeral can tell which sense of *hypostasis* was intended.
A reader who knows only the word cannot. Even [`553`, anathema 1](../../sources/06-one-nature/case.json)
supports both claims.

What the examiner already knows determines the value of choosing
a later witness in the light of an earlier answer. With an accurate
record, one consultation settles the sense of any given phrase.
If the examiner knows only the family of the phrase, such as
hypostasis or will, choosing a list for that family in advance
still costs no more in the worst case than adapting it as answers
come in. **Only when the family too is lost does that freedom
save two consultations**, bringing the cost down from five to three.

The Alexandrian puzzle shows why the choice of witness matters.
In [Tertullian, *Adversus Praxean*
25.1](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml),
the gloss on John 10:30 speaks of *ad substantiae unitatem*. The
[local excerpt](../../sources/catalog.json#L271) (`tertullian-unity`,
The Latin Library) and [case mapping](../../sources/02-hypostasis/case.json)
are the evidence used here. External editions were not consulted.
Although the English gloss supplies “person” for *unus*, the editor
leaves the technical count of hypostases open. Taking unity of
substance to license `count(essences,one)` therefore gives the reader
a distinction Alexandria could not supply. At `Tert25` one essence
receives SUPPORTED and three personal subsistences OPEN.

## What does the examiner know?

The [fixed selection study](witnesses.md) asks which single list
will serve across phrases. Here we vary how much of the phrase the examiner
knows before choosing the first witness.
For now we assume that each answer is accurate. The
[error study](error-correction.md) gives us reason to return to that
assumption, since one wrong entry can defeat even a reader with the
whole collection in hand.

The respondent has chosen one of the registered phrases, without
a denial sign, and fixed its sense. Together these determine the
claim we want to recover. Each time the examiner names one of 22
document keys, the respondent reports only the verdict on that claim
from the selected fragment’s premises and the rules. No local
assertions enter the argument. Each fragment stands alone. Pooling
Tertullian with Alexandria, for instance, would supply the very
personal count whose absence made the Latin witness useful.

SUPPORTED means that only the claim follows, OPPOSED that only its
denial follows and BOTH that each sign follows. A signed denial
differs from a proof that no affirmation can be derived. OPEN means
that neither sign follows in this fragment. AMBIGUOUS belongs to
the stage before the choice of sense, so it never figures among
the replies.

A fixed list costs as many consultations as it contains. For an
examiner who can choose the next key after each reply, we count
consultations along the longest path through the tree of possible
answers. **When the phrase is given**, every optimal tree has just
one question. Each key in the last column suffices on its own,
and without an answer at least two senses would remain.

| Phrase | Adaptive depth | Fixed size | All optimal first keys |
| --- | ---: | ---: | --- |
| one hypostasis | 1 | 1 | 362, Tert25, 382, 553 |
| three hypostases | 1 | 1 | 362, Tert25, 382, 553 |
| one will | 1 | 1 | 681, 2014 |
| two wills | 1 | 1 | 681, 2014 |
| one nature | 1 | 1 | 2014 |
| one incarnate nature | 1 | 1 | 2014 |
| god suffered | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 |

The repeated ones conceal a difference in what the examiner must
know to choose well. [Cairo, `2014`, §§4–5](../../sources/07-wills/case.json)
grants union and denies fusion and division. Those premises support
the weak union reading and oppose fusion while leaving an exact
count of one nature open. Cairo thus distinguishes three readings
at once and can also settle either will phrase, yet it tells us
nothing about the senses of “one hypostasis”. If the examiner has
to commit before the phrase is announced and only the reader learns
it when interpreting the answers, the two minimum lists of the fixed
selection study return, `553` with either `681` or `2014`.

## When only the family is known

The Alexandrian slip might preserve *hypostasis* while losing the
numeral. Now the examiner knows where to begin but must recover
both what was counted and how many there were. A verdict of SUPPORTED
at Alexandria still leaves the two possibilities with which we began.

Here every distinct claim in the [vocabulary family](../language.md)
is a candidate. Both examiners learn the family **before** choosing
any keys, so even the fixed list can vary from one row to the next.
Only the adaptive examiner can also respond to earlier verdicts.
In the last column a plus joins keys in one list and a slash
separates alternatives.

Family | Claims | Adaptive depth | Fixed size | All optimal first keys | All minimum fixed lists
--- | ---: | ---: | ---: | --- | ---
hypostasis | 4 | 2 | 2 | 362, Tert25, 382, 553 | 362 + Tert25 / Tert25 + 382 / Tert25 + 553
will | 4 | 2 | 2 | 681, 2014 | 681 + 2014
nature | 3 | 1 | 1 | 2014 | 2014
suffering | 2 | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 | 431 / Nestorius / Cyril12 / Leo28 / 451 / 553 / Gregory101

Why does the freedom to change witnesses never reduce the worst
case here? **If a minimum fixed list has size at most two, the
optimal adaptive depth equals that size.** Asking the list in order
gives the upper bound. A shorter tree would ask at most one question,
so it would have to finish before any answer could influence the
choice of a second witness. Its questions would themselves form a
shorter fixed list. This argument also covers every known phrase above,
regardless of how many verdicts the examiner allows.

The equality of costs alone does not tell us which witnesses can
come first. When two questions are needed, a first key works in a
tree exactly when each group of claims still tied after its verdict
can be separated by some single key. For a fixed pair, one key must
work on every unresolved branch. In these families every optimal
first key admits such a common choice.

Both four-claim families admit two kinds of opening question. One
divides the claims into two pairs. The other settles two claims at
once and leaves a single pair tied. Which of these patterns we see
depends on the witness we consult first.

For **hypostasis**, `362` divides the field evenly. After SUPPORTED,
`Tert25` supports one essence and leaves three personal subsistences
open. After OPPOSED, the same key opposes three essences and leaves
one personal subsistence open. In both branches it is the silence
of the Latin fragment about personal counts that breaks the tie.
Beginning with `Tert25` instead settles both essence counts at once.
Only OPEN leaves a choice, between one and three personal subsistences,
which any of `362`, `382` and `553` can settle.

For **will**, [Constantinople III, `681`, Exposition](../../sources/07-wills/case.json)
counts two natural wills. Since an exact count excludes a rival
number on the same axis, OPPOSED identifies one natural will and
SUPPORTED two. Only OPEN leaves a choice, between the two personal
counts. Cairo (`2014`, §8) supports one personal will and opposes two.
Beginning with the council therefore saves a consultation on either
natural reading, although the longest path still takes two. Cairo first leaves
a tie on either answer. It supports both two natural wills and one
personal will, and opposes both one natural will and two personal
wills. The council separates each pair by leaving the personal
count open.

In the other two families losing the wording costs nothing.
[“One nature” and “one incarnate nature”](../../casaubon/dialogue.py#L53)
give the same three claims, so Cairo’s three answers still identify
the reading. For **suffering** there was only one phrase to begin
with. In [Cyril’s second letter, `431`, suffering and personal
identity](../../sources/04-ephesus/case.json), the child’s suffering
and his identity with the Word together yield SUPPORTED for suffering
in humanity. The direct denial yields OPPOSED for suffering in divinity.

One bound explains why no change of first witness can improve on
these fixed lists. With at most $v$ possible verdicts per question,
each level can multiply the number of paths by at most $v$, giving
at most $v^d$ leaves at depth $d$. Each distinct claim needs its own
leaf. Here no individual fragment gives BOTH on any candidate, so
there are at most three replies. Four claims require at least two
questions and two or three claims at least one. In each family a
separating list reaches that lower bound. Asking its questions in
order already attains the adaptive optimum.

What if only the reader learns the family, after the examiner has
committed to a single list? The only minimum list is `Tert25`, `553`, `681`, `2014`.
The two will witnesses are both indispensable and Cairo already
covers nature. Only Tertullian separates the opening pair, leaving
a choice of three companions for hypostasis. Of these, only `553`
also distinguishes the two readings of suffering. One entry can thus serve either
family, so long as the reader knows which question it answered.

## A tree for the lost question

Without the family, the double service of `553` becomes a liability.
Three personal subsistences and suffering in humanity both receive
SUPPORTED there and OPEN at its three companions. Even the entire
collection cannot recover all 16 phrase–sense labels, since the two
nature expressions always agree for the same sense. For the **13
distinct typed claims**, however, three adaptive questions suffice
where a fixed list needs five.

The advantage of opening with `553` lies in the questions its answer
lets us set aside. All the will claims fall on the OPEN branch,
whereas the two claims on the Alexandrian slip fall together on
the SUPPORTED branch. The tree below follows each reply to the
distinction that remains.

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

Two questions could reach at most nine leaves, so this tree has
the least possible depth. Only `553` and `2014` can start a depth-three
solution. Across its branches the tree uses five keys, which together
form one of eight smallest fixed lists.

The lower bound for a fixed list begins with three pairs for which
the choice of witness is forced.

- One essence and three personal subsistences require `Tert25`.
- One natural will and two personal wills require `681`.
- One and two personal wills require `2014`.

None of these three keys separates one from three personal
subsistences, a task for `362`, `382` or `553`. Nor do they separate
one personal will from `united`, which requires `451` or `553`. A list
with room for just one more key would therefore have to take `553`.
That brings us back to the tie between three personal subsistences
and suffering in humanity. A fifth key is unavoidable. The tree saves
two consultations because no single path needs both the question
about natural wills and the appeal to Tertullian.

## What if unity carries no exact count?

The force of that appeal depends on how much we hear in Tertullian’s
language of unity. As the [source note](../../sources/02-hypostasis/README.md#compare-tertullian-on-substance)
suggests, *non ad numeri singularitatem* gives us reason to take
unity as a description of what the three share without specifying
a number of essences. A trial withholding the sole grant of `Tert25`
removes both the affirmation of one essence and the premise from
which the rule excludes three.

With the phrase given, every sense can still be identified in one
step. With only the family given, two ties now persist across all
22 keys. One essence coincides with three personal subsistences,
and three essences with one personal subsistence. Each tie crosses
numerals within the same family, so disclosing the numeral resolves
both and disclosing the family resolves neither. No tree or fixed
list can recover all four claims, although every optimum for will,
nature and suffering survives unchanged. The trial locates the
consequence of the editorial choice without settling whether
Tertullian intended an exact count.

## One wrong verdict

Even a reader who accepts the count may have reason to hesitate
over a slip marked OPEN at `Tert25`. It could be a faithful copy
for three personal subsistences or a miscopy of SUPPORTED for one
essence. Since the other 21 entries agree, the examiner would follow
the same path on either account, however ingeniously the next
question was chosen.

Here the respondent holds one of the 13 claims throughout. Each
document has one entry, and at most one entry can be replaced by
any other verdict, including BOTH. No path asks the same key twice,
since reading the same copy again would repeat its mistake. A fresh
answer on every visit would pose a different problem.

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
either claim. Knowledge that the question concerned will would have
dismissed union at once. Without that knowledge, even consulting
both witnesses cannot guarantee a choice between them.

### How much can a seventh question settle?

With all 13 candidates in play, the most we can demand is that
no two members of a robust pair survive together. **Seven adaptive
questions or eight fixed preserve all 69 robust pairs.** Several
claims may still fit the answers. The adaptive saving comes as late
as the last consultation in the following tree.

The first six keys are `362`, `431`, `451`, `Vincent14`, `553`, `2014`,
in that order. With OPEN written as `.`, OPPOSED as `-`, SUPPORTED as
`+` and BOTH as `*`, the four prefixes
`....+.`, `-...+.`, `++..+.`, `+...-.` lead to `382`. Every other
prefix leads to `681`. The reader retains each claim agreeing with at
least six of the seven entries.

For instance, `....+.` fits either claim on the Alexandrian slip if the
entry at `362` is wrong. Suffering in humanity fits if the entry at
`431` is wrong. Each account has spent its one error, so the seventh
entry must be accurate. At `382`, SUPPORTED leaves the opening pair
together, whereas OPEN identifies suffering. At `681` all three would
receive OPEN. Across 871 records, counting each original with its
clean copy and 66 possible changes, the tree reaches 226 paths and
leaves exactly the nine vulnerable pairs tied somewhere.

A fixed list has to provide for both kinds of ending. Whenever a
pair differs in exactly three places, omitting even one would let
a single error obscure the distinction. One versus three personal
subsistences therefore forces `362`, `382` and `553`. Fusion versus
one nature by number forces `Vincent14`, `681` and `2014`, while
fusion versus two personal wills also requires `451`. Of those seven
keys only `362` and `382` distinguish three personal subsistences
from suffering in humanity. We need an eighth, and only `431` and
`Gregory101` complete the list for all 69 pairs.

The same tree tells us what a reader would have to know in advance
for **exact identification**. The candidate set must contain at most
one member of each vulnerable pair. That condition suffices because
the tree separates every other pair.

The table also tells us when such a set is maximal, in the sense
that adding any further claim would spoil the guarantee. Fusion,
one nature by number and both readings of suffering occur in no
collision, so every maximal set includes all four. It also contains
one claim from each of the two `Tert25` pairs and exactly one of the
four will claims, since any two will claims can collide. The choice
of one personal will alone excludes `united`, which otherwise must
be included for maximality. This gives four sets of seven and twelve
of eight. Even with the set disclosed, each requires seven adaptive
questions or eight fixed. Here knowing more makes the answer unique
without reducing the worst-case cost.

### What if only four claims matter?

The four claims common to every maximal set invite a more modest
question. Can a reader always recognize any one of them, even
without knowing the set? With the full record the answer is yes.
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

Just three additional possibilities suffice to explain both lower
bounds. Suppose the note could also have concerned one essence,
three essences or one natural will. Even allowing these three to
share an answer, the search finds no depth-six tree for the resulting
18 pairs. Any tree for the 42 pairs must work on this smaller
collection too, while the tree for all 69 already supplies the
upper bound.

For a fixed list we can see the obstruction in the passages.
Fusion and one nature by number still require `Vincent14`, `681`
and `2014`. Since `681` opposes both one natural will and one nature
by number, the distinction between those claims rests entirely on
`451`, `553` and `2014`, forcing two more keys. Yet of the five
witnesses now required, `553` supports both one essence and suffering
in humanity and the other four leave both open. All three witnesses
needed to protect that distinction must come from elsewhere.

### Why does Vincent matter to a question about wills?

Among the witnesses forced on us by the comparison of fusion with
two personal wills, Vincent seems an unlikely authority on the
number of wills. What earns him a place is a denial about the
manner of union.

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

These are the only two distinctions to lose their protection.
The remaining 67 take six adaptive questions or seven fixed. The
apparent saving comes from asking less of the evidence. The trial
alters the editorial mapping before any copying error and gives
no reason to prefer either reading of Vincent. It does leave a
practical difficulty for a reader who has yet to learn which
reading the editor adopted.

## How much must the editor disclose?

Suppose the heading still says “one nature” and the copyist has
marked the place of one missing answer. Must the editor now tell
the reader how to understand Vincent’s *non confundendo*? The editor
may have kept the registered mapping or withheld any one of its
114 direct grants. Each of the 115 assignments admits all three
readings. The examiner commits to a fixed list of witnesses before
seeing the editor’s note, which reaches the reader intact.

It suffices to report **whether `681` lost `count(natures,two)`**.
The [Exposition following the five synods](../../sources/07-wills/case.json#L8-L15)
supplies a count of two that excludes exactly one nature. Withholding
that premise leaves the number open. Why should information about
this count suffice even when the editor’s treatment of Vincent
remains unknown? The answer turns on which editorial choices could
lead a reader to mistake one reading for another.

### When do two assignments need different labels?

For a fixed list of witnesses, each assignment of grants and each
reading it admits give a row of separate verdicts. The distance
between two rows counts the positions where they disagree. If the
editor gives two assignments the same label, the reader must be
able to tell **different readings** apart from the surviving entries
alone. There is no need to distinguish two accounts that yield the
same reading.

With up to $e$ marked erasures and $t$ arbitrary changes elsewhere,
two originals compatible with one copy can disagree only at the
erased positions or at entries charged as errors by either account.
That allows at most $e + 2t$ disagreements. Conversely, given that
many or fewer, erasing up to $e$ of them leaves at most $2t$.
Splitting the remainder into two groups of at most $t$ and copying
a different original on each group produces a single copy that
fits both.

For decidable reading equality we can now apply the
[Agda coloring criterion](../../agda/Manifestation.agda#L139-L157)
to the conflicts identified by this
[distance argument](README.md#how-many-differences-must-survive).
In a graph whose vertices
are assignments, an edge joins two that admit different readings
with rows at distance at most $e + 2t$. A reliable label depending
only on the assignment permits recovery of the reading **exactly
when it differs across every edge**. Equal labels on an edge would
require two answers to the same input. If the endpoints always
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
13,225 ordered pairs of assignments across all 22 keys. No rows
for different readings coincide. Only two comparisons differ at a single key, so only these
two can leave the reader in doubt after one marked loss.

Grant withheld for fusion | Grant withheld for exactly one nature | Only differing key
--- | --- | ---
`Vincent14` · `!fusion` | `681` · `count(natures,two)` | `2014`
`2014` · `!fusion` | `681` · `count(natures,two)` | `Vincent14`

In the first row, losing Cairo conceals the last opposition to
fusion that the numerical reading does not also face. An editor’s
note about Vincent would distinguish those two accounts. In the
second row both editors retain his denial, and the missing entry
could be Vincent’s own. The same note would then be useless.

Both rows put the withdrawal of the council’s count at one end
of the edge and an assignment retaining it at the other. One bit
about the council therefore separates both pairs of accounts,
while a constant label fails on either. The reader can leave the
interpretation of Vincent unresolved. The argument draws on the whole
collection. How many witnesses must the examiner actually consult?

### Why four witnesses are necessary

The only minimum lists contain `Vincent14`, `681`, `2014` and either `451` or `553`.
Even a reader told the whole assignment needs the first three on
a list fixed in advance. At baseline they alone distinguish fusion
from one nature by number. Each can lose that distinction if both
accounts withhold the relevant denial or count. With only two of
the three on the list, a single shared withdrawal followed by one
erasure can exhaust the evidence.

The need for a fourth appears when both accounts withhold Vincent’s
denial. Weak union and fusion are then OPEN both there and at the
council, so erasing Cairo leaves a tie. Only
[Chalcedon, final confession](../../sources/05-chalcedon/case.json)
and [Constantinople II, anathemas 4–5 and 7–8](../../sources/06-one-nature/case.json)
can break it. Each supplies union together with denials of fusion
and division, supporting `united` while opposing fusion.

For fusion against number, the first three witnesses suffice whenever
the council bits agree. Losing a difference at two of the three
would require withdrawing the council’s count on the numerical
reading and a denial of fusion on the other, precisely the two
comparisons the bit excludes. For union against either
rival the fourth witness gives SUPPORTED against OPPOSED at baseline.
To make those answers coincide, both accounts must spend their
withdrawal there. That leaves two intact differences elsewhere,
Vincent and Cairo against fusion, the council and Cairo against number.

If the fourth witness still distinguishes the readings, only one
of those other two differences need survive. Vincent leaves weak
union open because he supplies no denial of division. To leave
fusion open there too, the fusion account must withdraw his denial
of fusion. Cairo then still opposes fusion, whereas the union account
can at worst fall from SUPPORTED to OPEN there. Against number,
losing the distinction at the council requires withdrawal of its
count. The matching bit forces the union account to make that same
withdrawal, leaving Cairo intact. The exhaustive check confirms
both lists.

The limit of what an editor can tell us emerges if the heading
reads “one will”. Suppose both accounts withdraw
`count(naturalwills,two)` from [`681`, Exposition on natural volitions](../../sources/07-wills/case.json).
The council loses its ground for opposing one natural will and
still leaves the personal count open. Only [Cairo §8](../../sources/07-wills/README.md)
now distinguishes them, opposing one natural will and supporting
one personal will. Erasing `2014` leaves identical records under
the very same assignment. This is the self-loop that no editorial
note can cure.

On the Alexandrian slip the numeral told us which claims could
still be rivals. In the absence of even a family name, an early
verdict helped us choose which witness to hear next. The editor’s
bit does something more limited. It rules out rival accounts that
depend on different treatments of the council’s count. Where the
accounts agree on every editorial choice, only a surviving witness
can tell the readings apart.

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
