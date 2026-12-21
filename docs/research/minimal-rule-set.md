# Do the dialogues reveal every rule?

Augustine calls Father and Son *unum principium* in relation to the
Holy Spirit. A reader who takes this to be an exact count can rule
out two principles. Can we tell from that answer whether the reader
would also rule out three?

The distinction matters in [the exchange about procession](../../sources/13-procession/dialogue.txt).
Casaubon gives each exclusion a separate rule, even when the two
rest on the same understanding of a numeral. Across all thirteen
dialogues, **18 of 61 rules suffice to preserve every recorded answer**.
Each of the eighteen is indispensable. Even a reader who knows all the
premises and recovers every answer can miss the inference from one
principle to the denial of three.

## Two grounds for the same denial

The [local Latin excerpt](../../sources/catalog.json#L238-L253) from
[Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
specifies the relation in which the count holds, *relative ad Spiritum
Sanctum*. The [mapping](../../sources/13-procession/case.json)
for `Augustine5` takes the surrounding argument to supply joint origin
as well. Restricting the grant to the numeral would leave procession
from the Son OPEN for A at line 16, while preserving the denial of two
at line 18. Only the local records were consulted.

Q reads *a Patre et Filio* in the [Quicumque, Spirit clause](../../sources/catalog.json#L222-L237)
as two relations. Even a collective reading would need another premise
to count two principles. Q supplies that premise provisionally at line
20. When Q and A pool their grants, the answer about two becomes BOTH.
Q affirms two and A can derive its denial. An intersection of their
separate conclusions would contain neither sign.

The first four lines below retain [lines 8, 15, 20 and 21](../../sources/13-procession/dialogue.txt#L8-L21)
from an empty session with no readings. Ending at the clash lets us
omit the surrounding supposition and its discharge. The last question
is new.

```text
Q uses Quicumque
A uses Augustine5
Q + count(principles,two)
Q&A ? count(principles,two)
Q&A ? count(principles,three)
```

The answer about three is OPPOSED. The displayed proof starts from
one, yet removing `principlesOneExcludesThree` leaves the answer intact
because `principlesTwoExcludesThree` still applies. Either rule suffices.
With both withdrawn the answer becomes OPEN in this fragment, while
the answer about two remains BOTH. After the original dialogue discharges
Q’s premise, withdrawing the first rule alone would suffice to lose the
denial of three. The difference lies in Q’s intervention. Augustine’s
words and their interpretation have stayed fixed.

## How far does the example generalize?

The [sensitivity analysis](../sensitivity/README.md) tests omissions in
a given context. The [support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
also applies if we give each rule a private premise meaning that the
editor has retained it. Here we ask which **entire records** coincide as those
choices vary together. A rule needed for one answer can be dispensable
for another.

Each of the 150 judgments records two bits, derivability of the question
and of its opposite. A signed denial is itself derivable evidence.
The [Agda certificates](../../agda/README.md) also require constructive
proofs of absence for missing signs in the emitted contexts. The trials
below are finite Python calculations. They freeze each judgment’s grants
and reading, including pre-commitment answers, clashes and conclusions
of successful named inferences. We compare the resulting verdicts alone.
Deleting a rule could also make a command naming it illegal, which is
why the trials evaluate the saved questions directly.

| Observation | Rules in selected proofs | Individually necessary | Distinct pairs needed to lose a sign | Possible records |
| --- | ---: | ---: | ---: | ---: |
| Recorded answers | 18 | 18 | 0 | 196,608 |
| Full closures | 34 | 32 | 4 | 16,307,453,952 |

The first row takes one forward proof for each present sign of an
actual question. Deleting any cited rule changes some answer. Keeping
all eighteen preserves those proofs, and deletion cannot create a proof
or restore a lost one. Thus exactly $2^{43}$ subsets reproduce the
original answers. In fact every rule in a selected proof is needed
for that very sign. This leaves room for multiple proofs. The
[1994 declaration](../../sources/04-ephesus/case.json#L37-L49)
grants Mary’s title directly as well as supplying the premises for it.
The direct proof survives every rule deletion.

The second row asks about every sign in the same 50 document and local
grant contexts. Four denials now have alternative proofs. On each of
the axes **subjects, natural wills, operations and principles**, the
rules excluding three from one and from two form a minimal deletion
pair in a pool with both counts. The [other three examples](../../sources/11-counterpositions/dialogue.txt#L27-L43)
come from trial objections. In each pair one rule is needed elsewhere,
so none is a minimal pair for changing the whole record. Forward search
chooses the route from one first. For natural wills and operations this
adds two labels beyond the 32 needed elsewhere. [Constantinople III](../../sources/07-wills/case.json#L16-L21)
supplies two of each. Whenever a recorded judgment includes a rival
count of one on either axis, it also includes the council’s count.
The 32 suffice together because they preserve
at least one route in every pair.

## Why the search stops

For a sign, only rules concluding it or recursively concluding their
premises can occur in a proof, by induction on the proof tree. Among
the 35 distinct [rule conclusions](../../casaubon/corpus.py#L66-L101),
eight have one such label and 27 have two. Only `birth` feeds another
rule, `title`. Every other two-label choice consists of alternatives.
Testing at most four subsets per sign therefore covers every restriction
of the graph. A change anywhere loses some sign, so every minimal
deletion for the record is already minimal for one sign.

The same calculation counts the records without enumerating $2^{61}$
graphs. In [Cyril’s exchange](../../sources/04-ephesus/dialogue.txt#L9-L10)
we observe the Word’s human birth and then the Marian title.
The [premises](../../sources/04-ephesus/case.json#L8-L15) make the
first depend on `birth` and the second on both rules. Wherever the
title depends on rules in these contexts, it needs both. Thus we see
$(x,x\land y)$, where $x$ and $y$ indicate retention of the two rules
in that order. With birth disabled, either choice about the title gives
the same record. With birth enabled we can tell the choices apart.
Each of the other sixteen rules is observable alone, giving $3\cdot2^{16}$
records.

Each of the four extra pairs in the second row likewise gives three
outcomes, now $(x,x\lor y)$ with $x$ the rule also observable alone.
The five pairs are disjoint and every other varying sign simply repeats
one rule’s value. Independent choices therefore give $3^5\cdot2^{26}$
records. This count lets the editor withhold individual ground rules.
Requiring every exclusion to stand or fall with a single convention
about exact number would change the space of admissible choices.

## Offline check

The [test](../../tests/test_inquiry_minimal_rule_set.py) compares direct
closure on each subset with proof selection and omission trials.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_rule_set
```
