# Do two natural wills imply two operations?

The human will follows the divine. In the [local account of
Constantinople III](../../sources/07-wills/README.md), that agreement
leaves two wills to count. Does each also require a distinct operation?
If so, an editor who had already recorded the two wills might think
the second numeral dispensable.

The [mapping of the Exposition](../../sources/07-wills/case.json#L8-L21)
for `681` gives one subject and two natures following the five synods.
Under “natural volitions and action” it grants two natural wills and
two operations separately, alongside concord and the denial of opposition.
I use this mapping and summary. The [linked council edition](https://www.papalencyclicals.net/councils/ecum06.htm)
remains unconsulted.

With both counts in place, the rules exclude one on each axis. In a
trial withholding only `count(operations,two)`, neither one operation
nor two can be affirmed or denied from the remaining fragment. The same
silence follows for natural wills if we restore the operations and
withhold the will count instead. This is what **OPEN** means here.
The [case study](../studies/07-wills.md) also asks about the personal
will of the acting subject. Both counts at issue here concern natural
faculties.

## Which way must the inference run?

Suppose each nature supplies one occurrence of each kind, and we count
only the distinct values those occurrences take. Two occurrences may
share a value. A single subject bears them all. Even if each will
determines the operation of its own nature, both wills could lead to
the same operation. What rules out that possibility is the **reverse**
condition. If each operation determines its nature’s will, a shared
operation would have to yield two different answers. With only two
places available, the operations must therefore number two.

This argument is an instance of
[`FacultyMap.reflectsTwo`](../../agda/Independence.agda).
In fact, for the number alone it suffices that some function from
operations to wills reach every will. Such a function is called a
surjection. It could exchange the divine and human assignments.
Requiring the function to respect both origins already guarantees
surjectivity, since each will occurs somewhere. The
[two-slot classification](../../agda/README.md#what-forces-two-natural-wills)
and the [study of links between classes](../studies/07-wills.md#can-refinement-connect-the-two-counts)
explain the resulting inequality.

How much of the correspondence must an editor actually specify?
Two slots conceal a difficulty. Once we know there are two wills we
also know which occurrences are distinct. With three slots and two
wills we would have to ask which pair shares a will. The third slot
below is a mathematical test of the inference, with no third nature
attributed to the council.

## The cost of leaving an origin unspecified

Let $W$ and $E$ assign a will and an operation to each of $n$ slots,
where $n ≥ 1$. Write $a$ for the number of distinct wills. A forward
function sends wills to operations and a reverse function sends operations
to wills. Both are total on the values that occur. They can be chosen
independently. At each slot $i$ in a set $F$ we require the forward function
to send $W(i)$ to $E(i)$. At each slot in $R$ we require the reverse function
to send $E(i)$ to $W(i)$. Either function may separately be required to be
onto. How many distinct operations can there be under these conditions?

For fixed $W$, let $w(S)$ count the different wills represented in $S$.
**Every integer between the following bounds occurs.**

* The lower bound is $\max(1, w(R))$, replaced by $a$ if the reverse function must be onto.
* The upper bound is $n - |F| + w(F)$, replaced by $a$ if the forward function must be onto.

The reverse prescriptions distinguish operations wherever R exhibits
different wills. The forward prescriptions allow at most one operation
per will inside F, while every remaining slot could contribute a fresh
operation. Surjectivity in either direction imposes the corresponding
inequality on the whole sets of values.

To see that these limits are sharp, start with operations grouped
exactly like wills. To go below $a$, keep separate the will classes
represented in R and merge the others one at a time into a represented
class (or into one chosen class if R is empty). Each will still determines
an operation, and each merged group has at most one prescribed reverse
output. The forward map is onto. This construction covers every smaller
allowed count because a reverse surjection would forbid any decrease.

To go above $a$, split off individual slots outside F, leaving together
all members of each class in F. In classes missing F entirely, one
slot stays behind. This yields exactly w(F) groups meeting F and
n − |F| singleton groups outside it. Each operation still determines
its will, reaching every will, and each will has at most one prescribed
forward output. In either construction unconstrained inputs may take
any available output. Interchanging wills and operations gives the
same result in the other direction. This finite interval theorem is
a paper argument beyond the Agda classification.

## Knowing the number or knowing the pair

For W = 001 the first two slots share a will. Digits in the first two
columns name required slots starting at zero. A dash leaves the function
free and a star requires only surjectivity. Assignments count partitions
of the labelled slots, ignoring renamings of operations.

| Forward | Reverse | Possible operation counts | Assignments |
| --- | --- | --- | --- |
| – | – | 1, 2, 3 | 5 |
| 01 | – | 1, 2 | 2 |
| – | 02 | 2, 3 | 3 |
| 01 | 02 | 2 | 1 |
| * | * | 2 | 3 |
| 02 | 01 | 1, 2, 3 | 5 |

The two rows giving only two operations differ over E = 010.
Surjections exist both ways between the two pairs of values, yet
the first will would have to yield different operations at slots 0
and 1. The fourth row excludes this assignment and forces E = 001
up to renaming. Switching the two sets of slots in that row loses
even the number. The forward inputs are now distinct and the two
reverse prescriptions ask for the same will, so neither can fail.

The bounds give a minimality test. For $a < n$, preventing an increase
requires either forward surjectivity or **every slot in every repeated
will class** in F. Otherwise a missing occurrence can split off.
For $a > 1$, preventing a decrease requires either reverse surjectivity
or **one representative of each will class** in R. Otherwise an unseen
class can merge. At $a = n$ the upper bound needs no premise, and at
$a = 1$ the lower bound needs none. Thus for 001 there are six
inclusion-minimal choices, combining forward `*` or 01 with reverse
`*`, 02 or 12.

If only the number $a$ survives, the editor must choose requirements
that work for **every** W with that count. Any omitted slot could
belong to a repeated class when $a < n$, or be the sole member of a
class when $a > 1$. Each needed direction therefore requires either
surjectivity or all slots. For two wills in three slots the six choices
become four. For two wills in two slots only the reverse direction
matters. This is why the second numeral in the Exposition carries
evidence of its own. Even the weaker numerical bridge would need a
warrant beyond the unity of the subject and the agreement of the wills.

## Offline check

The [companion](../../tests/test_inquiry_count_bridges.py) exhausts all
ordered pairs of partitions on two and three slots (4 and 25 pairs),
all total functions both ways and every subset of the slot equations
and two surjectivity requirements. Of 128 and 1,280 choices of W and
requirements respectively, 80 and 618 force the other count. The search
ends after three slots. These are hypothetical assignments outside
the registered rules.

```sh
python3.12 -B -m unittest -v tests.test_inquiry_count_bridges
```
