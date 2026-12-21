# Study 14 · What is restored in the universal return?

[Studies](README.md) · [Closure and pooling](../research/theory.md) · [Executable comparison](../../tests/test_restoration.py)

Suppose that every person rises. Must every person then delight in
the good? In Gregory of Nyssa’s dialogue the teacher defines
resurrection by what becomes of our nature. The ease with which we
can say *every person* twice conceals a change of subject. In asking
about delight we have passed from the nature we share to the way
each will receives the good.

In the argument I shall consider, even granting everyone a share
in divine goodness leaves universal enjoyment open. We still need
grounds for thinking that the restoration of nature heals each will
and that those who participate with healed wills delight in the good.
There is a further difficulty in *then*. Even if each will is
eventually healed for good, there need never come a day from which
all remain healed.

In this exploratory study I read three translated passages alongside
a constructed position. The small vocabulary I use belongs to the
experiment alone, leaving the thirteen registered dialogues and their
certificates unchanged.

## Three different subjects of predication

### Origen · Who is subjected?

In [*De principiis* I.6.1](https://www.newadvent.org/fathers/04121.htm),
Origen considers how divine goodness “may recall all His creatures to one end”.
His association of subjection to Christ with salvation invites a
salvific reading of subjection here. Does that reading commit him
to the final salvation of every creature?

In Frederick Crombie’s translation the inquiry opens with a warning
against taking it for a settled decision. An affirmative answer on
the strength of the quoted line would turn the possibility of recall
into a certainty. The scope of the claim also needs care, for
“creature” and “human person” have different ranges. If we confine
ourselves to human persons and grant that all rise, we still have
to ask what it is in them that returns.

### Gregory of Nyssa · What returns?

In [*On the Soul and the Resurrection*](https://www.newadvent.org/fathers/2915.htm)
the question arises in a dispute about bodily age. The teacher answers
by defining resurrection as “the reconstitution of our nature in its original
form.” What becomes of the many who share that nature? Later in the
dialogue the analogy of the grain yields “countless myriads of ears”.
Both excerpts follow William Moore and Henry Austin Wilson’s translation.

The profusion of ears makes it hard to read the return of our nature
as a return to undifferentiated numerical unity. Yet the survival
of many distinct persons tells us little about whether estrangement
between them persists. Applying the teacher’s definition to the
hypothesis that all rise gives us a restored human nature. The
selected passage offers no explicit rule for passing from renewed
bodily life to the disposition of each will, though other parts of
the dialogue might bear on that stronger thesis.

Could someone whose nature is restored still suffer punishment,
and for how long?

### Augustine · How long does punishment last?

In [*City of God* XXI.23](https://www.newadvent.org/fathers/120121.htm),
Augustine’s final argument from Matthew 25:46 turns on the parallel
between “punishment eternal” and “life eternal” in Marcus Dods’s
translation. Even a very long but finite penalty would break the
symmetry Augustine defends. He concludes that punishment for those
condemned has no end.

An account of eternity outside temporal succession would need a
further translation into the language of duration. Even on a temporal
reading, the parallel leaves open whether suffering is imposed from
without or follows from a disposition of the will. If suffering arises
from the will’s disposition, two persons might experience the same
good quite differently.

## A constructed position

Suppose that all persons rise, remain distinct and participate in
divine goodness. To someone whose will opposes the good, that very
participation might be painful. The conjecture would explain suffering
while resistance lasts without deciding whether anyone resists
forever. Whether participation amounts to deification also remains
open. I attribute this experimental position to no historical witness
or living author.

In the [offline calculation](../../tests/test_restoration.py) I take
human persons as the population. Both trials begin with **R**, the
supposition that everyone rises. To see how far that supposition
takes us, I distinguish the restoration of human nature (**N**) from
the restoration of every individual will (**W**). A similar distinction
separates universal participation (**P**) from universal conscious
enjoyment (**J**). We can admit or withhold each of the four editorial
premises independently.

| Premise | Conditional admitted in the trial |
| --- | --- |
| Definition | R suffices for N |
| Participation | N suffices for P |
| Healing | N suffices for W |
| Reception | P together with W suffices for J |

Only the first conditional applies Gregory’s definition. I propose
the other three to test the conjecture. None of the four enters the
trial as a quotation, and each licenses a positive inference. Where
we lack grounds to infer W, the trial leaves healing open.

Starting with R alone, we need all four premises to reach J. Once
the definition gives us N, we can argue from restored nature in two
directions. Participation gives everyone a share in the good, while
healing restores each will. The two arguments meet in the premise
of reception, which requires both conclusions.

Since the constructed position grants P from the outset,
**the participation premise becomes dispensable**. Can we dispense
with Gregory’s definition as well? We still need it to establish N,
the ground on which we argue for healing. Without the healing premise,
P leaves J open. Even with every will healed, we need the premise of
reception to say why all who share in the good delight in it.

| Starting commitments | Additional assumptions | Universal enjoyment |
| --- | --- | --- |
| R | Definition, participation, reception | Open |
| R and P | Definition, healing, reception | Supported |
| R and P, with endless punishment for some | Same three | Supported |
| Same commitments | Same three, plus incompatibility of endless punishment and universal enjoyment | Both |

Everyone participates in the good in the first two rows. In the
first we derive P from restored nature but lack grounds for W.
In the second, with P granted directly, we can follow the argument
from restored nature through the healing of each will to enjoyment.

Why do the two middle rows give the same answer? The third grants
that at least one person undergoes endless punishment, yet nothing
in the proof of enjoyment depends on how long punishment lasts.
Only in the final row do we admit a rule that takes us from endless
punishment to a denial of universal enjoyment. Since the proof
survives, the trial now supports both universal enjoyment and its
denial (**BOTH**). It would be premature to attribute the clash to
the authors. The rule of incompatibility comes from the construction.
Universal deification remains open throughout.

Duration poses a difficulty even if we set punishment aside. If each
will comes to welcome the good and never again resists it, when can
we say that resistance has ceased altogether?

## Does “one end” require one time?

The trial has no clock. Its closure consists of the grants and
everything that follows from them by the admitted rules. Learning
that W belongs to that closure tells us nothing about anyone’s date
of healing. Two readings of W can thus agree on the outcome of the
calculation and differ over which assignments of dates they allow.

The closest [local theorem about witnesses](../research/observations.md#when-do-local-ties-combine)
explains how far we can get by collecting individual dates. In
[Observations.agda](../../agda/Observations.agda), **Independent.combine**
assembles the individual witnesses into a function. With persons as
subjects and times as witnesses, the function assigns a date of
healing to each person. A single choice for everyone can fail even
for two subjects, as **Correlated.impossible** shows. Lasting healing
gives us some latitude here, since any later date will serve as well.
Is there one late enough for everyone?

Suppose a fixed nonempty population $X$ shares a time scale
$\mathbb N=\{0,1,\ldots\}$. Let $H(x,t)$ mean that the will of $x$ is
healed at $t$. Write $D(x,t)$ for lasting healing from $t$ onward,
that is, $\forall s\ge t,\ H(x,s)$. Then

$$
I = \forall x\in X\;\exists t\in\mathbb N,\ D(x,t)
\qquad
U = \exists t\in\mathbb N\;\forall x\in X,\ D(x,t).
$$

Under I each will is eventually healed for good. U says that from
some time onward all wills remain healed, even if one person’s
lasting recovery began long before another’s.

**When can the quantifiers change places?** A date that serves for
everyone serves for each person, so U always implies I. For the
converse, suppose I holds. By well-ordering, each person has a least
date $h(x)$ from which healing lasts. What matters now is whether
those dates have a common upper bound.

$$
U \iff \exists B\in\mathbb N\;\forall x\in X,\ h(x)\le B.
$$

Any date from which all remain healed bounds every least date.
Conversely, given such a bound, every $s\ge B$ is at least $h(x)$
for every $x$, so all are healed throughout the same future. For
finitely many persons the largest of the dates will do.

So far we have considered a single history of healing. What would
guarantee the exchange in every possible history? On a fixed nonempty
partially ordered time scale, a predicate is persistent if, once true,
it holds at every later time. The exchange works for **all persistent
predicates with given individual witnesses** exactly when every
function from $X$ to that scale has a range bounded above in the scale.

The given witnesses form just such a function. If its range has an
upper bound, persistence makes that bound a common witness. To see
why the condition is necessary, consider any function $f$ and the
predicate $f(x)\le t$. This predicate persists, with $f(x)$ itself
as the individual witness, so a common witness would bound the range
of $f$. Because the individual witnesses are given, the argument
needs no least dates.

**Countermodel.** Back on the natural numbers, suppose $X=\mathbb N$
and $H(n,t)$ means $n\le t$. Then $h(n)=n$. Every nonempty finite
group heals by its largest index, yet at any proposed deadline $B$
the person $n=B+1$ is still unhealed. Thus I holds and U fails.

By the next date that person is healed, and someone else defeats the
new deadline. No one remains unhealed forever. On the very same
population, healing from $h(n)=\min(n,2)$ onward gives U at time 2.
An infinite population alone settles neither question.

**What if healing can lapse?** If H persists, H and D coincide.
Otherwise a bound on first recoveries may fail to give us even a
single instant at which everyone is healed. Suppose one person is
healed only at 0 and another only at 1. Their healed times have no
overlap. If instead those times are $\{0,1\}$ and $\{1,2\}$, both
are healed at 1 but they have no common healed future. A nonempty
intersection of the sets of healed times is necessary and sufficient
for a common instant. By using D we apply the bound to permanent
recoveries, however often earlier recoveries may have lapsed.

### What difference would the bound make to the excerpts?

In **Origen, I.6.1**, “one end” might name a good common to all who
reach it. Suppose we turned the tentative recall into an assertion,
took it to include every human person and understood subjection as
lasting healing of the will. Even after all those steps we could
conclude only I. To read the end as a stage from which all wills
remain healed would require U. A bound on the dates of lasting
healing would justify that further step, but the quoted possibility
supplies none.

**Gregory’s reply about bodily age** brings us closest to what might
look like a common date. Yet even if all rose on a single day,
Gregory’s definition would give us a date for the reconstitution of
our nature. To make that day an upper bound on the dates of healing
we would have to suppose, for example, that every will is permanently
healed by then. Neither the definition nor the many ears of grain
supplies that premise or a finite census.

Alongside **Augustine, XXI.23**, the difference between a succession
of unhealed persons and one person who never heals becomes decisive.
Suppose at least one person in $X$ undergoes punishment forever and
punishment excludes a healed will at each time. That same person
would defeat every proposed date of healing, so even I would fail
and with it U. If punishment can coexist with healing, the argument
from equal durations alone decides neither formula. Whether endless
punishment rules out universal enjoyment J is the separate question
we answered by stipulation in the final row of the trial.

The [finite check](../../tests/test_structure_return.py) illustrates
how easily the distinction between I and U can escape notice. It
gives each person a set of admissible times and joins the rows on
one shared time variable. For each initial group of size 1 through 6
and times 0 through 5, the earliest common time in either example
is the largest individual date in the group. What matters is how
that maximum changes as the group grows. In the uncapped example
the next person defeats each deadline from 0 through 4 in turn.
Only the argument for arbitrary $B$ carries the infinite conclusion.
This temporal argument has no Agda certificate.

Suppose, then, that every person rises on the same day. We can date
the restoration of our nature and still have no answer to the question
about delight. Even if all share in the good, we need to explain how
that restoration heals each will and why those who receive the good
with healed wills delight in it. Suppose we go further and grant
each person a date from which healing lasts. A future in which all
remain healed requires a common upper bound on the earliest such dates.
None of these excerpts supplies one.

The comparison rests on short English selections from the linked
editions as reproduced by New Advent. The argument and tests run
offline. A defence of the proposed inferences would require wider
passages in their original languages.

~~~sh
python3.12 -B -m unittest tests.test_restoration tests.test_structure_return
~~~
