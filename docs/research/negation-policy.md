# Which conclusions change if silence counts as denial?

[Investigations](README.md) · [Source notes](../../sources/05-chalcedon/README.md#compare-vincent-on-union) · [Executable check](../../tests/test_inquiry_negation_policy.py)

Vincent of Lérins describes how the Word of God became human.
For *uniendo se homini, non confundendo* the [local gloss](../../sources/catalog.json#L285-L301)
gives “uniting himself to humanity, without confusion”. If Vincent
rules out mixing divinity and humanity into a single substance,
does he also rule out dividing Christ into two subjects?

The distinction matters if we take “one nature” to mean that
divinity and humanity are united without fusion or division.
On this reading we need grounds for **both exclusions**. The
[mapping of *Commonitorium* XIV,
analogy of soul and flesh](../../sources/05-chalcedon/case.json#L28-L37)
credits Vincent with affirming the union and takes *non confundendo*
to exclude fusion. We also take him to say that the Word himself
did not change. None of these claims settles the question of division.

Suppose an editor writes “no” beside every unanswered question.
Does the union divide Christ into two subjects? The editor’s
“no” supplies the missing premise for union without fusion or
division. Yet the fuller claim itself was open at the outset.
If the editor fills both blanks at once, the second denial
contradicts the conclusion the first helps us prove.

**With the passage unchanged, the result depends on when the
editor fills the blanks.** Vincent’s example lets us compare
what happens if we fill them before drawing inferences and if
we wait until afterwards. Across the collection we can then ask
how often an added denial helps us prove a claim and whether
editors who print the same answer have the same grounds for it.

Only the local excerpt and notes were consulted. Catalog entry
`vincent-union` credits [The Latin Library](https://thelatinlibrary.com/vicentius.html)
for the Latin.

## When does a blank become a premise?

Casaubon distinguishes the bare claim of union (`union`) from
union without fusion or division (`united`). The fragment
`Vincent14` gives us three starting premises, or grants, on the
reading above. They are `union`, `!fusion`, and `!changed`, where
`!` marks a denial. The [rule for `united`](../../casaubon/corpus.py#L63-L104)
requires `union`, `!fusion`, and `!divided`. We lack `!divided`,
and no rule supplies it. No rule concludes `!united` either.

Ordinarily we apply the rules until nothing new follows. We keep
affirmations and denials separately, so an affirmation alone gives
SUPPORTED, a denial alone OPPOSED, and the two together BOTH.
For `united` we have neither. The answer is OPEN on this fragment.

Two hypothetical editors start with the same three grants. The
**late** editor waits until we have drawn all the consequences.
Both `divided` and `united` are still open, so the editor prints
`!divided` and `!united`. We stop there. The printed denial of
division never enters the argument, so we have only the denial
of `united`. The answer is OPPOSED.

The **early** editor finds the same two blanks among the direct
grants and fills them **both at once**. Now `!divided` supplies
the third premise alongside `union` and `!fusion`, so we infer
`united`. By the time we draw that conclusion the editor has
already entered `!united`. We keep both signs, giving BOTH.

In the dialogue below, A reads Vincent alone and asks the same
question before and after adding the early editor’s two denials.
The minus signs appear on separate lines, but the editor chose
both denials from the original blanks. If we drew the inference
after the first addition and only then looked for blanks, there
would be no blank left beside `united`.

```text
use none
A uses Vincent14
A ? united
A - divided
A - united
A ? united
```

Removing `A - united` leaves the argument intact and the answer
SUPPORTED. Removing `A - divided` instead leaves only opposition.
With neither addition the answer stays OPEN. So **one default
denial is enough to change the answer to another question**.

One denial suffices because we took Vincent’s words to exclude
fusion. A reader who accepts the gloss but
[hesitates to give *non confundendo* that force](fragile-readings.md)
withholds `!fusion`. Denying division alone then leaves `united`
OPEN. If the early editor fills every blank, however, the answer
is BOTH on either reading. We can no longer tell from the verdict
whether the editor supplied one exclusion or both.

## How often does a denial produce an affirmation?

To tell whether the early editor helped establish a claim, we
need to know whether it followed without the editor’s help.
We return to the registered readings, so we again credit Vincent
with denying fusion. We take each fragment separately, without
pooling documents or adding speaker premises.

Each cell pairs one of 22 fragments with one of 65 questions drawn
from the grants, rule premises, and conclusions. We count a claim
and its denial as one question. For each pair we compare the
ordinary answer with the answers of the late and early editors
when both fill every blank.

| Ordinary | Late | Early | Cells |
| --- | --- | --- | ---: |
| OPEN | OPPOSED | OPPOSED | 1249 |
| OPEN | OPPOSED | BOTH | 4 |
| SUPPORTED | SUPPORTED | BOTH | 15 |
| SUPPORTED | SUPPORTED | SUPPORTED | 86 |
| OPPOSED | OPPOSED | OPPOSED | 76 |

The two rows ending in BOTH differ in what the editor contributes
to the argument. Of the 1,253 ordinary OPEN answers, four gain an
affirmation, always `united`. The argument from Vincent needs one
exclusion from the editor, while those from `431`, `1994`, and
`681` each need both.

At Chalcedon (`451`), as at `553` and `2014`, union already comes
with both exclusions. The blank beside `united` lasts only until
we apply the rule. The late editor therefore leaves the affirmation
alone. **The early editor supplies only the contradiction**,
denying `united` before deriving it.

Of the 15 premature denials, three thus concern `united`. The
other twelve concern the Word’s human birth and Mary’s title
*Theotokos* at `431` and `451`, suffering in the flesh at `431`,
`553`, and `Leo28`, honour reaching the prototype at `787`, and
the Spirit’s procession from the Father and from the Son at
`1439` and `Augustine5`. Every ordinary proof survives.

The editors can also make two writers appear to agree. Did the
Word suffer in his divinity? Our reading of Leo’s Letter 28
(`Leo28`) leaves that question open, whereas we record
[Cyril’s express denial](../language.md#what-a-document-can-settle)
at `431`. Both editors print OPPOSED for both writers. From those
answers alone we cannot tell which denial the editor supplied.

## Can agreement hide a rule effect?

Both editors fill the same blank in Leo’s case. Could the early
editor also have an argument for a denial that the late editor
simply prints?

The [supplier theorem](theory.md#one-theorem-about-all-selections)
concerns what follows when we pool fixed document premises. Here
the premises an editor adds depend on which questions remain open.
Trying [one objection at a time](translation-loss.md#one-hypothetical-denial-at-a-time)
would miss denials that work only together. At `431`, for instance,
neither the denial of fusion nor the denial of division alone gives
us `united`.

To see which inferences depend on timing, suppose we let the
late editor use the printed denials as premises after all. With
Vincent we can now use `!divided` to infer `united`. At Chalcedon
we already have `united`, so the late editor never adds `!united`.
Will this second round recover the early editor’s new inferences
for **any selection** of questions? We need to know which denials
the late editor omits and whether any rule needs them.

Both editors start with the same grants G and choose the same
questions. We write C(G) for the ordinary closure of G, the record
after all inferences. For any record X, N(X) gives the denials of
those selected claims for which X contains neither sign. Each
editor fills blanks just once. The late editor adds denials to
the finished argument, giving C(G) ∪ N(C(G)). The early editor
adds them to the grants before applying the rules, giving C(G ∪ N(G)).

Every sign in the late record appears in the early record.
Adding premises preserves ordinary proofs, and any question still
open after inference was blank at the outset. So the early editor
also supplies every denial the late editor adds.

Conversely, suppose the early editor fills a blank. If ordinary
inference yields a denial, the late record already contains it.
If the question stays open, the late editor adds it. An early
default is therefore missing from the late record exactly when
ordinary inference yields the affirmation alone (SUPPORTED).

To see whether a rule needs a premature denial, we can follow an
early proof up to the first conclusion outside both the ordinary
closure and the denials the editor added, if there is such a step.
Its premises cannot all belong to the ordinary closure, since then
the conclusion would belong to it too. At least one premise must
therefore be a new denial. Only two rules use denials.

* `united` needs union and the denials of fusion and division.
* `healing` needs the maxim that what Christ has not assumed he
  has not healed, applied to the intellect (`requires(intellect)`).
  Given the denial that Christ took a human mind (`!mind(word)`),
  the rule concludes that the intellect is unhealed (`!healed(intellect)`).

Neither conclusion feeds another rule, so every new inference
must use an added denial directly. For that denial to be premature,
the corresponding affirmation would have to follow by inference
from the original grants. No rule infers `fusion`, `divided`, or
`mind(word)`. The late record therefore contains every premise
needed for these inferences. **Running the rules again on the late
record recovers every new inference**. With every blank selected
in the 22 fragments, a second pass would recover all four new
affirmations without the fifteen premature denials.

What can we tell from the answers *before* that second pass?
An affirmation newly inferred by the early editor always stands
out, since the late editor adds only denials. But the conclusion
of the `healing` rule is itself a denial. The late editor could
print it just by filling a blank.

The maxim comes from [Gregory’s Letter 101](../../sources/12-gregory/README.md),
Ep. CI, where Gregory argues against a Christ without a human mind
([edition link](https://www.newadvent.org/fathers/3103a.htm), unconsulted).
Gregory himself [expressly affirms the human mind](../../sources/12-gregory/case.json).
In the full fragment `Gregory101` neither editor can supply the
denial the rule needs.

Suppose instead that a reader takes from the letter only the maxim
as it applies to the human intellect. If the editors fill only the
blank about whether Christ took a human mind, the early editor can
use the denial to infer that the intellect is unhealed. The late
editor stops after denying that Christ took a human mind. Healing
is OPPOSED early and OPEN late.

The maxim and one default suffice for a new inference. We cannot
do with less, since each of the two rules needs a positive grant
that no rule supplies, and at least one denial must be new.

A second default can hide this inference. If the editors fill
the healing blank too, both print OPPOSED. Only the early editor
can give the argument.

If the reader also grants healing, as in
[case 12](../../sources/12-gregory/dialogue.txt), there is no
healing blank to fill. The early editor can still infer the denial
of healing from the maxim and the denial of a human mind. Healing
is now BOTH early and SUPPORTED late.

In case 12 the reader raises the objection about Christ’s mind
explicitly. [Healing.agda](../../agda/Healing.agda) distinguishes
that signed objection in `Reports.conflict` from constructive
negation, a function into the empty type. Neither a blank nor a
proof that a sign lacks a derivation supplies its signed opposite.
The timing argument here is a paper proof about the current rules.
The hypothetical records have no new Agda certification.

To credit Vincent with the whole argument for `united`, we would
still need grounds in the text for excluding division. The editor’s
“no” tells us exactly where the evidence runs out.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_negation_policy
```

The [companion](../../tests/test_inquiry_negation_policy.py) checks
the table by forward closure and independent backward search using
the same grants and rules. It then varies which questions the
editors select in the 22 fragments, the alternative Vincent mapping,
and all four subsets of the reader’s two grants, the maxim and
healing.

Three questions have denials that feed rules, and a fourth,
about healing, can hide an inference. In each context the check
adds to these four questions every claim affirmed by inference
beyond the direct grants and tries every subset of the resulting
list. Other choices neither supply a rule premise nor contradict
an inferred affirmation, so any denial they add appears on both
sides. The search ends after 848 selections across those 27 contexts.
The findings concern these mappings and the registered rules, leaving
the authors’ commitments beyond the excerpts undecided.
