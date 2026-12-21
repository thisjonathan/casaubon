# Which conclusions change if silence counts as denial?

[Investigations](README.md) · [Source notes](../../sources/05-chalcedon/README.md#compare-vincent-on-union) · [Executable check](../../tests/test_inquiry_negation_policy.py)

Vincent of Lérins describes the Word becoming human *uniendo se
homini, non confundendo*. The [local gloss](../../sources/catalog.json#L285-L301)
gives “uniting himself to humanity, without confusion”. Does this
exclude division too? The answer matters for one reading of “one
nature”. To sustain that reading, the argument needs evidence of
union and two exclusions, fusion and division. **A convention for
recording silence can supply the missing exclusion and so make
Vincent appear to affirm more than the editor granted him.**

In the [mapping of *Commonitorium* XIV, analogy of soul and flesh](../../sources/05-chalcedon/case.json#L28-L37),
`Vincent14` grants `union` and takes *non confundendo* to warrant
`!fusion`. A third grant, `!changed`, concerns the Word’s own change.
None settles division. The Latin comes from the catalog entry
`vincent-union`, credited to [The Latin Library](https://thelatinlibrary.com/vicentius.html).
Only the local excerpt and notes were consulted.

## When does a blank become a premise?

A signed record keeps an affirmation and its denial separately.
For each question, SUPPORTED means that only the affirmation follows,
OPPOSED that only the denial follows, BOTH that each follows and OPEN
that neither follows from this fragment under the selected rules.
Ordinarily the reader starts from direct grants and applies the
[rules](../../casaubon/corpus.py#L63-L104) until no sign can be added.
Call this closure C. For a fixed selection of questions let N(X)
contain the denial of each selected question with neither sign in X.

Two hypothetical editors fill blanks once, simultaneously. The **late**
editor prints C(G) ∪ N(C(G)) for grants G. These last entries never
enter an argument. The **early** editor instead computes C(G ∪ N(G)),
keeping every entry even if an argument subsequently challenges it.
At Vincent, both editors supply `!divided` and `!united` when all
questions are selected. Only the early editor can use `!divided`
alongside `union` and `!fusion` to establish `united`. The late
answer is OPPOSED, the early answer BOTH.

One might expect that the only risk of filling blanks early is
contradicting an answer yet to be inferred. Vincent shows why that
prediction fails. The following trial makes the two early entries
explicit, with the original question asked before and after them.

```text
use none
A uses Vincent14
A ? united
A - divided
A - united
A ? united
```

The two denials were selected before either was entered. Removing
`A - united` leaves the new affirmation intact and yields SUPPORTED.
Removing `A - divided` instead leaves only opposition. With neither,
the question stays OPEN. Thus **one** default suffices to change
another answer by inference, the minimum possible. On the more
cautious [reading of *non confundendo*](fragile-readings.md) that
withholds `!fusion`, the same intervention fails. Two defaults now
suffice. Filling every blank conceals this editorial difference.

## How often does a denial produce an affirmation?

The calculation keeps all 22 documents separate. It asks about the
65 unsigned atoms occurring in grants, rule bodies or conclusions,
selecting all 65 for both policies. Each cell records one question
against one fragment, without pooling or additional speaker premises.

| Ordinary | Late | Early | Cells |
| --- | --- | --- | ---: |
| OPEN | OPPOSED | OPPOSED | 1249 |
| OPEN | OPPOSED | BOTH | 4 |
| SUPPORTED | SUPPORTED | BOTH | 15 |
| SUPPORTED | SUPPORTED | SUPPORTED | 86 |
| OPPOSED | OPPOSED | OPPOSED | 76 |

Of the 1,253 open cells, four gain an argument as well as a denial.
All concern `united`. Where Vincent needs one exclusion, `431`,
`1994` and `681` each need both. In contrast, at `451`, `553`
and `2014` both exclusions already accompany union. The very same
early BOTH on `united` there arises solely because the editor denies
a conclusion before deriving it.

Those three cases belong with twelve other premature denials.
They concern the Word’s human birth and the Marian title at `431`
and `451`, suffering in the flesh at `431`, `553` and `Leo28`,
honour reaching the prototype at `787`, and procession from each
of Father and Son at `1439` and `Augustine5`. No ordinary proof
is lost. Even where the editors agree, as on divine suffering at
`Leo28`, their shared OPPOSED erases the [distinction from Cyril’s
express denial](../language.md#what-a-document-can-settle).

## Can agreement hide a rule effect?

The [supplier theorem](theory.md#one-theorem-about-all-selections)
concerns unions of fixed document premises. Here the extra premises
depend on the gaps in each record. Even the [single objection
experiment](translation-loss.md#one-hypothetical-denial-at-a-time)
cannot detect two defaults needed together. A property of the rules
explains the result for **any selection** of blanks.

Every late sign survives early, since a question still open after
inference was blank at the outset. Relative to ordinary closure,
an early default itself contributes a sign missing from the late
record exactly when its question becomes supported by inference
alone. For any further gain, take the first rule in a proof to
produce a sign outside ordinary closure and the defaults. Some
premise must be a new denial, since ordinary closure already contains
every consequence of its own signs. Only two rules consume denials.

* `united` needs union and the denials of fusion and division.
* `healing` needs the maxim `requires(intellect)` and `!mind(word)`
  to conclude `!healed(intellect)`.

Neither output feeds another rule. Thus checking those two bodies
against ordinary closure plus early defaults exhausts the possible
cascades. In fact, **running the rules again on the late record
recovers every cascade**. The only defaults the late editor lacks
are denials of inferred affirmations. None can feed these rules,
since no rule concludes `fusion`, `divided` or `mind(word)`.
This second pass would recover all four new affirmations in the
table while avoiding the fifteen premature denials.

There is a further difficulty with healing. Whereas a new affirmation
always distinguishes the editors, a denial derived by the early
editor can already be on the late editor’s printed page.

Consider the [reader of Gregory’s Letter 101](../../sources/12-gregory/README.md),
Ep. CI, the argument against a Christ without a human mind
([edition link](https://www.newadvent.org/fathers/3103a.htm), unconsulted).
With the maxim alone, filling only the mind blank makes healing
OPPOSED early and OPEN late. Filling the healing blank too makes
both answers OPPOSED. The maxim and one default are the smallest
possible inputs for a cascade. Both rules require a positive grant
that no rule supplies, and at least one denial must be new.
If the reader instead grants healing as in
[case 12](../../sources/12-gregory/dialogue.txt), the early denial of
mind brings healing to BOTH while the late answer remains SUPPORTED.
The [full fragment](../../sources/12-gregory/case.json) `Gregory101`
affirms the mind directly, blocking that default. The experiment
changes what a reader supplies to the argument. It gives no reason
to attribute a denial of mind to Gregory.

[Healing.agda](../../agda/Healing.agda) distinguishes the explicit
objection in `Reports.conflict` from constructive negation, a function
into the empty type. Neither a blank nor a proof that a sign lacks
a derivation supplies its signed opposite. The timing argument here
is a paper proof about the current rules. The hypothetical records
have no new Agda certification.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_negation_policy
```

The [companion](../../tests/test_inquiry_negation_policy.py) checks
the table by forward closure and independent backward search. It
also varies which blanks may be filled in the 22 fragments, the
alternative Vincent mapping and all four subsets of the reader’s
two grants. For each context it exhausts subsets of the three
questions whose denials feed rules, healing (which can mask a
result), and every affirmation inferred beyond direct grants.
Other choices cannot affect the difference, since they neither
supply a rule nor contradict an inferred affirmation and any new
denial they print occurs on both sides. The search stops after
848 selections across those 27 contexts. The findings concern
these mappings and the registered rules, leaving the authors’
commitments beyond the excerpts undecided.
