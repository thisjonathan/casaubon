# Can an adaptive examiner distinguish readings with fewer witnesses?

[Investigations](README.md) · [Typed phrases](../language.md) · [Executable check](../../tests/test_inquiry_minimal_questions.py)

At Alexandria in 362, how could those who said “one hypostasis”
agree with those who said “three hypostases”? In the local reading
of [`362`, *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md),
one party counted the divine essence that Father, Son, and Spirit
share. The other counted the persons themselves, or personal
subsistences. Each accepted the other’s explanation.

Imagine a slip recording a question put to this passage. Only
*hypostasis* and the verdict SUPPORTED survive. Suppose the missing
numeral was either one or three and the speaker was counting
either essences or persons. We take the agreement at Alexandria
to give us two exact counts. A count of three persons rules out
one person, just as a count of one essence rules out three essences.
So if the numeral was one, the speaker meant essence. If it was
three, the speaker meant persons. **The answer leaves us with
the very two readings that made agreement possible.**

We need a witness who treats those two claims differently.
[Constantinople II, `553`, anathema 1](../../sources/06-one-nature/case.json)
supports both. A clue comes from [Tertullian, *Adversus Praxean*
25.1](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml).
In his gloss on John 10:30 he speaks of *ad substantiae unitatem*,
unity of substance. We use the [local excerpt](../../sources/catalog.json#L271)
(`tertullian-unity`, The Latin Library) and [case mapping](../../sources/02-hypostasis/case.json).
External editions were not consulted.
The editor takes unity of substance to license `count(essences,one)`
but leaves the technical count of hypostases open, even though the
English gloss supplies “person” for *unus*. So at `Tert25` one essence
receives SUPPORTED and three personal subsistences OPEN.

Did the Alexandrian answer help us **choose** Tertullian? Had
Alexandria returned OPPOSED, we would have had to distinguish
three essences from one person. On the editor’s reading, the
count of one essence at `Tert25` rules out three essences while
leaving one person OPEN. Alexandria has halved the number of
possibilities, but either pair calls for the same second witness.

If we consult Tertullian first, we can sometimes stop after one
answer. To see when we can save a question **even in the worst
case**, we will vary how much of the slip survives. With accurate
answers and the reference edition’s readings, a single witness
suffices for each known phrase. Only when we lose even the family
name, such as *hypostasis* or *will*, does adapting cut the worst
case from five consultations to three. We then ask how much we
can still recover if a verdict was copied wrongly or if we lack
a record of the editor’s choices.

## What does the examiner know?

A respondent chooses one of the seven phrases below without a
denial sign and fixes its sense. The examiner tries to recover
the resulting claim by naming documents one at a time. Each time
the respondent reports only the verdict on that same claim.

Each of the 22 keys names a *fragment*, the selected passages
of one document. We apply the rules separately to each fragment’s
*grants*, the premises the editor draws from it, with no local
assertions. If we pooled Alexandria’s grants with Tertullian’s,
both claims on the slip would receive SUPPORTED. We need to hear
Tertullian’s answer on its own.

If only the claim follows, the verdict is SUPPORTED. If only its
denial follows, it is OPPOSED. A denial is a claim in its own
right and can coexist with an affirmation, giving BOTH. It
doesn’t prove that an affirmation is impossible to derive.
OPEN means neither follows from this fragment under these rules.
The respondent has already chosen a sense, so AMBIGUOUS is never
a reply. We assume accurate answers until we consider
[what a copying error can hide](error-correction.md).

A *fixed list* commits the examiner to consult every witness on it.
An *adaptive* examiner can choose the next witness or stop after
each reply. Draw a branch for each possible reply and the plan
forms a tree. Its depth is the number of consultations on the
longest path. We compare that cost with the length of the list,
giving both examiners the same clues before they start.

**When the phrase is given**, at least two senses remain. Any one
key in the last column gives a different verdict for each sense
in its row, so one question is both necessary and sufficient.

| Phrase | Adaptive depth | Fixed size | All optimal first keys |
| --- | ---: | ---: | --- |
| one hypostasis | 1 | 1 | 362, Tert25, 382, 553 |
| three hypostases | 1 | 1 | 362, Tert25, 382, 553 |
| one will | 1 | 1 | 681, 2014 |
| two wills | 1 | 1 | 681, 2014 |
| one nature | 1 | 1 | 2014 |
| one incarnate nature | 1 | 1 | 2014 |
| god suffered | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 |

Only Cairo can settle either nature phrase on its own.
[Cairo, `2014`, §§4–5](../../sources/07-wills/case.json) describes
Christ’s divinity and humanity as united without blending them
or dividing Christ. That gives SUPPORTED for union without fusion
or division (the weak union reading, `united`) and OPPOSED for
fusion, leaving an exact count of one nature OPEN. Cairo can also
settle either will question, yet tells us nothing about the senses
of “one hypostasis”.

In the [study of fixed lists](witnesses.md), the examiner chooses
one list for all seven phrases without knowing which phrase the
respondent chose. The reader gets the phrase along with the answers
and so knows which row to use. At `553`, for instance, SUPPORTED
identifies one essence in the first row and three personal
subsistences in the second. The shortest lists that work across
all seven rows pair `553` with either `681` or `2014`.

## When only the family is known

With just *hypostasis* on the slip, we must recover both the
numeral and what it counts. Whether we fix the list or adapt
as we go, we know the [vocabulary family](../language.md) before
choosing witnesses. Each distinct claim in that family is a
candidate. A plus joins keys in one list and a slash separates
alternatives.

Family | Claims | Adaptive depth | Fixed size | All optimal first keys | All minimum fixed lists
--- | ---: | ---: | ---: | --- | ---
hypostasis | 4 | 2 | 2 | 362, Tert25, 382, 553 | 362 + Tert25 / Tert25 + 382 / Tert25 + 553
will | 4 | 2 | 2 | 681, 2014 | 681 + 2014
nature | 3 | 1 | 1 | 2014 | 2014
suffering | 2 | 1 | 1 | 431, Nestorius, Cyril12, Leo28, 451, 553, Gregory101 | 431 / Nestorius / Cyril12 / Leo28 / 451 / 553 / Gregory101

For **hypostasis**, starting with Tertullian gives us a chance
to finish early. SUPPORTED identifies one essence and OPPOSED
three. OPEN tells us that the speaker counted persons, since
either count of essences would have earned a definite answer.
Only then do we need a second witness. Any of `362`, `382`, and
`553` can tell us whether the speaker counted one person or three.

For **will**, the corresponding first choice is
[Constantinople III, `681`, Exposition](../../sources/07-wills/case.json).
The council counts two natural wills, the capacities for willing
that belong to Christ’s two natures. Since an exact count excludes
a rival number of the same thing, OPPOSED identifies one natural
will and SUPPORTED two. **OPEN tells us what the speaker was
counting.** Only the two claims about the will of the acting
person remain. Cairo (`2014`, §8) supports one personal will and
opposes two.

Beginning with Cairo leaves a tie either way. Cairo supports both
two natural wills and one personal will, and opposes both one natural
will and two personal wills. The council separates either pair by
leaving the personal count open, just as Tertullian did for
hypostasis. Starting with the council saves a consultation on
either natural reading, but the longest path still takes two.

**If a minimum fixed list has size at most two, the optimal
adaptive depth equals that size.** We can always ask the list
in order. Any shorter tree could ask at most one question, chosen
before hearing any reply. It would itself give a shorter fixed
list. This covers the known phrases too, however many verdicts
are possible.

Even when both plans cost two, they needn’t allow the same first
witness. A key can start a successful two-question tree exactly
when each group still tied after its verdict can be separated by
one further key. Different groups may call for different witnesses.
For a fixed pair, one key must work on every unresolved branch.
In these families every optimal first key has such a companion.

In the other two families losing the wording costs nothing.
[“One nature” and “one incarnate nature”](../../casaubon/dialogue.py#L53)
give the same three claims, so Cairo’s three answers still identify
the reading. For **suffering** there was only one phrase to begin
with. In [Cyril’s second letter, `431`, suffering and personal
identity](../../sources/04-ephesus/case.json), the child’s suffering
and his identity with the Word together yield SUPPORTED for suffering
in humanity. The direct denial yields OPPOSED for suffering in divinity.

Each claim needs its own endpoint, or *leaf*, in the tree.
With at most $v$ replies to each question, each level multiplies
the number of paths by at most $v$, giving at most $v^d$ leaves
at depth $d$. No individual fragment gives BOTH on these claims,
so there are just three possible replies. Four claims therefore
require at least two questions, two or three claims at least one.
Each family’s fixed list reaches that bound.

What if the family name reaches the reader only after the examiner
has chosen the list? Now the list must cover every row.
The only minimum list is `Tert25`, `553`, `681`, `2014`.
Both will witnesses are indispensable and Cairo already covers
nature. Every list for hypostasis includes Tertullian, and of his
three possible companions only `553` can also settle suffering.
The reader needs the family name to know which use to make of
that answer.

## A tree for the lost question

Suppose the record reads SUPPORTED at `553` and OPEN at `Tert25`,
`681`, and `2014`. With *hypostasis* on the slip, the reader can identify
three personal subsistences. With *suffering*, the same record
means suffering in humanity. If neither the examiner nor the reader
knows the family, we have to distinguish those claims from each
other too.

Even all 22 witnesses cannot recover the 16 combinations of phrase
and sense. The two nature expressions give the same claim whenever
the sense is the same. That leaves **13 distinct claims** to identify.

How would we proceed if we could choose the witnesses as we go?
Suppose we have consulted only Constantinople II (`553`) and heard
SUPPORTED. Suffering in humanity shares this verdict
with the two claims on the Alexandrian slip. The editor takes
anathema 10 to affirm that the Word was crucified in the flesh.
Under our rules, crucifixion in the flesh entails suffering in
the flesh. From anathemas 4–5 and 7–8 the editor takes union
and the denials of division and fusion. Together these premises
give us a fourth claim, union without fusion or division.

Alexandria can now tell us **which witness to consult last**.
It supports both counts on the slip and leaves both the weak
union reading and suffering in humanity open. Since the respondent
is answering about the same claim each time, OPEN at Alexandria
eliminates both counts. We can pass over Tertullian and turn to
Cairo (`2014`), which supports `united` and leaves suffering in
humanity open. If Alexandria instead gives us a second SUPPORTED,
only the counts remain. At `Tert25`, SUPPORTED means one essence
and OPEN three personal subsistences.

Whether we should consult Alexandria at all depends on the first
answer at `553`.

- **OPEN** leaves all four claims about will and just one other
  possibility, suffering in divinity. Alexandria leaves all five
  open. At Constantinople III (`681`), OPPOSED identifies one natural
  will and SUPPORTED two natural wills. If we hear OPEN again,
  `2014` gives SUPPORTED for one personal will, OPPOSED for two,
  and OPEN for suffering in divinity.
- **OPPOSED**, like SUPPORTED, rules out every will claim. We can
  again use Alexandria (`362`) to choose between Tertullian and
  Cairo. Another OPPOSED sends us to `Tert25`, where OPPOSED means
  three essences and OPEN one hypostasis counted as a person.
  If `362` gives OPEN, `2014` opposes fusion and leaves one nature
  by number open.

Two questions give at most nine leaves for 13 claims, so three
is the best possible depth. The search finds just two starting
keys that attain it, `553` and `2014`. Across its branches this
tree uses five different witnesses. Together they form one of
eight smallest fixed lists.

Why can’t we drop even one consultation from a fixed list?
For each of three pairs there is only one witness in the collection
that gives different verdicts.

- One essence and three personal subsistences require `Tert25`.
- One natural will and two personal wills require `681`.
- One and two personal wills require `2014`.

To separate one from three personal subsistences we still need
`362`, `382`, or `553`. To separate one personal will from `united`
we need `451` or `553`. If we had room for just one more witness,
only `553` could do both jobs. But `553` supports both three
personal subsistences and suffering in humanity, and the three
indispensable witnesses leave both open. We have arrived at the
record we could read two ways at the start of this section.
A fixed list needs a fifth witness, such as Alexandria.

The fixed list has to allow for this tie and for a dispute about
wills. On our tree we never need both Alexandria and `681`.
The first reply tells us which of the two to consult, and the
second can tell us whether to finish with Cairo or Tertullian.

## What if unity carries no exact count?

Tertullian follows *ad substantiae unitatem* with *non ad numeri singularitatem*.
As the [source note](../../sources/02-hypostasis/README.md#compare-tertullian-on-substance)
suggests, he may be describing what the three share without
specifying a number of essences. If we withhold the sole grant
of `Tert25` on that reading, we lose both the affirmation of one
essence and the premise from which the rule excludes three.

Now the two claims on the slip agree at all 22 keys. So do the
two that Alexandria opposes, three essences and one personal
subsistence. No choice of questions can divide claims that give
the same answer at every step. Whether we plan ahead or adapt,
we cannot identify all four claims even knowing the family.

Each tie crosses numerals, so restoring the numeral breaks both.
With the phrase given, one question still settles every sense.
All the optima for will, nature, and suffering also survive unchanged.
The trial shows how much depends on reading an exact count into
Tertullian’s words while leaving his intention unsettled.

## One wrong verdict

Suppose we accept the editor’s count at `Tert25` but have to rely
on a copy of the verdicts. The respondent has fixed one of the 13
claims. The examiner knows neither the phrase nor its family and
sees only the entries requested, one document at a time. The copyist
may have replaced at most one entry by any other verdict, including
BOTH, without marking the change. Consulting the same copy again
would repeat its mistake, so no path asks the same key twice.
Fresh answers on each visit would pose a different problem.

Now OPEN at `Tert25` could be a faithful copy for three personal
subsistences or a miscopy of SUPPORTED for one essence. Since the
other 21 entries agree, the examiner would follow the same path
on either account.

The [distance argument for one copying error](error-correction.md#how-far-apart-are-the-readings)
applies even to claims from different phrases. If two records
differ at just two keys, copying one record at the first and the
other at the second leaves one mistake on either account.
As [Agda’s pairwise incompatibility proof](../../agda/Separation.agda#L65-L83)
shows, three differences rule out a shared copy. Each difference
requires a mistake on at least one account, and each account
allows only one. We call two claims a **robust pair** if they
differ at three or more keys.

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
once. Without that knowledge, the tie can survive even if we read
all 22 entries.

### How much can a seventh question settle?

How many entries must we see to keep every distinction that a
complete copy guarantees? With all 13 claims in play, the examiner
can stop as soon as every pair of claims still possible appears
in the table above. By then at least one member of each robust
pair has been ruled out.
**Seven adaptive questions or eight fixed preserve all 69 robust pairs.**

We can wait until the last question to choose between the synodal
letter of `382` and the council of `681`. The first six keys are
`362`, `431`, `451`, `Vincent14`, `553`, `2014`, in that order.
We write OPEN as `.`, OPPOSED as `-`, SUPPORTED as `+`, and BOTH as `*`.

Suppose we see `....+.`. The copy gives SUPPORTED at `553` and
OPEN everywhere else so far. Just three claims agree with at least
five of these six entries. For either claim on the Alexandrian slip,
we would expect SUPPORTED at `362` as well. For suffering in humanity,
we would expect it at `431` instead. **We know there was a mistake
even though we cannot tell where it was.** Whichever claim the
respondent chose, we can trust the seventh entry.

The council of `681` leaves all three claims open. The letter of
`382` supports both counts and leaves suffering in humanity open.
So we ask for `382`. OPEN identifies suffering in humanity, while
SUPPORTED leaves us with the two counts. In this last case we could
go on to `Tert25` and trust its verdict too. We can stop because the
two counts form one of the nine vulnerable pairs.

Suppose instead that fusion and one nature by number both fit the
first six entries. Only Vincent and Cairo distinguish them among
these six, so each account must put the mistake at one of those
two witnesses. Again we can trust the seventh entry. This time
we need `681`. The council’s count of two natures rules out one,
while the selected grants leave fusion open.

The full plan uses the six entries as a prefix. The four prefixes
`....+.`, `-...+.`, `++..+.`, `+...-.` lead to `382`. Every other
prefix leads to `681`. The reader retains each claim agreeing with at
least six of the seven entries. Across 871 records, counting each
original with its clean copy and 66 possible changes, the tree
reaches 226 paths and leaves exactly the nine vulnerable pairs
tied somewhere. The search rules out every six-question tree.

A fixed list has to provide for both kinds of ending. Whenever a
pair differs in exactly three places, omitting even one would let
a single error obscure the distinction. That forces us to include
all three witnesses for fusion against one nature by number,
`Vincent14`, `681`, and `2014`. One versus three personal subsistences
requires `362`, `382`, and `553`, while fusion versus two personal
wills also requires `451`. Of those seven keys only `362` and
`382` distinguish three personal subsistences
from suffering in humanity. We need an eighth, and only `431` and
`Gregory101` complete the list for all 69 pairs.

To guarantee **exact identification**, we must rule out at
least one member of each vulnerable pair in advance. That suffices
because the same tree separates every other pair.

How many claims can we keep? A set is maximal if adding any
further claim would spoil the guarantee. Since fusion, one nature
by number, and both readings of suffering occur in no collision,
every maximal set includes all four. It also contains one claim
from each of the two `Tert25` pairs and exactly one of the four
will claims, since any two will claims
can collide. Only the choice of one personal will excludes `united`,
which we must otherwise include for maximality.

This gives four sets of seven and twelve of eight. Even with the
set disclosed, each requires seven adaptive questions or eight fixed.
Here knowing more makes the answer unique without reducing the
worst-case cost.

### What if only four claims matter?

Even without such a promise, the full record identifies the four
claims common to every maximal set. Fusion and one nature by
number each differ from their nearest rival at three keys, suffering
in humanity at six and suffering in divinity at five.

If the examiner knows that the original belongs to these four,
the six pairs take five adaptive questions or six fixed. In an
unsorted collection the reader must also be able to answer
“none of the four”. Each target must then be distinguished from nine
other possible originals as well as from the other three targets.
The resulting 42 pairs still require seven adaptive questions or eight fixed.
Permission to leave the other nine unnamed saves nothing unless
some can be ruled out in advance.

Just three additional possibilities suffice to explain why both
lower bounds persist. Suppose the note could also have concerned
one essence, three essences, or one natural will. Even allowing these
three to share an answer, the search finds no depth-six tree for
the resulting 18 pairs. Any tree for the 42 pairs must work on
this smaller collection too, while the tree for all 69 already
supplies the upper bound.

For a fixed list we can see the obstruction in the passages.
Fusion and one nature by number still require `Vincent14`, `681`,
and `2014`. Since `681` opposes both one natural will and one nature
by number, the distinction between those claims rests entirely on
`451`, `553`, and `2014`, forcing two more keys. Yet of the five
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

The heading reads “one nature”. This time the copyist has marked
one entry as missing and copied the rest accurately. Suppose we
lose Cairo and find OPEN at both Vincent and Constantinople III
(`681`). Can we tell fusion from a count of exactly one nature?

With Vincent’s denial withheld, both passages leave fusion open.
The council’s
[Exposition following the five synods](../../sources/07-wills/case.json#L8-L15)
counts two natures, ruling out exactly one. If instead the editor
withheld that count and kept Vincent’s denial, both passages leave
the number open and Vincent opposes fusion. **Which reading we can
rule out depends on which premise the editor withheld.**

The examiner must choose a fixed list before seeing the editor’s
note, which reaches the reader intact. The editor may keep all
114 grants in the registered mapping or withhold any one. Each
of these 115 *assignments* admits all three readings, including
union without fusion or division.

### When do two assignments need different labels?

Each reading under each assignment gives a row of verdicts from
the chosen witnesses. If two different readings can yield the
same copy, the editor’s note, or *label*, must distinguish the
assignments. When the readings agree, the reader can safely
leave the editor’s choice undecided.

With one marked loss, a single difference can disappear. With
one wrong entry, even two differences can admit a
[shared copy](../../agda/Separation.agda#L107-L121). The same
[distance argument](README.md#how-many-differences-must-survive)
covers up to $e$ marked erasures and $t$ arbitrary changes elsewhere.
Two originals that fit one copy can differ only where an entry
is missing or one account or the other requires an error.
That allows at most $e + 2t$ disagreements. Given that many or fewer,
erasing up to $e$ of them leaves at most $2t$. We can split the
remainder into two groups of at most $t$ and copy a different
original on each group. The resulting copy fits both.

Draw a dot for each assignment. Join two dots by an edge if they
allow different readings whose rows differ in at most $e + 2t$
places. For the two assignments in our example, the question is
whether any witness on the list can break the tie once Cairo is lost.

A reliable label determined by the assignment permits recovery
**exactly when the labels differ across every edge**. Otherwise
the reader could receive the same copy and label for two different
readings. If the labels differ across every edge, any explanation
that fits both copy and label gives the same answer.

This is the [Agda coloring criterion](../../agda/Manifestation.agda#L139-L157)
applied here, where we can decide whether two readings are equal.
Give each label a color. We need just enough colors to keep
adjacent dots different. An edge from a dot to itself, a
*self-loop*, makes recovery impossible
even with full disclosure. For one marked loss, every pair of
rival readings under the same label needs two distinct witnesses.

### Why the council’s count suffices

For each of the three pairs of readings, the
[calculation](../../tests/test_inquiry_minimal_questions.py) compares
13,225 ordered pairs of assignments across all 22 keys. Rows for
different readings never coincide. Only two comparisons leave a
single difference that one marked loss could erase.

Grant withheld for fusion | Grant withheld for exactly one nature | Only differing key
--- | --- | ---
`Vincent14` · `!fusion` | `681` · `count(natures,two)` | `2014`
`2014` · `!fusion` | `681` · `count(natures,two)` | `Vincent14`

The first row shows that even the rest of the collection cannot
break the tie when Cairo is missing. A note about Vincent’s
*non confundendo* would help here, since only the account for
fusion withholds his denial. In the second row both editors
retain that denial, and the missing entry could be Vincent’s own.
The same note would then be useless.

It suffices to report **whether `681` lost `count(natures,two)`**.
In both rows the editor withholds the council’s count for the
numerical reading and retains it for fusion. A constant label
fails on either row. With that one bit of information, how many
of the 22 witnesses must the examiner consult?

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

On the Alexandrian slip, the missing numeral mattered because
it would have told us which of two claims the very same verdict
supported. An editor’s note can sometimes do similar work. For
the nature question it rules out one of two accounts that treat
the council’s count differently. For the will question the two
accounts agree on every editorial choice. Once Cairo is lost, neither
a fuller note nor a better choice of questions can recover
what the speaker was counting.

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
