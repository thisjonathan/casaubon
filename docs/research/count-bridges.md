# Do two natural wills imply two operations?

In the [local account of Constantinople III](../../sources/07-wills/README.md),
Christ’s human will follows his divine will. Although the wills
agree, the council distinguishes two powers of willing. It also counts two
*operations*, the natural powers by which Christ acts. Could an editor
omit the second numeral and trust a reader to infer it from the first?

The [mapping of the Exposition](../../sources/07-wills/case.json#L8-L21)
for `681` records one acting subject and two natures in the passage
following the review of the five synods. Under “natural volitions and action”
the editors record the count of wills and the count of operations
separately, alongside concord and the denial of opposition.
I use the local summary and mapping. The
[linked council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
remains unconsulted. The [case study](../studies/07-wills.md) takes up
the separate question of a personal will.

In Casaubon a count of two rules out one **of the same kind**.
If we withhold just `count(operations,two)`, we can still rule
out one natural will. But both one operation and two are **OPEN**.
The remaining premises and rules support neither claim nor its denial.
Restoring the operation count and withholding the will count leaves
the same gap for natural wills.

Even if each will has an operation, what prevents the two wills
from sharing one? We can try reading the pairing of will and
operation in each direction. Once we know which direction secures
the number, we can ask how much of the pairing we need to preserve.
A passage about the creation of a human being will then let us ask
what the number of participants tells us about the number of acts.

## Which way must the inference run?

For this experiment we go beyond Casaubon’s rules. We give each
of Christ’s two natures a *slot* in which we enter one will and
one operation. The same subject exercises all these powers, and
we count a power only once even if it appears in both slots.

Suppose each will determines which operation goes beside it.
Entering the **same operation** beside the human will and beside
the divine will satisfies this rule. Each will still picks out
just one operation.

Could we read those same entries in reverse? Suppose we must be
able to tell **from the operation alone** which will goes beside
it. The shared operation would have to give us the human will in
the human slot and the divine will in the divine slot. Only by
consulting the slot could we tell which answer to give. This
reverse rule requires distinct operations, and there is no room
for a third because we allowed just one operation per nature.

This reverse inference is an instance of
[`FacultyMap.reflectsTwo`](../../agda/Independence.agda), with
operations as inputs and wills as outputs. Requiring the answer
to agree with the will in each slot guarantees that we reach
every will, since each occurs in some slot. A function that
reaches every output is called *onto*, or a *surjection*.

For the number alone, any surjection from operations to wills
will do. One operation cannot reach both wills. Two can, even
if we send the human operation to the divine will and the divine
operation to the human will. This exchange preserves the count
but loses the pairing by nature.
The [two-slot classification](../../agda/README.md#what-forces-two-natural-wills)
and the [study of links between classes](../studies/07-wills.md#can-refinement-connect-the-two-counts)
explain why the count on the receiving end cannot be larger.

In two slots the human and divine entries still differ on both
counts. If we distribute the same powers over three slots, two
slots must share a will. Must they also share an operation?
The third slot lets us test what the numbers leave undecided
without attributing a third nature to the council.

## The cost of leaving an origin unspecified

What if we require a function to respect the pairing of will and
operation in only some slots? We can specify those slots separately
for each direction.

Let $W$ and $E$ assign a will and an operation, respectively, to
each of $n ≥ 1$ slots. For each arrangement we choose two functions
independently. The forward function takes each will in use to
an operation in use. The reverse function takes each operation in
use to a will in use.

Let $F$ and $R$ be the sets of slots where we require the forward
and reverse pairings, respectively. At each slot $i$ in $F$ the
forward function must send $W(i)$ to $E(i)$. At each slot $i$ in
$R$ the reverse function must send $E(i)$ to $W(i)$. We may also
require either or both functions to be onto.

We fix $W$, $F$, $R$, and the requirements about surjectivity.
How many distinct operations can we obtain as we vary $E$ and
choose functions that meet those requirements? Let $a$ count all
distinct wills and $w(S)$ the distinct wills in a set of slots
$S$. **Every integer between these bounds is a possible number
of operations.**

* The lower bound is $\max(1, w(R))$, replaced by $a$ if the reverse function must be onto.
* The upper bound is $n - |F| + w(F)$, replaced by $a$ if the forward function must be onto.

In $R$, different wills need different operations to read them back.
Even when $R$ is empty we have at least one slot to fill. In $F$,
each will allows only one operation, but the $n - |F|$ slots outside
it can each add a fresh one. An onto function needs at least as many
inputs as outputs. To reach all $a$ wills we need at least $a$
operations. Starting from $a$ wills we can reach at most $a$ operations.

We can reach both bounds from the same starting point. The slots
sharing a will form a *class*. Giving each class its own operation
starts the count at $a$ and lets us read the pairings in both
directions at every slot. Both functions are then onto.

If the reverse function must be onto, we are already at the
lower bound. Otherwise we keep distinct operations for the classes
represented in $R$. One by one, we give the remaining classes
the operation of a represented class. If $R$ is empty, we choose
one class to absorb the rest. Each operation then
has at most one required answer in reverse, since at most one of
the wills sharing it occurs in $R$. The forward function still
reaches every operation by sending each will to its class’s operation.

If the forward function must be onto, $a$ is the upper bound.
Otherwise we start again at $a$ and give slots outside $F$ fresh
operations one at a time, keeping each class together inside $F$. In a class
missing $F$ entirely, we leave one slot with its original operation
so that each new operation adds one to the count. We finish with
$w(F)$ groups meeting $F$ and $n - |F|$ single slots outside it.
Each will has at most one required forward answer. Every operation
still belongs to just one will, so reading backwards reaches every
will.

Each merger or split changes the count by one. Where surjectivity
is optional, unconstrained inputs may take any available output.
Interchanging wills and operations gives the same result in reverse.
This finite interval theorem is a paper argument beyond the Agda
classification.

## Knowing the number or knowing the pair

In three slots we can now ask which requirements force two
operations and which also determine where they occur. We write
$W = 001$ when slots 0 and 1 share a will and slot 2 has the other.
In the first two columns the digits identify slots where the
function must respect the pairing. A dash leaves the function
free, and a star requires only surjectivity. The last column
counts ways of grouping the labelled slots by operation, up to
renaming the operations.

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
Even $E = 010$ admits surjections both ways. Here slots 0 and 1
have different operations despite sharing a will. No function
from wills to operations could respect both entries.

Exchanging 01 and 02 in the fourth row loses even the number.
The forward inputs now differ and both reverse requirements ask
for the same will, so neither direction restricts the assignment.

Which slots matter for a given $W$? The two constructions show
where a split or merger could occur. Without forward surjectivity,
preventing an increase requires **every slot in each
repeated will class** in $F$. Any missing member could split off.
Without reverse surjectivity, preventing a decrease requires **one
representative of each class** in $R$. An unseen class could otherwise
merge. At $a = n$ no split is possible and at $a = 1$ no merger is
possible, so the corresponding requirement drops out.

For $W = 001$ we need both 0 and 1 in $F$ to prevent a split
by the slot equations alone. In $R$, either one together with 2
represents both classes. Allowing
surjectivity as an alternative in each direction gives six
minimal choices, combining forward `*` or 01 with
reverse `*`, 02, or 12. Dropping any requirement lets the counts differ.

An editor who knows only $a$ cannot tell which slots to choose
in this way. The requirements must work for **every** arrangement
with that count. Any omitted slot could belong to a repeated class
when $a < n$, or stand alone when $a > 1$. Each needed direction
therefore requires either all slots or surjectivity. For two wills
in three slots the two choices in each direction give four
combinations in place of six.

In our experiment with the *Exposition*, the two wills already
fill both slots. Neither class can split, so we need only rule
out a merger. The unity of Christ tells us who acts, and the
agreement of his wills tells us how they relate. Neither tells
us how to identify a will from an operation.

## Can we take the participants as our slots?

We allowed one operation per nature. If we turn from natural
powers to particular acts, can we allow one act per participant?

In the [extract preserved by Eusebius, *Against Marcellus* 2.2.37](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L785),
the Father says “let us make a human being” to the Word. The phrase
*ὁ συμπαρών τε καὶ συμπλάττων* goes beyond the address by describing
the Word as present and fashioning alongside. The extract even excludes
another god capable of fashioning with the Father. The
[surrounding quotations](../history/divine-plurals.md#the-sculptors-self-address)
matter because Eusebius transmits an argument he contests.

The [local reading](../../casaubon/plurals.py) credits speaker and
addressee with joint work on the human figure. Distinguishing the
two participants commits us neither to two gods nor to two distinct
acts. How many acts of fashioning does their joint work involve?

To compare two possible answers, we take the Father as reference
person and give each participant one operation label for this occasion.
A shared label reads fashioning alongside as a single act.
Different labels suggest coordinated contributions to one product,
revising the joint attribution while keeping the address,
participants, and figure fixed. An explicit distinction between
what each fashions, or an affirmation
that their action is numerically one, would help decide between
these readings.

Whom would we name if we wanted one representative for each
distinct operation? On the first reading the Word alone suffices,
and naming both counts the same act twice. On the second, omitting
the Father loses his contribution. We need both names to list the
participants either way.

This is [refinement on a fixed domain](theory.md#what-does-the-numeral-count).
Each participant has a single label, so grouping by label can only
join participants or leave them separate.
The count falls exactly when two share a label.

What if one participant does more than one thing? In [§40](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L794)
the distinction between preparing and making concerns the world.
We have no warrant to transfer it to the human figure in §37.
As a hypothetical example, though, it shows why **one operation
per participant** matters.

Suppose the Father and the Word share the act of fashioning,
and the Word also prepares the figure. We have two participants
and two operations, yet either label alone loses something the
Word does. If both prepare and both fashion, the two operations
have identical lists of participants. A set of those lists would
count just one.

The [assignment check](../../casaubon/counting.py) therefore rejects
conflicting labels before grouping and requires exactly the eligible
participants to occur. To retain several operations per participant
we can take each recorded pair of participant and operation as a
slot. Grouping pairs by participant refines grouping by operation
precisely when pairs agreeing on the participant always agree on
the operation. In our trial the Word occurs in two pairs, once
for preparing and once for fashioning. Grouping by participant
puts these pairs together, while grouping by operation separates them.

The choice of slots matters in the *Exposition* for the same
reason. If we allowed only one natural power of action per acting
subject, Christ’s single slot would leave no room for the very
distinction the council records. Giving each **nature** a slot
allows two operations. The second numeral tells us that the
council distinguishes them.

## Offline check

The [companion](../../tests/test_inquiry_count_bridges.py) exhausts all
ordered pairs of partitions on two and three slots (4 and 25 pairs),
all total functions both ways, and every subset of the slot equations
and the two surjectivity requirements. On two slots, 80 of the 128
choices of $W$ and requirements force the operation count to equal
the will count. On three slots, 618 of 1,280 do. The search ends
after three slots. These hypothetical assignments lie outside the
registered rules.

The [participant check](../../tests/test_warrant_subjects.py) compares
class membership with equality of the supplied labels and checks
representatives directly against the labels in use. It also checks
the separate counts in `681`.

```sh
python3.12 -B -m unittest -v tests.test_inquiry_count_bridges tests.test_warrant_subjects
```
