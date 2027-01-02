# What justifies transferring a predicate between two names?

If Mary’s child suffered in the flesh, what entitles us to say
that the Word, the Son of God, suffered in the flesh? Cyril of
Alexandria speaks of one Son in his second letter to Nestorius.
Even if we accept that count, we still need to know whom Cyril
identifies as that Son.

One way to settle the matter would be to find Cyril naming the Word as the
sufferer in §2 itself. Our local excerpt covers the closing explanation of
Mary’s title and omits §2. We can, however, trace the argument in the [reading
of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L22) used for
Ephesus (`431`).

The editor takes from §2 the claim that Mary’s child suffered in the flesh,
`suffered(child,human)`. For the identification of the child with the Word,
`sameperson(child,word)`, the editor turns to Cyril’s account of union and
birth. Casaubon calls premises that an editor takes from a passage *grants*.

If **both names designate the same person**, we have a reason
to name the Word as the sufferer while keeping the qualification
“in the flesh”. The [rule `passion`](../../casaubon/corpus.py#L68-L77)
permits precisely this inference from the two grants. In passing
from `suffered(child,human)` to `suffered(word,human)`, we change
the name in the first place and leave `human` in the second.
The denial that the Word suffered in his divinity,
`!suffered(word,divine)`, comes separately from the reading of §2.

With the same identification, `birth` takes us from the child’s
human birth, `born(child,mary,human)`, to the claim that
Mary bore the Word in his humanity, `born(word,mary,human)`.
Since the editor also grants that the Word is God, `title`
yields *Theotokos*, Mother of God.

The [Ephesus study](../studies/04-ephesus.md#does-the-same-subject-carry-over-to-the-passion)
shows what we risk losing if we shorten the argument by naming
the Word directly at the birth. We could then dispense with the
identification and still recover the title. But if we continue
to name only the child as sufferer in our reading of §2, we
need the identification again to say that the Word suffered.

## Can the inference run backwards?

Leo gives us a way to try the change of name in the opposite
direction. In the [opening paragraph of Leo’s Letter 28, V](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* already names the Son of God as
the one said to have been crucified. The [case notes](../../sources/04-ephesus/README.md#god-suffered)
read Leo as endorsing the attribution to the Son, whom they
identify with the Word. They take the following contrast to
locate the crucifixion in his humanity. If “is said” merely
reports someone else’s words, we lose the sole grant of `Leo28`,
`crucified(word,human)`.

With that grant, the rule `cross` takes us from the Word’s
crucifixion in the flesh to his suffering in the flesh. Suppose
we now give Leo’s reader the identification Cyril’s reader used.
Can we infer that Mary’s child suffered in the flesh?

We could if we treated `sameperson` as equality and allowed
either name to replace the other wherever it occurs. Casaubon
uses *ground rules*, each of which fixes the exact premises and
conclusion down to the names in each position. Only `birth` and
`passion` use the identification, and both go **from `child` to
`word`**. Leo’s reader has the conclusion of `passion` and one
of its premises. Recovering the other premise, the child’s
suffering, would require a step from `word` to `child` that
neither rule permits.

Cyril’s reader faces a different difficulty in reversing `cross`.
Here the name stays fixed, but knowing that the Word suffered in
the flesh does not tell us how he suffered. The [rule dependencies](../rulecheck/README.md)
show where the two arguments meet. Both lead to the Word’s
suffering in the flesh, yet neither letter as read here supplies
the premises for the other’s argument.

## Checking ground rules

### Two readers in a fresh dialogue

From the repository root, `python3.12 -B dialogue.py` starts
with no documents, commitments, or readings. C and L select
their letters separately. The comments give the expected verdicts.
The `+` line reports `BEFORE COMMITMENT  OPEN` because Leo’s
excerpt alone settles neither the identity claim nor its denial.
The command then adds the identification to L’s premises alone.

```text
C uses 431
C ? suffered(word,human)      # SUPPORTED
C ? crucified(word,human)     # OPEN

L uses Leo28
L + sameperson(child,word)
L ? suffered(word,human)      # SUPPORTED
L ? suffered(child,human)     # OPEN
```

Both readers get `SUPPORTED` for the Word’s suffering. On the
next line the proof names the rule to the right of `←` and
its conclusion to the left. The indented lines under `passion`
give C’s two premises, the identification and the child’s
suffering. Under `cross` we find only the crucifixion. L’s new
hypothesis plays no part in that proof.

Each reader’s second question asks for a premise of the other’s
proof. C cannot infer the crucifixion, and L cannot infer the
child’s suffering. Each `OPEN` means that neither the claim nor
its signed denial follows from that reader’s grants, hypotheses,
and the current rules.

We can follow C’s proof back to the [original exchange](../../sources/04-ephesus/dialogue.txt),
where choosing `flesh` makes “God suffered” a question about
`suffered(word,human)`. C has already used the identification
to explain whom Mary bore.
[Answers 28 and 32](../../agda/Sessions.agda#L377-L438) reuse one
proof of identity for birth and suffering. Answer 32 also proves
that no denial of this suffering follows from C’s grants.
This is distinct from denying that the Word suffered.

The interpreter works forwards and the certificate generator
searches backwards from the same grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes),
which here exclude L’s hypothesis.

### What would the converse change?

To give C a way back from suffering to crucifixion, we might
propose the converse of `cross`. That would create a cycle.
This example runs from the repository root on a copy of the rules.

```python
from casaubon.corpus import RULES, Rule
from casaubon.rulecheck import validate_rules

trial = RULES.copy()
trial["reverse"] = Rule(("suffered(word,human)",), "crucified(word,human)",
                        "Test the converse of cross.")
validate_rules(trial)
```

The expected `ValueError` traces the cycle from suffering to
crucifixion by `reverse` and back by `cross`. Each arrow points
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
