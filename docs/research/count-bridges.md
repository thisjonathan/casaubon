# Do two natural wills imply two operations?

In the [local account of Constantinople III](../../sources/07-wills/README.md),
Christ’s human will follows his divine will. Although the wills
agree, the council distinguishes two powers of willing. It also counts two
*operations*, the natural powers by which Christ acts. Could an editor
omit the second numeral and trust a reader to infer it from the first?

The [mapping of the Exposition](../../sources/07-wills/case.json#L8-L21)
for `681` records one acting subject and two natures in the passage
following the five synods. Under “natural volitions and action” the
editors take each count as a separate premise, alongside concord and
the denial of opposition. I use the local summary and mapping. The
[linked council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
remains unconsulted. The [case study](../studies/07-wills.md) takes up
the separate question of a personal will.

In Casaubon a count of two rules out one **of the same kind**.
If we withhold just `count(operations,two)`, we can still rule
out one natural will, but we lose the grounds for denying one
operation. Both one operation and two are **OPEN**. The remaining
premises and rules support neither claim nor its denial. Restoring
the operation count and withholding the will count leaves the same
gap for natural wills.

To see what would close the gap, we can try reading the link
between a will and an operation in each direction. Once we know
which direction matters, we can ask how much of the pairing we
need to recover the number. A passage about the creation of a
human being will then let us ask how much we can infer about
the number of acts from the number of participants.

## Which way must the inference run?

For this experiment we go beyond Casaubon’s rules. We give each
nature a *slot* for one will and one operation. The same subject
exercises all these powers, and we count a power only once even
if it appears in both slots.

Suppose each will determines which operation goes beside it.
We could enter the **same operation** beside the human will
and beside the divine will. Each will would still pick out
just one operation.

Now suppose we must be able to tell **from the operation alone**
which will goes beside it. A shared operation would have to give
us the human will in the human slot and the divine will in the
divine slot. Only by consulting the slot could we tell which
answer to give. The reverse rule therefore requires distinct
operations, and there is no room for a third because we allowed
just one operation per nature.

This reverse inference is an instance of
[`FacultyMap.reflectsTwo`](../../agda/Independence.agda), with
operations as inputs and wills as outputs. Requiring the answer
to agree with the will in each slot guarantees that we reach
every will, since each occurs in some slot. A function that
reaches every output is called *onto*, or a *surjection*.

For the number alone, any surjection from operations to wills
will do. One operation cannot reach both wills. Two can, even
if we exchange their human and divine assignments. Such an
exchange preserves the count but loses the pairing by nature.
The [two-slot classification](../../agda/README.md#what-forces-two-natural-wills)
and the [study of links between classes](../studies/07-wills.md#can-refinement-connect-the-two-counts)
explain why the count on the receiving end cannot be larger.

With two wills and two operations in two slots, the slots differ
on both counts. If we distribute those same powers over three
slots, does the pair that shares a will also share an operation?
The third slot lets us test what the numbers leave undecided
without attributing a third nature to the council.

## The cost of leaving an origin unspecified

Let $W$ and $E$ assign a will and an operation to each of $n ≥ 1$
slots. For each such arrangement we choose two functions
independently, each defined on all values in use and returning
only values in use. The forward function
takes wills to operations and must send $W(i)$ to $E(i)$ at every
slot $i$ in a set $F$. The reverse function takes operations to
wills and must send $E(i)$ to $W(i)$ in a set $R$. Either or both
may be required to be onto.

We fix $W$ and the requirements on both functions. How many
distinct operations can we obtain as we vary the assignment of
operations and choose functions that meet those requirements?
Let $a$ count all distinct wills
and $w(S)$ the distinct wills in a set of slots $S$. **Every
integer between these bounds is a possible number of operations.**

* The lower bound is $\max(1, w(R))$, replaced by $a$ if the reverse function must be onto.
* The upper bound is $n - |F| + w(F)$, replaced by $a$ if the forward function must be onto.

In $R$, different wills need different operations to read them back.
Even when $R$ is empty we have at least one slot to fill. In $F$,
each will allows only one operation, but the $n - |F|$ slots outside
it can each add a fresh one. An onto function needs at least as many
inputs as outputs, which explains both replacements.

Group slots sharing a will into a *class*. Give each class its own
operation, starting the count at $a$. To lower the count, keep
the classes represented in $R$ separate and merge the others one by
one into a represented class. If $R$ is empty, choose one class to
absorb the rest. Each operation has at most one required answer in
reverse, and the forward function still reaches every operation.
A reverse surjection would forbid any decrease.

To raise the count, start again at $a$. Give slots outside $F$ fresh
operations one at a time, keeping each class together inside $F$.
In a class missing $F$ entirely, leave one slot with its original
operation. We finish with $w(F)$ groups meeting $F$ and $n - |F|$
single slots outside it. Each will has at most one required forward
answer, and reading backwards still reaches every will. Forward surjectivity would forbid any increase.

Each step changes the count by one. Where coverage is optional,
unconstrained inputs may take any available output. Interchanging
wills and operations gives the same result in reverse. This finite
interval theorem is a paper argument beyond the Agda classification.

## Knowing the number or knowing the pair

For $W = 001$, slots 0 and 1 share a will. Digits in the first two
columns mark required slots, starting at zero. A dash leaves the
function free and a star requires only surjectivity. Assignments
count groupings of labelled slots up to renaming operations.

| Forward | Reverse | Possible operation counts | Assignments |
| --- | --- | --- | --- |
| – | – | 1, 2, 3 | 5 |
| 01 | – | 1, 2 | 2 |
| – | 02 | 2, 3 | 3 |
| 01 | 02 | 2 | 1 |
| * | * | 2 | 3 |
| 02 | 01 | 1, 2, 3 | 5 |

The fourth and fifth rows both force two operations. In the fourth,
the shared will at 0 and 1 requires a shared operation there.
Reading backwards at 0 and 2 keeps their operations distinct. This
leaves only $E = 001$ up to renaming. In the fifth, any pair can share.
Even $E = 010$ admits surjections both ways, though the first will would give
different answers at 0 and 1.

Exchanging 01 and 02 in the fourth row loses even the number.
The forward inputs now differ and both reverse requirements ask
for the same will, so neither direction restricts the assignment.

The constructions show exactly what we can omit. Without forward
surjectivity, preventing an increase requires **every slot in each
repeated will class** in $F$. Any missing member could split off.
Without reverse surjectivity, preventing a decrease requires **one
representative of each class** in $R$. An unseen class could otherwise
merge. At $a = n$ no split is possible and at $a = 1$ no merger is
possible, so the corresponding requirement drops out. For 001 this
gives six minimal choices, combining forward `*` or 01 with reverse
`*`, 02 or 12. Dropping any requirement lets the counts differ.

An editor who knows only $a$ must cover **every** arrangement with
that count. Any omitted slot could belong to a repeated class when
$a < n$, or stand alone when $a > 1$. Each needed direction therefore
requires either all slots or surjectivity. For two wills in three
slots the six choices become four. Back in the *Exposition*, the
two wills already fill both slots, so only a merger needs ruling
out. Neither the unity of Christ nor the agreement of his wills
supplies the reverse condition.

## Can we take the participants as our slots?

Consider counting acts of fashioning by asking who takes part.
In the [extract preserved by Eusebius, *Against Marcellus* 2.2.37](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L785),
the Father says “let us make a human being” to the Word. The phrase
*ὁ συμπαρών τε καὶ συμπλάττων* goes beyond the address by describing
the Word as present and fashioning alongside. The extract even excludes
another god capable of fashioning with the Father. Two participants
commit us neither to two gods nor to two distinct acts. The
[surrounding quotations](../history/divine-plurals.md#the-sculptors-self-address)
matter because Eusebius transmits an argument he contests.

The [local reading](../../casaubon/plurals.py) credits speaker and
addressee with joint work on the human figure. Taking the Father as
reference person, give each participant one operation label for this
occasion. A shared label reads fashioning alongside as a single act.
Different labels suggest coordinated contributions to one product,
revising the joint attribution while keeping the address, participants
and figure fixed. An explicit distinction between what each fashions,
or an affirmation that their action is numerically one, would help
decide between these readings.

Imagine naming one representative for each distinct operation. On
the first reading the Word alone suffices and naming both counts the
same act twice. On the second, omitting the Father loses his
contribution. Both names are needed to list the participants either
way. This is [refinement on a fixed domain](theory.md#what-does-the-numeral-count).
Each participant has a single label, so grouping by label can only
join participants or leave them separate. The count falls exactly
when two share a label.

Suppose the Word also prepares the figure. In [§40](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L794)
the distinction between preparing and making concerns the world.
We have no warrant to transfer it to the human figure in §37.
Trying it here shows why **one operation per participant** matters.
Even with two participants and two operations, either label alone
loses something the Word does. If both prepare and both fashion,
the two operations have identical lists of participants. A set of
those lists would count just one.

The [assignment check](../../casaubon/counting.py) therefore rejects
conflicting labels before grouping and requires exactly the eligible
participants to occur. To retain several operations per participant
one can instead take each recorded pair of participant and operation
as a slot. Grouping pairs by participant refines grouping by operation
precisely when pairs agreeing on the participant always agree on the
operation. The two pairs for the Word alone disprove that implication
in the trial.

In the *Exposition*, giving the one acting subject a single slot
would assume away the very distinction the council records. Giving
each **nature** a slot leaves room for two operations. The second
numeral tells us that the council distinguishes them.

## Offline check

The [companion](../../tests/test_inquiry_count_bridges.py) exhausts all
ordered pairs of partitions on two and three slots (4 and 25 pairs),
all total functions both ways and every subset of the slot equations
and two surjectivity requirements. Of 128 and 1,280 choices of W and
requirements respectively, 80 and 618 force the operation count to equal
the will count. The search ends after three slots. These hypothetical
assignments lie outside the registered rules.

The [participant check](../../tests/test_warrant_subjects.py) compares
class membership with equality of the supplied labels and checks
representatives directly against the labels in use. It also checks
the separate counts in `681`.

```sh
python3.12 -B -m unittest -v tests.test_inquiry_count_bridges tests.test_warrant_subjects
```
