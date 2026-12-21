# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

Mary’s title offers a plausible test. One witness might describe the
child’s birth, another identify him with the Word, and a third call
the Word divine. Each pair would lack a premise. Does any signed
conclusion in this collection actually need such a bridge?

**The largest inclusion-minimal support has one document.** Even a
pair never adds a sign beyond what its members establish separately.
The unit of evidence makes the difference.

## Three premises in one fragment

The passage indexed under `431`, Cyril’s second letter to Nestorius,
concerns a possible misunderstanding of the title. In the [local catalog,
closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109),
*τὴν ἀρχὴν τοῦ εἶναι* occurs in a negative clause which the editor renders
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.” The excerpt supplies the single denial
`!originates(mary,divine)`. If the title meant that Mary gave divinity
its beginning, this passage would oppose it. Our evidence here is the
local record. Neither the [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
nor the [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was consulted separately.

Cyril’s positive argument turns on *whom* Mary bore. The [wider mapping,
Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
attributes a human birth to the child, `born(child,mary,human)`, and
identifies him with the Word, `sameperson(child,word)`. The rule
`birth` can therefore attribute that birth to the Word himself.
Together with `god(word)`, the resulting `born(word,mary,human)` gives
the rule `title` the two premises it needs to derive `theotokos(mary)`.

The quoted denial plays no part in this proof.
Withhold identity alone in a hypothetical reading and the title stays
OPEN. With the full mapping it is SUPPORTED. Delete the sole document
from this support and it becomes OPEN again.

## What the search covers

[Witnesses](witnesses.md) compares readings within documents.
[Silent pairs](silent-pairs.md) asks whether substituting
one fragment for another changes a verdict. Here the question concerns
the size of a set of documents needed for a proof. We extend the
[support search](../../casaubon/supports.py) from a single query and a
bounded pool to both signs of all 436 ground atoms in the
[typed signature](../../casaubon/corpus.py). Each of the 22
[document keys](../../sources/README.md) contributes its entire mapping
or nothing. We close the union of those grants without introducing
speaker commitments or choices of reading.

A set supports a sign minimally if it proves the sign and no proper
subset does. A proof from one document outside a given triple would
therefore tell us nothing about whether the triple was minimal. This
is why the search retains all minimal supports, including alternatives
to the first proof it finds.

The 61 ground rules are acyclic, so we can compute supports for their
premises before considering a conclusion. Each direct grant supplies
a singleton support. For a rule to contribute a further support we
choose one support for each premise and take their union, discarding
strict supersets after considering all the alternatives. Every set
constructed this way proves the conclusion. Conversely, any proof
ends in a grant or a rule application, and by induction each premise
has a retained support among the documents used in its proof. Replacing
those supports by smaller ones can only shrink their union. This
justifies discarding supersets at every stage.

An independent check puts an upper bound on the number of documents
that could be essential to a proof. A direct grant needs one leaf.
At each rule we sum the bounds for the premises and take the largest
bound among the alternative routes to its conclusion. Only `united`
and `theotokos(mary)` reach three leaves. Since a minimal support
cannot contain a document unused by its proof, it suffices to check
the empty pool, 22 singletons, 231 pairs and 1,540 triples.

In every case the pooled closure equalled the union of the individual
closures. We also took each reachable sign in turn and pooled **all**
documents that failed to prove it individually. None of these pools
recovered the missing sign, which by monotonicity rules out every
smaller pool drawn from the same documents.

## What the singletons establish

The table counts each document–sign pair once, giving a direct grant
precedence when the same document also admits a proof by rule.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

The 177 supports account for 65 distinct signs, of which 46 occur as
direct grants somewhere and 19 arise only by inference. The remaining
807 signs never follow. In a language that distinguishes an explicit
denial from the absence of a proof, the count of signs matters. A single
document may suffice for each sign even when the *verdict* requires two.
In the [Nicaea mapping](../../sources/01-nicaea/case.json), for example,
`Arius` affirms `priorabsence(word)` and `325` denies it. Only together
do they yield BOTH, the sole instance of that verdict in the full pool.
Removing either witness leaves the other’s sign, while removing both
leaves the question OPEN.

Why do the two arguments with room for three witnesses never require
them? Both fragments that grant the child’s human birth (`431`, `451`)
also grant identity and divinity, and both that directly grant the Word’s
human birth (`1994`, `553`) already grant the title. Similarly, all three
suppliers of `!divided` (`451`, `553`, `2014`) supply `union` and
`!fusion`, completing the argument for `united` within each fragment.
The [general criterion for pooling](theory.md#one-theorem-about-all-selections)
explains why looking at the distribution of premises suffices, even
in a calculus that allows cycles.

## Split the argument instead

In the [original case 10 transcript](../../sources/10-premises/dialogue.txt),
A supplies the child’s birth and B the Word’s divinity. The pooled
answer changes from OPEN to SUPPORTED when B temporarily grants
identity, then to BOTH after A’s denial and back to OPEN when the
temporary commitments are discharged. To isolate the contribution of
the third premise, the following hypothetical variant assigns identity
to a third speaker. Both sessions begin without documents, commitments
or phrase readings.

```text
use none
A + born(child,mary,human)
B + god(word)
C + sameperson(child,word)
A&B&C ? theotokos(mary)
```

All three speakers together support the title, whereas each of the
seven proper subsets of their grants leaves it OPEN. The deletion trials
declare the voices with `A uses none`, `B uses none` and `C uses none`
before adding the retained grants, so that the pooled question remains
legal even when a speaker contributes nothing.

The same rules that yielded only singleton supports for the documents
thus admit an argument that requires three speakers. Before inferring
that the historical authors reasoned independently, we would need to
defend the editorial decision to treat each document as an indivisible
unit of evidence.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_research_hidden_bridges
```

The [test](../../tests/test_research_hidden_bridges.py) exhausts the
bounds above without early stopping. These are Python checks. [Agda](../../agda/README.md)
checks emitted contexts and supplies no certificate for this census.
