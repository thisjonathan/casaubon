# Do the dialogues reveal every rule?

Augustine calls Father and Son *unum principium*, one principle, in
relation to the Holy Spirit. An exact count of one excludes
two principles and three alike. Yet [the exchange about procession](../../sources/13-procession/dialogue.txt)
asks about two and never about three. Can we tell whether a
reader who gets every answer right would make both inferences?

We might take both exclusions to follow from a single convention
about exact numbers. Casaubon gives each exclusion a separate rule,
so we can ask which inferences the answers themselves require.
Across thirteen dialogues, **18 of 61 rules suffice to preserve every
recorded answer**, and each of the eighteen is indispensable.

Why can a missing rule escape notice even when we know every
premise? We will ask about three twice, first when the speakers
have two grounds for denying three and then when only Augustine’s
count remains.

## Two grounds for the same denial

The [local Latin excerpt](../../sources/catalog.json#L238-L253)
from [Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
specifies the relation in which the count holds, *relative ad Spiritum
Sanctum*. The count of one lets speaker A deny two principles at
line 18. It leaves open who shares in the Spirit’s origin.

A’s affirmation at line 16 that the Spirit proceeds from the Son
depends on a further premise. The [mapping](../../sources/13-procession/case.json)
for `Augustine5` takes the surrounding argument to identify Father
and Son together as the Spirit’s origin. From that joint origin we can infer the
Son’s participation. If we grant only the numeral, the question at
line 16 remains OPEN in this fragment, with grounds neither for
affirmation nor for denial.

For speaker Q the question runs the other way. Does naming both
Father and Son commit Q to counting two principles? Q reads *a Patre et Filio*
in the [Quicumque, Spirit clause](../../sources/catalog.json#L222-L237)
as two relations, one to the Father and one to the Son. Neither this
reading nor a collective one supplies a count of two principles.
We consulted only the local records.

The speakers disagree about the count only when Q provisionally
assumes two principles at line 20. To isolate that disagreement,
we start an empty session with no readings and retain
[lines 8, 15, 20, and 21](../../sources/13-procession/dialogue.txt#L8-L21).
The last line below adds our question about three while Q still
assumes two. Since the shortened exchange ends there, we can omit
the commands that open and discharge the supposition.

```text
Q uses Quicumque
A uses Augustine5
Q + count(principles,two)
Q&A ? count(principles,two)
Q&A ? count(principles,three)
```

On the question of two principles, Q can affirm what A can deny.
If we kept only conclusions the speakers share, we would have neither
answer. Pooling their premises with `Q&A` gives BOTH. The pool
retains both counts even though they conflict, so we can reason
from either one.

For three the answer is OPPOSED, since **the very counts that put
the speakers at odds each exclude three**. Casaubon displays the
proof from A’s count of one by `principlesOneExcludesThree`.
If we withhold that rule, Q’s provisional count still lets us
deny three by `principlesTwoExcludesThree`. Only when we withhold
both rules does the question about three become OPEN in this
fragment. The answer about two remains BOTH throughout.

Now suppose we ask about three just after line 22 of the original
dialogue. Q has withdrawn the count of two. A can still **deny two**,
but the rule that excludes three from two requires an **affirmation
of two**. With only the count of one to go on, the pool now gives
OPPOSED if we keep the rule from one and OPEN if we withhold it.
We can distinguish the two rule sets without changing our reading
of Augustine.

## How far does the example generalize?

The dialogue preserves the premises available before and after Q’s
withdrawal, but neither answer about three. How many more rules
could we identify if we knew everything the speakers could have
established on each occasion? We compare two records across all
thirteen dialogues, holding the document grants, local premises,
and readings fixed as we vary the rules.

The first record consists of the verdicts on 150 judgments,
including answers before commitments, clashes, and conclusions
of successful named inferences. A command naming a deleted rule
could fail on replay even if its conclusion still follows.

For each judgment we check two *signs*, the claim and its denial.
Failing to prove one supplies no evidence for the other. For each
missing sign in the original judgments, the [Agda certificates](../../agda/README.md)
give a constructive proof that it cannot be derived in the emitted context.

The judgments draw on 50 distinct combinations of documents and
local premises. In the second record we include every sign derivable
in each of those contexts, the full *closure*. The table gives the
results of the finite Python trials for both records.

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

The full closures include the denial of three principles that
we could prove in two ways while Q assumed two. The
[trial objections](../../sources/11-counterpositions/dialogue.txt#L27-L43)
give us parallel examples for **subjects, natural wills, and operations**.
In each exchange we pool a council’s count with the rival count
in the objection. As long as the pool contains both one and two,
losing the denial of three takes two deletions.

In each pair, however, one rule is indispensable elsewhere. For
principles and subjects, some contexts supply one without two.
For natural wills and operations, some supply two without one.
The 32 individually indispensable rules thus preserve a proof
even in the pools where both counts are available.

Why do the selected proofs use 34 rules? When both counts are
available, forward search tries the inference from one first.
Whenever these judgments include one natural will or one operation,
[Constantinople III](../../sources/07-wills/case.json#L16-L21) also
supplies two of the same kind. In both cases we can always replace
the selected proof from one with a proof from two.

## Why the search stops

How can we count the different records without examining all
$2^{61}$ rule sets in turn? The [sensitivity analysis](../sensitivity/README.md)
tests omissions in one context. To see which omissions can matter
across contexts, we treat permission to use each rule as a private
premise of that rule. The [support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
then tells us which permissions suffice for each sign.

To lose a sign we must break every proof of it. A minimal deletion
that changes the record must already be minimal for a sign it loses.
Otherwise we could restore some of the deleted rules and still
lose that sign in the same context, so the record would still differ.

We can therefore examine one sign at a time. Tracing a proof back
from its last step can reach only rules concluding that sign or
supplying premises for earlier steps. Of 35 distinct
[rule conclusions](../../casaubon/corpus.py#L66-L101), eight have one
rule to consider and 27 have two. Only `birth` feeds another rule,
`title`. All other pairs offer alternatives. With at most two
rules per sign, we need to check at most four subsets.

Four choices about which rules to keep need not produce four
different records. In [Cyril’s exchange](../../sources/04-ephesus/dialogue.txt#L9-L10),
the [premises](../../sources/04-ephesus/case.json#L8-L15) identify Mary’s
child with the Word. The rule `birth` attributes the child’s human
birth to the Word. Given the Word’s divinity, `title` then warrants
calling Mary Mother of God. Wherever the title depends on rules
in these contexts, it needs both. Without `birth` we lose both
conclusions in Cyril’s exchange. With it we recover the birth
alone or both conclusions, depending on whether we keep `title`.

If $x$ records whether we keep `birth` and $y$ whether we keep
`title`, the answers about the birth and the title give us
$(x,x\land y)$. These three outcomes combine with two choices for
each of sixteen independently observable rules, giving
$3\cdot2^{16}$ records.

The two occasions for asking about three principles show how a
pair of alternatives also gives three outcomes. If we keep the
rule from one, both answers are OPPOSED whatever we decide about
the other rule. Without the rule from one, the answer after Q’s
withdrawal is OPEN and the answer during the supposition reveals
whether we kept the rule from two. Taking the later occasion first,
we observe $(x,x\lor y)$, where $x$ stands for keeping the rule
from one and $y$ for keeping the rule from two.

In each of the four exclusion pairs, only one of the two counts
ever occurs alone in these contexts. Each pair thus gives three
outcomes in the full closures. Including `birth` and `title` gives
us five pairs that share no rules. Together they account for six
of the 32 indispensable rules, one from each exclusion pair and
both rules in Cyril’s argument. Every other varying sign records
the presence of a single rule among the remaining 26, giving
$3^5\cdot2^{26}$ records.

In counting records we have allowed an editor to withhold each
exclusion independently.
If all stood or fell with one convention about exact number, seeing a
reader exclude two on the strength of Augustine’s “one” would tell us
how they would answer about three.

## Offline check

The [test](../../tests/test_inquiry_minimal_rule_set.py) compares direct
closure on each subset of the rules relevant to a sign with the
results of proof selection and omission trials.

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_rule_set
```
