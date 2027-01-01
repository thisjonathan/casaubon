# Do the dialogues reveal every rule?

Augustine calls Father and Son *unum principium*, one principle, in
relation to the Holy Spirit. An exact count of one excludes
two principles and three alike. Yet [the exchange about procession](../../sources/13-procession/dialogue.txt)
asks about two and never about three. How could we tell whether a
reader who gets every answer right would make both inferences?

We might take both exclusions to follow from a single convention
about exact numbers. Casaubon gives each exclusion a separate rule,
so we can ask which inferences the answers themselves require.
Across thirteen dialogues, **18 of 61 rules suffice to preserve every
recorded answer**, and each of the eighteen is indispensable. To see
how a missing rule can escape notice even when we know every premise,
we will ask about three at two points in the exchange.

## Two grounds for the same denial

The [local Latin excerpt](../../sources/catalog.json#L238-L253) from
[Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
specifies the relation in which the count holds, *relative ad Spiritum
Sanctum*. That count alone lets speaker A deny two principles at
line 18. A’s affirmation at line 16 that the Spirit proceeds from
the Son depends on a further premise. The [mapping](../../sources/13-procession/case.json) for
`Augustine5` takes the surrounding argument to identify Father and
Son together as the Spirit’s origin. From that joint origin we can
infer the Son’s participation. If we grant only the numeral, the
question at line 16 remains OPEN in this fragment, with grounds
neither for affirmation nor for denial.

Speaker Q reads *a Patre et Filio* in the [Quicumque, Spirit clause](../../sources/catalog.json#L222-L237)
as two relations, one to the Father and one to the Son. Neither this
reading nor a collective one supplies a count of two principles.
Q adds that premise provisionally at line 20. Only the local records
were consulted.

To see what Q’s supposition adds, we start an empty session with no
readings and retain [lines 8, 15, 20, and 21](../../sources/13-procession/dialogue.txt#L8-L21).
We add the question about three while Q still assumes two. Since the
shortened exchange ends there, we can omit the commands that open
and discharge the supposition.

```text
Q uses Quicumque
A uses Augustine5
Q + count(principles,two)
Q&A ? count(principles,two)
Q&A ? count(principles,three)
```

On the question of two principles, Q can affirm what A can deny.
If we kept only conclusions the speakers share, we would have neither
answer. Pooling their premises gives BOTH. The pool retains both
counts even though they conflict, so we can reason from either one.

For three the answer is OPPOSED, since **the very counts that put
the speakers at odds each exclude three**. Casaubon displays the
proof by `principlesOneExcludesThree`. If we withhold that rule, Q’s
provisional count still lets us deny three by `principlesTwoExcludesThree`.
Only when we withhold both rules does the question about three become
OPEN in this fragment. The answer about two remains BOTH throughout.

Now suppose we ask about three just after line 22 of the original
dialogue. Q has withdrawn the count of two. A can still **deny two**,
but the rule that excludes three from two requires an **affirmation
of two**. With only the count of one to go on, the pool now gives
OPPOSED if we keep the rule from one and OPEN if we withhold it.
We can distinguish the two rule sets without changing our reading
of Augustine.

## How far does the example generalize?

The dialogue records the premises available before and after Q’s
withdrawal, but neither answer about three. Across all thirteen
dialogues we can likewise compare what the speakers actually asked
with everything they could have established on the same occasions.
We hold the grants, local premises, and readings fixed and vary
which rules we keep.

For each of the 150 recorded judgments we check two *signs*, the
claim and its denial. Failing to prove one supplies no evidence for
the other. For each missing sign in the original judgments, the [Agda certificates](../../agda/README.md)
give a constructive proof that it cannot be derived in the emitted context.

The first row shows what the finite Python trials can distinguish
from the saved verdicts alone. These include answers before commitments,
clashes, and conclusions of successful named inferences. A command naming
a deleted rule could fail on replay even if its conclusion still follows.
The second row asks how much more we could learn by including every
derivable sign, the full *closure*, in each of the same 50 combinations
of documents and local premises.

| Observation | Rules in selected proofs | Individually necessary | Distinct pairs needed to lose a sign | Possible records |
| --- | ---: | ---: | ---: | ---: |
| Recorded answers | 18 | 18 | 0 | 196,608 |
| Full closures | 34 | 32 | 4 | 16,307,453,952 |

Why do the first two numbers agree for the recorded answers?
Casaubon selects one proof per derivable sign. For every sign in
those answers, removing any rule in its selected proof loses that
sign in that context. This still allows for other proofs. The
[1994 declaration](../../sources/04-ephesus/case.json#L37-L49)
grants Mary’s title “Mother of God” directly as well as supplying
premises for inferring it. Casaubon selects the direct proof,
which survives every rule deletion.

Keeping the eighteen indispensable rules preserves all the selected
proofs. Deleting rules cannot create a proof or restore a lost one.
We can therefore keep or discard each of the remaining 43 rules
independently. Exactly $2^{43}$ rule sets reproduce the **same**
record. The last column counts how many **different** records we
can obtain if we vary all 61 rules, including the eighteen.

The four pairs in the second row all concern denials of three.
Alongside the two ways of excluding three principles, the
[trial objections](../../sources/11-counterpositions/dialogue.txt#L27-L43)
give us parallel examples for **subjects, natural wills, and operations**.
In each case a pool contains counts of both one and two. Losing
the denial of three in that pool takes two deletions.
Yet in another context one of those rules is the only way to derive
the denial, just as it was after Q withdrew the supposition. Thus
the 32 individually indispensable rules already preserve a proof
in every pair.

Why, then, do the selected proofs use 34 rules? When both counts
are available, forward search tries the inference from one first.
Whenever these judgments include one natural will or one operation,
[Constantinople III](../../sources/07-wills/case.json#L16-L21) also
supplies two. In those pools the proof from one can always be replaced.

## Why the search stops

The [sensitivity analysis](../sensitivity/README.md) tests omissions
in one context. The [support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
applies to all $2^{61}$ rule sets if we treat permission to use
each rule as a private premise of that rule. To lose a sign we must
break every proof of it. Since any change to the record loses some
sign, a minimal deletion that changes the record must already be
minimal for one of the signs it loses.

Tracing a proof back from its last step can reach only rules concluding
that sign or supplying premises for earlier steps. Of 35 distinct
[rule conclusions](../../casaubon/corpus.py#L66-L101), eight have one
such rule and 27 have two. Only `birth` feeds another rule, `title`.
All other pairs offer alternatives. At most four subsets per sign
exhaust the possibilities.

To count distinct records, consider [Cyril’s exchange](../../sources/04-ephesus/dialogue.txt#L9-L10).
The [premises](../../sources/04-ephesus/case.json#L8-L15) identify Mary’s
child with the Word. The rule `birth` attributes the child’s human
birth to the Word. That birth and his divinity together license
`title`. Wherever the title depends on rules in these contexts, it
needs both. Without the first rule we lose both conclusions in Cyril’s
exchange. With it we recover the birth alone or both conclusions,
depending on whether we keep the second. Writing $x$ and $y$ for keeping
the respective rules, we observe $(x,x\land y)$. These three outcomes
combine with two choices for each of sixteen independently observable
rules, giving $3\cdot2^{16}$ records.

The two occasions for asking about three principles show how a
pair of alternatives also gives three outcomes. If we keep the
rule from one, both answers are OPPOSED whatever we decide about
the other rule. Without the rule from one, the answer after Q’s
withdrawal is OPEN and the answer during the supposition reveals
whether we kept the rule from two. Taking the later occasion first,
we observe $(x,x\lor y)$, where $x$ stands for keeping the rule
from one and $y$ for keeping the rule from two.

Each of the four exclusion pairs thus gives three outcomes in the
full closures. Including `birth` and `title` gives us five pairs
that share no rules. Every other varying sign repeats one rule’s
value, giving $3^5\cdot2^{26}$ records.

These counts allow an editor to withhold each exclusion independently.
If all stood or fell with one convention about exact number, seeing a
reader exclude two on the strength of Augustine’s “one” would tell us
how they would answer about three.

## Offline check

The [test](../../tests/test_inquiry_minimal_rule_set.py) compares direct
closure on each subset with proof selection and omission trials.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_rule_set
```
