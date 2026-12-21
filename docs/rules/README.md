# What justifies transferring a predicate between two names?

If Mary’s child suffered in the flesh, on what grounds can Cyril
say that the Word suffered in the flesh? A confession of one Son
tells us how many subjects Cyril counts. To attribute the child’s
suffering to the Word we still need to know **whether the two
names designate the same person**.

In the [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L22)
used for Ephesus (`431`), the editor draws on two passages. The
account of union and birth identifies the child with the Word,
`sameperson(child,word)`. The account of suffering in §2 supplies
`suffered(child,human)`. Given both premises, the
[rule `passion`](../../casaubon/corpus.py#L68-L77) yields
`suffered(word,human)`. The name changes while the respect in which
the person suffered stays the same. The denial of suffering in his
divinity, `!suffered(word,divine)`, comes separately from the reading
of §2.

The same identification does a second job. From the child’s human
birth, `born(child,mary,human)`, the rule `birth` lets us say that
Mary bore the Word in his humanity, `born(word,mary,human)`.
Since the editor also grants that the Word is God, the rule
`title` yields *Theotokos*, Mother of God. An editor could name
the Word directly at the birth and still recover the title.
But if §2 continues to name the child, giving up the identification
would cost us the inference about suffering.
The [Ephesus study](../studies/04-ephesus.md#does-the-same-subject-carry-over-to-the-passion)
compares these readings.

## Can the inference run backwards?

In the [opening paragraph of Leo’s Letter 28, V](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* already names the Son of God.
The [case notes](../../sources/04-ephesus/README.md#god-suffered)
take the Son to be the Word and supply the human respect from
the contrast that follows. On this reading, “is said” warrants
attributing the crucifixion to him. If Leo were merely reporting
someone else’s words, we would lose the sole premise of `Leo28`.

With `crucified(word,human)` granted, the rule `cross` gives us
the Word’s suffering in the flesh. Suppose we now grant Leo’s
reader the very identification that Cyril’s reader used. Can we
conclude that Mary’s child suffered in the flesh?

**The question stays open.** Casaubon uses ground rules, each
of which specifies the exact premises and conclusion, down to
the names in each position. Only `birth` and `passion` use the
identification, and both go from `child` to `word`. Treating
`sameperson` as equality with unrestricted substitution would
let us go back from the Word to the child.

The converse of `cross` would license a different leap. Cyril’s
reader could then infer crucifixion from suffering. The present
rules leave that question open too. The [rule dependencies](../rulecheck/README.md)
show why the proofs converge on suffering even though neither
letter alone supplies what the other proof needs.

## Checking ground rules

### Two readers in a fresh dialogue

From the repository root, `python3.12 -B dialogue.py` opens a
session with no documents, commitments or readings. C and L select
their letters separately. The addition marked `+` is a hypothesis
for L alone. Its output describes the identity claim before L
accepts it.

```text
C uses 431
C ? suffered(word,human)      # SUPPORTED
C ? crucified(word,human)     # OPEN

L uses Leo28
L + sameperson(child,word)
L ? suffered(word,human)      # SUPPORTED
L ? suffered(child,human)     # OPEN
```

C’s proof cites `passion`, while L’s cites `cross` even with the
extra premise available. Each `OPEN` means that neither the claim
nor its signed denial follows from that reader’s grants and the
current rules.

In the [original exchange](../../sources/04-ephesus/dialogue.txt),
C asks about “God suffered” after choosing the reading `flesh`.
[Answers 28 and 32](../../agda/Sessions.agda#L377-L438) reuse the
same proof of identity for birth and suffering. The interpreter
works forwards and the certificate generator searches backwards
from the same grants and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The proof that no denial is derivable in Answer 32 is distinct
from a signed denial. L’s hypothetical addition lies outside
those certificates.

### What would the converse change?

Adding the converse of `cross` to a copy of the rules would create
a cycle. This Python example runs from the repository root and
leaves the shared rules unchanged.

```python
from casaubon.corpus import RULES, Rule
from casaubon.rulecheck import validate_rules

trial = RULES.copy()
trial["reverse"] = Rule(("suffered(word,human)",), "crucified(word,human)",
                        "Test the converse of cross.")
validate_rules(trial)
```

The expected `ValueError` traces a path from crucifixion to
suffering by `cross` and back by `reverse`. Each arrow runs from
a premise to a conclusion. A backward search might never visit
the cycle if it finds a direct grant of suffering or succeeds
via `passion`. The [validator](../../casaubon/rulecheck.py)
checks every alternative before considering any grants.

At import the [corpus](../../casaubon/corpus.py) validates the
complete dictionary after building the exact-count rules.
`RULE_ORDER` lists signed literals with each premise before its
conclusion. The interpreter and certificate generator still
read `RULES` in declaration order.

Rule identifiers use ASCII letters and digits, as in the Agda
emitter. Each rule needs a nonblank reason and conclusion and a
nonempty tuple or list of distinct, nonblank premises. The validator
treats literal strings as exact keys, so `union` and `!union` are
separate vertices. Rules may share premises. If several labels
supply the same edge, the cycle report uses the alphabetically
first label.

Temporary symbols outside the vocabulary are valid in a trial
graph. For corpus edits, `python3 -m casaubon check` separately
checks literals and compares the generated Agda text with the
checked-in modules. The [Agda guide](../../agda/README.md)
covers regeneration and proof coverage.
