# Study 14 · What is restored in the universal return?

[Studies](README.md) · [Closure and pooling](../research/theory.md) · [Executable comparison](../../tests/test_restoration.py)

In Gregory of Nyssa’s dialogue the teacher defines resurrection by
what becomes of our nature. Suppose that every person rises. If human
nature is thereby restored, must every person delight in the good?
The ease with which we can say *every person* twice conceals a change
of subject. To answer the question about delight we need to know
how each will receives the good.

In the comparison that follows, even granting everyone a share in
divine goodness leaves universal enjoyment open. The argument needs
both a reason to think that the restoration of nature heals each will
and a reason to think that those who participate with healed wills
delight in the good. Even if each will is eventually healed for good,
there need never come a day when all are healed together.

This exploratory study reads three translated passages alongside a
constructed position. The small vocabulary I use to test the argument
belongs to the experiment. The thirteen registered dialogues and their
certificates remain unchanged.

## Three different subjects of predication

### Origen · Who is subjected?

In [*De principiis* I.6.1](https://www.newadvent.org/fathers/04121.htm),
Origen considers how divine goodness “may recall all His creatures to one end”.
His association of subjection to Christ with salvation gives us reason
to read subjection here in a salvific sense. Does that reading commit
him to the final salvation of every creature?

In Frederick Crombie’s translation the inquiry opens with a warning
against treating it as a settled decision. To assert that every creature
will in fact be recalled would give the proposal a certainty that the
quoted line withholds. There is a further question of scope. Even
“creature” and “human person” have different ranges. If we confine the
inquiry to human persons and suppose that all rise, we still have to
say what it is in them that returns.

### Gregory of Nyssa · What returns?

The objections about bodily age in
[*On the Soul and the Resurrection*](https://www.newadvent.org/fathers/2915.htm)
give the question a particular force. In reply the teacher defines
resurrection as “the reconstitution of our nature in its original
form.” What becomes of the many who share that nature? Later the
analogy of the grain yields “countless myriads of ears”. Both excerpts
follow William Moore and Henry Austin Wilson’s translation.

The profusion of ears makes it hard to read the return of our nature
as a return to undifferentiated numerical unity. Yet the persistence
of many persons tells us little about the persistence of estrangement
between them. For the trial below I apply the definition to the
hypothesis of universal resurrection. That gives us a restored human
nature. The selected passage supplies no explicit rule carrying us
from renewed bodily life to the disposition of every will, though
other parts of the dialogue might bear on that stronger thesis.

One reason to press the distinction is the prospect of punishment.
Could someone whose nature is restored still suffer, and for how long?

### Augustine · How long does punishment last?

In [*City of God* XXI.23](https://www.newadvent.org/fathers/120121.htm),
Augustine’s final argument from Matthew 25:46 turns on the parallel
between “punishment eternal” and “life eternal”
in Marcus Dods’s translation. To allow the penalty a very long but
finite term would break the symmetry Augustine defends. He concludes
that punishment for those condemned has no end.

An account of eternity outside temporal succession would need a further
translation into the language of duration. Even in that language the
parallel leaves open whether suffering is imposed from without or
follows from a disposition of the will. The latter possibility gives
us a way to ask how two persons might experience the same good.

## A constructed position

Suppose that all persons rise, remain distinct and participate in
divine goodness. To someone whose will remains opposed, that very
participation might be painful. On this conjecture we can account
for suffering while resistance lasts without deciding whether anyone
resists forever. Whether participation amounts to deification also
remains open. I attribute this experimental position to no historical
witness or living author.

The [offline calculation](../../tests/test_restoration.py) takes human
persons as its population. Both trials begin with **R**, the supposition
that everyone rises. To follow the argument from there I distinguish
restored human nature (**N**) from a restored will in every individual
(**W**), and universal participation (**P**) from universal conscious
enjoyment (**J**). Each of the four editorial premises below can be
admitted or withheld independently.

| Premise | Conditional admitted in the trial |
| --- | --- |
| Definition | R suffices for N |
| Participation | N suffices for P |
| Healing | N suffices for W |
| Reception | P together with W suffices for J |

Only the first conditional applies Gregory’s definition. The other
three are proposals for testing the conjecture, and none of the four
is entered as a quotation. Each licenses a positive inference. If the
premises fail to establish W, the question of healing stays open
within the trial.

Starting with R alone, we need all four premises to reach J. The
definition gives us N, from which two lines of reasoning lead to
reception. One establishes that everyone participates in the good,
the other that every will is healed. Reception requires both.

The constructed position grants P from the outset, so **the participation
premise becomes dispensable**. It might seem that the proof can now
dispense with Gregory’s definition as well. Yet we still need restored
nature as the ground for healing. Without healing we retain P while J
stays open, and even with healing we need reception to conclude that
everyone delights in the good.

| Starting commitments | Additional assumptions | Universal enjoyment |
| --- | --- | --- |
| R | Definition, participation, reception | Open |
| R and P | Definition, healing, reception | Supported |
| R and P, with endless punishment for some | Same three | Supported |
| Same commitments | Same three, plus incompatibility of endless punishment and universal enjoyment | Both |

In the first row we can derive P but lack healing. In the second
we grant P directly and admit healing. The difference in the answers
turns on what happens to the will, even though everyone participates
in both cases.

Why do the two middle rows give the same answer? The third grants
that at least one person undergoes endless punishment. The proof of
enjoyment still goes through, and nothing yet connects the duration of
punishment to a denial of enjoyment. Only the final row supplies that
connection. Since the earlier proof survives, the trial now supports
both universal enjoyment and its denial (**BOTH**). To attribute the
clash to the authors would be premature. The construction supplied
the rule of incompatibility. Universal deification remains open throughout.

Even the rows in which healing follows leave a difficulty about
duration. If each will comes to welcome the good and never again
resists it, when can we say that resistance has ceased altogether?

## Does “one end” require one time?

The trial has no clock. Its closure, the set of consequences of the
grants and admitted rules, either contains W or lacks it. A reader
who learns only that W follows cannot recover anyone’s date of healing.
Two readings of W can therefore leave the calculation untouched while
admitting different assignments of dates.

The closest [local theorem about witnesses](../research/observations.md#when-do-local-ties-combine)
explains the difference between collecting dates and finding one that
serves for everyone. In [Observations.agda](../../agda/Observations.agda),
**Independent.combine** assembles a witness for each subject into a
function. With persons as subjects and times as witnesses, the function
gives each person a date of healing. **Correlated.impossible** shows
how a single choice can fail even for two subjects. Healing that lasts,
however, gives us some latitude. A later date will serve as well.
The question is whether we can find one late enough for everyone.

Suppose a fixed nonempty population $X$ shares a time scale
$\mathbb N=\{0,1,\ldots\}$. Let $H(x,t)$ mean that the will of $x$ is
healed at $t$. Write $D(x,t)$ for lasting healing from $t$ onward,
that is, $\forall s\ge t,\ H(x,s)$. Then

$$
I = \forall x\in X\;\exists t\in\mathbb N,\ D(x,t)
\qquad
U = \exists t\in\mathbb N\;\forall x\in X,\ D(x,t).
$$

Under I each will is eventually healed for good. Under U there comes
a time from which all wills are healed for good. U allows the healing
of one person to precede that of another.

**When can the quantifiers change places?** A date that serves for
everyone serves for each person, so U always implies I. Conversely,
assuming I, well-ordering gives each person a least date $h(x)$ from
which healing lasts. The question now concerns the range of those dates.

$$
U \iff \exists B\in\mathbb N\;\forall x\in X,\ h(x)\le B.
$$

Indeed, a common date bounds every least date. Conversely, given
such a bound, every $s\ge B$ is at least $h(x)$ for every $x$.
All are therefore healed throughout the same future. For finitely
many persons we can simply take the largest of the dates.

The bound so far concerns one particular history. What would
guarantee the exchange for every possible history? On a fixed nonempty
partially ordered time scale, call a predicate persistent if it continues
to hold at every later time. The exchange works for **all persistent
predicates with given individual witnesses** exactly when the range of
every function from $X$ to that scale has an upper bound in the scale.

For sufficiency, the given witnesses form just such a function, and
persistence makes any upper bound a common witness. To see why the
condition is necessary, take any function $f$ and use $f(x)\le t$ as
the predicate. It persists and has $f(x)$ as the individual witness.
A common witness would bound the range of $f$. This argument needs
no least dates because it takes the individual witnesses as given.

**Countermodel.** Back on the natural numbers, take $X=\mathbb N$
and let $H(n,t)$ mean $n\le t$. Then $h(n)=n$. Every nonempty finite
group heals by its largest index, yet at any proposed deadline $B$
the person $n=B+1$ is still unhealed. Thus I holds and U fails.
Someone remains unhealed at every date although no one remains
unhealed forever.

The distinction matters for the reading of punishment. The person
who defeats one deadline can be healed by the next. Nor does the
size of the population settle the matter. On the very same population,
healing from $h(n)=\min(n,2)$ onward gives U at time 2. An infinite
population alone settles neither question.

**What if healing can lapse?** If H persists, H and D coincide.
Otherwise a bound on first recoveries may fail to give even a single
instant of general recovery. Two persons healed only at 0 and only
at 1 respectively have no such instant. If instead their healed times
are $\{0,1\}$ and $\{1,2\}$, they coincide at 1 but lack a common
healed future. For a single instant the exact condition is a nonempty
intersection of the sets of healed times. By using D we make the bound
apply to permanent recoveries even when earlier recoveries lapse.

### What difference would the bound make to the excerpts?

In **Origen, I.6.1**, “one end” might name a good common to all who
reach it. Suppose we turned the tentative recall into an assertion,
extended its scope to every human person and understood subjection
as lasting healing of the will. Even after those interpretive steps
we would have I. To read the end as a stage reached by all together
would add U. A bound on the dates would close precisely that gap,
but the quoted possibility supplies none.

**Gregory’s reply about bodily age** brings us closest to what might
look like a common date. Even a single resurrection day, however,
would date the reconstitution of nature. For that day to bound the
dates of healing we would need a further premise, for example that
every will is healed permanently by then. Neither the definition nor
the many ears of grain supplies that premise or a finite census.

The countermodel is especially easy to misread alongside
**Augustine, XXI.23**. At each date we can point to an unhealed
person, but we cannot point to one person who remains unhealed
forever. Suppose at least one person in $X$ undergoes punishment
forever and punishment excludes a healed will at each time. That
person would already defeat I and hence U. If punishment can coexist
with healing, the argument from equal durations alone decides neither
formula. The trial’s rule excluding enjoyment J in the face of endless
punishment is a separate assumption.

The [finite check](../../tests/test_structure_return.py) illustrates why
the distinction is easy to miss. It gives each person a set of admissible
times and joins the rows on one shared time variable. For each initial
group of size 1 through 6 and times 0 through 5, both examples give the
same rule for the earliest common time, the largest individual date.
Yet in the growing example the next person defeats each deadline from
0 through 4 in turn. Only the argument for arbitrary $B$ carries the
infinite conclusion. This temporal argument has no Agda certificate.

A single day on which all rise would thus settle less than we might
expect. To infer that all will delight in the good we still have to
explain how the restoration of our nature changes the way each will
receives it. Even if we grant lasting healing to each person, a common
future in which all are healed depends on a bound that none of these
excerpts supplies.

The comparison rests on short English selections from the linked
editions as reproduced by New Advent. The argument and tests run
offline. A defence of the proposed inferences would need wider
passages and their original languages.

~~~sh
python3.12 -B -m unittest tests.test_restoration tests.test_structure_return
~~~
