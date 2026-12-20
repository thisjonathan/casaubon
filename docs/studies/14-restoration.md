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

The passages above are short English selections from the linked editions
as reproduced by New Advent. The argument and tests run offline. Further
development would need to defend the bridges against wider passages and
their original languages.

~~~sh
python3.12 -B -m unittest tests.test_restoration
~~~
