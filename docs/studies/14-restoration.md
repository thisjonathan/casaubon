# Study 14 · What is restored in the universal return?

[Studies](README.md) · [Closure and pooling](../research/theory.md) · [Executable comparison](../../tests/test_restoration.py)

Suppose that every person rises and that human nature is restored.
Must every person then delight in the good? A change of subject hides
inside the question. A claim about what human nature is can leave
undecided how any particular will responds.

This exploratory study keeps three translated passages and a constructed
position separate. Its small vocabulary belongs to the experiment.
The thirteen registered dialogues and their certificates remain unchanged.

## Three different subjects of predication

### Origen · Who is subjected?

In [*De principiis* I.6.1](https://www.newadvent.org/fathers/04121.htm),
Frederick Crombie’s translation introduces the inquiry with a warning
against treating it as a settled decision. Origen considers how divine
goodness “may recall all His creatures to one end” and associates subjection
to Christ with salvation. There are two interpretive steps here. One
takes subjection in the salvific sense. The other takes the proposed
scope as an assertion about the final state of every creature. The
second goes beyond the modality of the quoted line. Even “creature”
and “human person” have different ranges.

### Gregory of Nyssa · What returns?

In [*On the Soul and the Resurrection*](https://www.newadvent.org/fathers/2915.htm),
in the reply defining resurrection after the objections about bodily
age, the teacher calls it “the reconstitution of our nature in its original
form.” Later the grain analogy yields “countless myriads of ears”.
Both excerpts follow William Moore and Henry Austin Wilson’s translation.
The second image makes a return to undifferentiated numerical unity
hard to read off the first. The persistence of many persons and the
persistence of estrangement between them are different claims.

For the trial below I apply the definition to the hypothesis of universal
resurrection. The passage about nature supplies no explicit rule here
from renewed bodily life to the disposition of every will. Other parts
of the dialogue might bear on that stronger thesis.

### Augustine · How long does punishment last?

In [*City of God* XXI.23](https://www.newadvent.org/fathers/120121.htm),
in the final argument from Matthew 25:46, Augustine presses the parallel
between “punishment eternal” and “life eternal” in Marcus Dods’s translation.
He concludes that punishment for those condemned has no end. A reading
of the penalty as very long yet finite would break the symmetry he
defends. This argument concerns duration. Whether the suffering is
imposed from without or follows from a disposition is a separate issue.
An account of eternity outside temporal succession would need a further
translation into the language of duration.

## A constructed position

Consider a conjecture in which all persons rise, remain distinct and
participate in divine goodness. Resistance could make that participation
painful to someone whose will remains opposed. The conjecture leaves
open whether anyone resists forever. It also leaves open whether
participation amounts to deification. This is an experimental position,
with no attribution to any historical witness or living author.

The [offline calculation](../../tests/test_restoration.py) fixes the
population as human persons and takes **R** as the common supposition
that everyone rises. **N** means restored human nature, **P** universal
participation, **W** a restored will in every individual, and **J**
universal conscious enjoyment. The experiment admits four separately
switchable editorial premises.

| Premise | Conditional admitted in the trial |
| --- | --- |
| Definition | R suffices for N |
| Participation | N suffices for P |
| Healing | N suffices for W |
| Reception | P together with W suffices for J |

The definition is a use of Gregory’s formulation. The other three are
proposals for testing the conjecture. None has been entered as a quotation.
The trial treats each conditional as a positive inference. Failure to
derive W leaves it open.

With R alone and all four premises, J follows. With R and the constructed
position’s direct grant P, **the participation premise becomes dispensable**.
Healing and reception remain indispensable in either trial. The proof
that passes through nature can lose one step even as the final answer
stays fixed. In the constructed position, removing healing still leaves
P available and J open.

| Starting commitments | Additional assumptions | Universal enjoyment |
| --- | --- | --- |
| R | Definition, participation, reception | Open |
| R and P | Definition, healing, reception | Supported |
| R and P, with endless punishment for some | Same three | Supported |
| Same commitments | Same three, plus incompatibility of endless punishment and universal enjoyment | Both |

The final row grants that at least one person undergoes endless punishment
and adds a rule excluding universal enjoyment in that event. The change
to BOTH identifies the precise point where the comparison produces a
formal clash. It would be premature to attribute that clash to the authors.
The construction supplied the rule of incompatibility. Universal
deification remains open throughout.

## Does “one end” require one time?

The closest [local theorem about witnesses](../research/observations.md#when-do-local-ties-combine)
gives a precise first answer. In [Observations.agda](../../agda/Observations.agda),
**Independent.combine** assembles a witness for each subject into a
function. With persons as subjects and times as witnesses, this gives
each person a date of healing. **Correlated.impossible** shows why a
single choice can fail even for two subjects. The demand for one date
goes beyond the first theorem. What changes if healing lasts?

The trial above has no clock. Its closure contains W or lacks it according
to the grants and bridges. A reader who observes only W cannot recover
dates from it. The following two readings of W differ in which assignments
of dates they admit. Neither changes the rules of the trial.

Suppose a fixed nonempty population $X$ shares a time scale
$\mathbb N=\{0,1,\ldots\}$. Let $H(x,t)$ mean that the will of $x$ is
healed at $t$. Write $D(x,t)$ for lasting healing from $t$ onward,
that is, $\forall s\ge t,\ H(x,s)$. Then

$$
I = \forall x\in X\;\exists t\in\mathbb N,\ D(x,t)
\qquad
U = \exists t\in\mathbb N\;\forall x\in X,\ D(x,t).
$$

I says that each will is eventually healed for good. U says that
there comes a time from which all wills are healed for good.

**When can the quantifiers change places?** U always implies I.
Assuming I, each person has a least date $h(x)$ from which healing
lasts, by well-ordering. Then

$$
U \iff \exists B\in\mathbb N\;\forall x\in X,\ h(x)\le B.
$$

Indeed a common date bounds every least date. Conversely, every
$s\ge B$ is at least $h(x)$ for every $x$, so all are healed throughout
that same future. They may have begun to heal at different times.
For finitely many persons the maximum of the dates suffices.

More generally, fix a nonempty partially ordered time scale. A predicate
is persistent if it continues to hold at every later time. The exchange
works for **all persistent predicates with given individual witnesses**
exactly when the range of every function from $X$ to that scale has an
upper bound in the scale. Given the witnesses, an
upper bound works by persistence. For necessity, any function $f$
defines a persistent predicate $f(x)\le t$ witnessed at $f(x)$.
A common witness bounds $f$. This argument takes the individual
witnesses as given and needs no least dates. It distinguishes a guarantee
for all possible histories from a bound in one particular history.

**Countermodel.** Take $X=\mathbb N$ and let $H(n,t)$ mean $n\le t$.
Then $h(n)=n$. Every nonempty finite group heals by its largest index, yet
at any proposed deadline $B$ the person $n=B+1$ is still unhealed.
Thus I holds and U fails. Someone remains unhealed at every date
although no one remains unhealed forever. On the very same population,
healing from $h(n)=\min(n,2)$ onward gives U at time 2. An infinite
population alone settles neither question.

**What if healing can lapse?** If H persists, H and D coincide.
Otherwise even a bound on first recoveries need not give a single
instant of general recovery. Two persons healed only at 0 and only at
1 respectively have no such instant. If their healed times are instead
$\{0,1\}$ and $\{1,2\}$, they coincide at 1 but lack a common healed
future. For a single instant the exact condition is a nonempty
intersection of the sets of healed times. Using D makes the bound
apply to permanent recoveries even when earlier recoveries lapse.

### What difference would the bound make to the excerpts?

* In **Origen, I.6.1**, “one end” might name a common good. Even if
  the tentative recall were asserted, its scope extended to every human
  person and subjection read as lasting healing of the will, that reading
  would give I. Reading the end as a stage reached by all together
  would add U. A bound on the dates would close precisely that gap.
  The quoted possibility supplies no such bound.
* In **Gregory’s reply about bodily age**, even a single resurrection
  day would date the reconstitution of nature. It would bound the dates
  of healing only with a further premise, for example that every will
  is healed permanently by that day. Neither the definition nor the
  many ears of grain gives that premise or a finite census.
* In **Augustine, XXI.23**, suppose at least one person in $X$ undergoes
  punishment forever and punishment excludes a healed will at each
  time. That person would already defeat I, hence U. The countermodel
  cannot supply such a person. If punishment can coexist with healing,
  the argument from equal durations alone decides neither formula.
  The trial’s exclusion concerning enjoyment J is a separate assumption.

The [finite check](../../tests/test_structure_return.py) gives each person
a set of admissible times and joins the rows on one shared time variable.
For each initial group of size 1 through 6 and times 0 through 5, the
earliest common time in each example equals the largest individual date. The
growing example defeats deadlines 0 through 4 by adding the next person.
The argument for arbitrary $B$ above carries the infinite conclusion.
This temporal argument has no Agda certificate.

The passages above are short English selections from the linked editions
as reproduced by New Advent. The argument and tests run offline. Further
development would need to defend the bridges against wider passages and
their original languages.

~~~sh
python3.12 -B -m unittest tests.test_restoration tests.test_structure_return
~~~
