# What justifies transferring a predicate between two names?

If Mary’s child suffered in the flesh, what entitles Cyril of
Alexandria to say that the Word, the Son of God, suffered in the
flesh? Even if we agree with Cyril that there is one Son, we
still need to know whom he identifies as that Son.

In the [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L22)
used for Ephesus (`431`), the editor takes the identification
of the child with the Word, `sameperson(child,word)`, from the
account of union and birth.
From §2 the editor takes the child’s suffering in the flesh,
`suffered(child,human)`. Casaubon calls these starting claims *grants*.

If **both names designate the same person**, we can name the
Word as the sufferer and keep the qualification “in the flesh”.
The [rule `passion`](../../casaubon/corpus.py#L68-L77) permits
exactly this change, yielding `suffered(word,human)` from the
two grants. The denial of suffering in his divinity,
`!suffered(word,divine)`, comes separately from the reading of §2.

With the same identification, `birth` takes us from the child’s
human birth, `born(child,mary,human)`, to the claim that
Mary bore the Word in his humanity, `born(word,mary,human)`.
Since the editor also grants that the Word is God, `title`
yields *Theotokos*, Mother of God.

The [Ephesus study](../studies/04-ephesus.md#does-the-same-subject-carry-over-to-the-passion)
shows why the identification matters even if we name the Word
directly at the birth. We could then recover the title without
it, but we would lose the inference about suffering if §2 still
named the child.

## Can the inference run backwards?

In the [opening paragraph of Leo’s Letter 28, V](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* already names the Son of God as
the one said to have been crucified. The [case notes](../../sources/04-ephesus/README.md#god-suffered)
identify the Son with the Word and take the following contrast
to locate the crucifixion in his humanity. If “is said” merely
reports someone else’s words, we lose the sole grant of `Leo28`,
`crucified(word,human)`.

By `cross`, the crucifixion entails the Word’s suffering in the
flesh. If we also grant Leo’s reader the identification Cyril’s
reader used, can we infer that Mary’s child suffered in the flesh?

Treating `sameperson` as equality with unrestricted substitution
would allow it. Casaubon uses *ground rules*, each of which fixes
the exact premises and conclusion down to the names in each
position. Only `birth` and `passion` use the identification,
and both go **from `child` to `word`**.

For Cyril’s reader the temptation is to reverse `cross`. Here
the name stays fixed, but knowing that the Word suffered in the
flesh does not tell us how he suffered. The [rule dependencies](../rulecheck/README.md)
show the two ways to establish his suffering. Neither letter
alone supplies the premises for the other’s argument.

## Checking ground rules

### Two readers in a fresh dialogue

From the repository root, `python3.12 -B dialogue.py` starts
with no documents, commitments or readings. C and L select
their letters separately. The `+` line reports the verdict on
the identity claim before adding it as L’s hypothesis alone.

```text
C uses 431
C ? suffered(word,human)      # SUPPORTED
C ? crucified(word,human)     # OPEN

L uses Leo28
L + sameperson(child,word)
L ? suffered(word,human)      # SUPPORTED
L ? suffered(child,human)     # OPEN
```

Although L now accepts the identification used in C’s proof by
`passion`, L’s proof still rests on `cross`. C cannot infer
crucifixion and L cannot infer the child’s suffering.
Each `OPEN` means neither the claim nor its signed denial
follows from that reader’s grants and the current rules.

In the [original exchange](../../sources/04-ephesus/dialogue.txt),
C asks about “God suffered” after choosing `flesh`.
[Answers 28 and 32](../../agda/Sessions.agda#L377-L438) reuse one
proof of identity for birth and suffering. Answer 32 also proves
that no denial of this suffering follows from C’s grants.
This is distinct from denying that the Word suffered.

The interpreter works forwards and the certificate generator
searches backwards from the same grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes),
which here exclude L’s hypothesis.

### What would the converse change?

Adding the converse of `cross` creates a cycle. This example
runs from the repository root on a copy of the rules.

```python
from casaubon.corpus import RULES, Rule
from casaubon.rulecheck import validate_rules

trial = RULES.copy()
trial["reverse"] = Rule(("suffered(word,human)",), "crucified(word,human)",
                        "Test the converse of cross.")
validate_rules(trial)
```

The expected `ValueError` traces the cycle from crucifixion to
suffering by `cross` and back by `reverse`. Each arrow points
from premise to conclusion. A backward search could miss the
cycle by finding a direct grant of suffering or a proof by
`passion`. The [validator](../../casaubon/rulecheck.py) therefore
checks every alternative before considering any grants.

At import the [corpus](../../casaubon/corpus.py) builds the exact-count
rules before validating the full dictionary.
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
checked-in modules. See the [Agda guide](../../agda/README.md)
for regeneration and proof coverage.
