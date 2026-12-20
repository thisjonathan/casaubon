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

For `431`, Cyril’s second letter to Nestorius, the [local catalog,
closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109)
records *τὴν ἀρχὴν τοῦ εἶναι* in a negative clause. Its gloss reads
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.” The sole linked grant is
`!originates(mary,divine)`. The [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted.

If the title meant giving divinity its beginning, that reading would
be OPPOSED. The [wider mapping, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
asks whom Mary bore. It grants `born(child,mary,human)` and
`sameperson(child,word)`. The rule `birth` gives `born(word,mary,human)`.
With the third grant, `god(word)`, the rule `title` yields
`theotokos(mary)`. The quoted denial plays no part in this proof.
Withhold identity alone in a hypothetical reading and the title stays
OPEN. With the full mapping it is SUPPORTED. Delete the sole document
from this support and it becomes OPEN again.

## What the search covers

[Witnesses](witnesses.md) compares readings within documents.
[Silent pairs](silent-pairs.md) tests substitutions on phrase readings.
The [support search](../../casaubon/supports.py) takes one query and
a bounded pool. Here we ask for the **largest** minimal support across
all 436 ground atoms of the [typed signature](../../casaubon/corpus.py),
each with both signs. Each of the 22 [document keys](../../sources/README.md)
contributes its entire mapping or nothing. There are no speaker grants
or reading choices. Pooling closes the union of grants. Comparison by
intersection would keep only common consequences.

For a fixed sign, a support must establish it and every proper subset
must fail to establish it. An alternative singleton outside a triple
cannot disqualify that triple. So we retain every minimal set.

Process the 61 acyclic ground rules in prerequisite order. Seed each
sign with its direct singletons. For every rule concluding it, choose
one support per premise and take their union. Combine all alternatives
and discard strict supersets. Each union works by the rule. Conversely,
a derivation ends in a grant or one such rule. By induction each premise
has a retained support inside the documents used, so their union lies
inside that derivation’s support. Dropping supersets is safe because
union preserves inclusion.

A separate bound counts leaves. Allow one for a grant and otherwise
sum premise bounds, taking the maximum over alternatives. Only
`united` and `theotokos(mary)` reach three. A minimal set can contain
no document unused by its proof. Thus forward closure through size three
suffices. Across the empty pool, 22 singletons, 231 pairs and 1,540 triples,
every closure equalled the union of the singleton closures. As a further
check, for each reachable sign we pooled **all** keys failing to prove it
alone. None recovered it. By monotonicity no smaller pool of those keys can.

Why do both candidates fail? Every grant of the child’s human birth
(`431`, `451`) travels with identity and divinity. Every direct grant
of the Word’s human birth (`1994`, `553`) already travels with the
title. And every supplier of `!divided` (`451`, `553`, `2014`) also
supplies `union` and `!fusion`, completing `united` on its own.

## What the singletons establish

Each entry counts document–sign pairs once. A direct grant takes
precedence when the same document also admits a rule proof.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

The 177 supports cover 65 distinct signs, 46 granted somewhere and
19 available only by inference. The remaining 807 signs never follow.
A new verdict can still require two documents. In the [Nicaea mapping](../../sources/01-nicaea/case.json),
`Arius` grants `priorabsence(word)` and `325` grants its denial.
Together they give the only BOTH atom. Removing either leaves the
other’s sign. A signed denial differs from a constructive proof that
a derivation is impossible. OPEN means neither sign follows here.

## Split the argument instead

In the [original case 10 transcript](../../sources/10-premises/dialogue.txt),
A supplies birth and B supplies divinity. Their pooled title changes
from OPEN to SUPPORTED when B temporarily grants identity, then to BOTH
after A’s denial and back to OPEN after discharge. Here is a reduced
hypothetical trial with identity assigned to a third speaker. Both
sessions start without documents, commitments or phrase readings.

```text
use none
A + born(child,mary,human)
B + god(word)
C + sameperson(child,word)
A&B&C ? theotokos(mary)
```

The pooled turn alone shares all three premises. It gives SUPPORTED.
All seven proper subsets give OPEN, including each two-speaker pair.
For deletion trials declare all voices with `A uses none`, `B uses none`
and `C uses none` before adding the retained grants. This keeps the
question legal even with an empty voice. The singleton result depends
on how these documents bundle premises. It need not survive splitting
them or changing the rules.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_research_hidden_bridges
```

The [test](../../tests/test_research_hidden_bridges.py) exhausts the
bounds above without early stopping. These are Python checks. [Agda](../../agda/README.md)
checks emitted contexts and supplies no certificate for this census.
