# Do the dialogues reveal every rule?

Augustine calls Father and Son *unum principium*, one principle, in
relation to the Holy Spirit. An exact count of one excludes
two principles and three alike. Yet [the exchange about procession](../../sources/13-procession/dialogue.txt)
asks about two and never about three. How could we tell whether a
reader who gets every answer right would make both inferences?

Casaubon gives each exclusion a separate rule. Across thirteen dialogues,
**18 of 61 rules suffice to preserve every recorded answer**, and each
of the eighteen is indispensable. We could know every premise and
still miss the rule excluding three from one, even if we thought to
ask about three.

## Two grounds for the same denial

The [local Latin excerpt](../../sources/catalog.json#L238-L253) from
[Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
specifies the relation in which the count holds, *relative ad Spiritum
Sanctum*. The [mapping](../../sources/13-procession/case.json) for
`Augustine5` also takes the surrounding argument to identify Father and
Son together as the Spirit’s origin. The numeral alone still lets speaker A
deny two principles at line 18 but leaves procession from the Son OPEN
at line 16, with grounds neither for affirmation nor for denial.

Speaker Q reads *a Patre et Filio* in the [Quicumque, Spirit clause](../../sources/catalog.json#L222-L237)
as two relations, one to the Father and one to the Son. Neither this
reading nor a collective one supplies a count of two principles.
Q adds that premise provisionally at line 20. Only the local records
were consulted.

Here are [lines 8, 15, 20 and 21](../../sources/13-procession/dialogue.txt#L8-L21)
from an empty session with no readings. We add one question at the end.
Since we stop inside Q’s supposition, we can omit the commands that
open and discharge it.

```text
Q uses Quicumque
A uses Augustine5
Q + count(principles,two)
Q&A ? count(principles,two)
Q&A ? count(principles,three)
```

Pooling the speakers’ premises gives BOTH for two principles. Q affirms
two and A can prove the denial. Keeping only conclusions they share
would give neither. For three the answer is OPPOSED, since **the very
counts that put the speakers at odds each exclude three**.

The displayed proof uses `principlesOneExcludesThree`, but
`principlesTwoExcludesThree` would do as well. Removing both rules makes
the answer about three OPEN in this fragment, leaving BOTH for two. Once the
original dialogue discharges Q’s supposition, the second rule loses
its premise. Asking about three then would expose the loss of the
first rule alone, with no change in our reading of Augustine.

## How far does the example generalize?

For all 150 judgments we vary the rules while keeping grants and
readings fixed. We check both *signs* separately because failing to
prove a claim supplies no evidence for its denial.
For each missing sign the [Agda certificates](../../agda/README.md)
give a constructive proof that it cannot be derived in the emitted context.

The finite Python trials compare verdicts on saved questions, including
answers before commitments, clashes and conclusions of successful named
inferences. Replaying a command naming a deleted rule could fail.
The second row extends the comparison to the full *closure*, everything
derivable in each of the same 50 combinations of documents and local
premises.

| Observation | Rules in selected proofs | Individually necessary | Distinct pairs needed to lose a sign | Possible records |
| --- | ---: | ---: | ---: | ---: |
| Recorded answers | 18 | 18 | 0 | 196,608 |
| Full closures | 34 | 32 | 4 | 16,307,453,952 |

Casaubon selects one proof per derivable sign. For the recorded answers,
every rule in that proof turns out to be indispensable to that sign.
Other proofs can still exist. The [1994 declaration](../../sources/04-ephesus/case.json#L37-L49)
grants Mary’s title “Mother of God” directly as well as supplying premises
for inferring it. No rule deletion touches the direct proof.

Keeping the eighteen rules preserves all selected proofs. Since further
deletions can neither create proofs nor restore lost ones, exactly
$2^{43}$ rule sets reproduce the original answers. The last column
counts how many different records we can produce by varying all 61 rules.

In the full closures, the denial of three has two proofs for principles
and, through [trial objections](../../sources/11-counterpositions/dialogue.txt#L27-L43),
for **subjects, natural wills and operations**. Each pool contains
both one and two. We must remove both rules to lose the denial
there, yet one rule in each pair is needed elsewhere. Its loss alone
changes the whole record. Together the 32 indispensable rules
preserve a route in every pair.

The selected proofs use 34 because forward search tries the route
from one first. Whenever these judgments include one natural will
or one operation, [Constantinople III](../../sources/07-wills/case.json#L16-L21) also
supplies two. In those pools the proof from one can always be replaced.

## Why the search stops

The [sensitivity analysis](../sensitivity/README.md) tests omissions
in one context. The [support argument](theory.md#constructing-the-classes-without-a-table-of-partners)
extends to all $2^{61}$ rule sets if each rule requires a private
premise permitting its use. Deletions must break every proof of a
sign to lose it. Since any change loses a sign, a minimal deletion
for the record is already minimal for one sign.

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
needs both. Writing $x$ and $y$ for keeping the respective rules,
we observe $(x,x\land y)$. Only when we keep `birth` can we tell
whether we also kept `title`.
These three outcomes combine with two choices for each of sixteen
independently observable rules, giving $3\cdot2^{16}$ records.

For full closures each of the four exclusion pairs also gives three outcomes,
$(x,x\lor y)$. Here $x$ is observable alone, and when it succeeds
it hides the contribution of $y$. The five pairs share no rules.
Every other varying sign repeats one rule’s value, giving
$3^5\cdot2^{26}$ records.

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
