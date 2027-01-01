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
to exclude fusion. The third claim we draw from the passage is
that the Word himself did not change. That leaves division open.

Suppose an editor writes “no” beside every unanswered question.
Does the union divide Christ? The editor’s “no” completes the
argument for union without fusion or division. Yet the same editor
could also have denied the very claim we can now prove.
**With the passage unchanged, the argument now turns on when
the editor fills the blanks.** We can see why in Vincent’s
case, then ask how often this happens across the collection and
what a printed answer can hide about the argument behind it.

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
Division and `united` are still open, so the editor prints
`!divided` and `!united`. We stop there. The answer to `united`
is OPPOSED because the printed denial of division never enters
the argument.

The **early** editor finds the same two blanks among the direct
grants and fills them **both at once**. Now `!divided` supplies
the third premise alongside `union` and `!fusion`, so we infer
`united`. By the time we draw that conclusion the editor has
already entered `!united`. We keep both signs, giving BOTH.

In the dialogue below, A reads Vincent alone and asks the same
question twice. The two minus signs record the early editor’s
decisions on separate lines. If we drew the inference after the
first addition and only then looked for blanks, there would be
no blank left beside `united`.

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
OPEN. An editor who fills every blank supplies both exclusions
on this reading, so the final verdict conceals how much of the
argument we credited to Vincent.

## How often does a denial produce an affirmation?

For the comparison across the collection we return to the registered
readings, so we again credit Vincent with denying fusion. We take
each fragment separately, without pooling documents or adding
speaker premises. Each cell pairs one of 22 fragments with one of
65 questions drawn from the grants, rule premises, and conclusions.
We count a claim and its denial as one question. Both editors fill
every blank.

| Ordinary | Late | Early | Cells |
| --- | --- | --- | ---: |
| OPEN | OPPOSED | OPPOSED | 1249 |
| OPEN | OPPOSED | BOTH | 4 |
| SUPPORTED | SUPPORTED | BOTH | 15 |
| SUPPORTED | SUPPORTED | SUPPORTED | 86 |
| OPPOSED | OPPOSED | OPPOSED | 76 |

The two rows ending in BOTH differ in what the editor contributes
to the argument. Of the 1,253 ordinary OPEN answers, four gain an
affirmation, always `united`. Vincent needs one exclusion from the
editor, while `431`, `1994`, and `681` each need both.

At Chalcedon (`451`), as at `553` and `2014`, union already comes
with both exclusions. The blank beside `united` lasts only until
we apply the rule. The late editor therefore leaves the affirmation
alone. **The early editor supplies only the contradiction**,
denying `united` before deriving it.

Of the 15 premature denials, three thus concern `united`. The
other twelve concern the Word’s human birth and Mary’s title
*Theotokos* at `431` and `451`, suffering in the flesh at `431`,
`553`, and `Leo28`, honour reaching the prototype at `787`, and
the Spirit’s procession from each of Father and Son at `1439`
and `Augustine5`. Every ordinary proof survives.

Even agreement can obscure the evidence. Both editors print
OPPOSED for suffering in divinity at `Leo28`, making Leo’s silence
in this fragment indistinguishable from [Cyril’s express denial](../language.md#what-a-document-can-settle).

## Can agreement hide a rule effect?

Could one editor have an argument for a denial that the other
simply prints? The [supplier theorem](theory.md#one-theorem-about-all-selections)
covers pooling fixed document premises. Here the additions depend
on gaps in each record, and the [single objection experiment](translation-loss.md#one-hypothetical-denial-at-a-time)
misses exclusions that work only together. We can settle the question
for **any selection** of blanks by tracing which rules use denials.

Suppose we let the late editor’s printed denials enter the argument
after all. For Vincent we can now use `!divided` to infer
`united`. At Chalcedon we already have `united`, and nothing prompts us to
deny it. To see why a second application of the rules recovers
the early editor’s new inferences while avoiding premature denials,
we need to know which denials the late editor omits and whether
any rule needs them.

Write C(G) for the ordinary closure of grants G, the record after
all inferences. For a fixed selection of questions, N(X) supplies
a denial wherever a selected question has neither sign in record X.
Each editor fills blanks just once. The late record C(G) ∪ N(C(G))
adds denials to the finished argument. The early record C(G ∪ N(G))
lets them enter it.

Every late sign survives early. Adding premises preserves ordinary
proofs, and a question still open after inference was blank at the
outset. Conversely, consider a blank the early editor fills. If
ordinary inference yields a denial, the late record already contains
it. If the question stays open, the late editor adds it. So the
denial is missing from the late record exactly when ordinary
inference makes the question SUPPORTED.

Could one of these missing denials serve as a premise? In any
early proof, consider the first conclusion outside ordinary
closure and the early defaults, if there is one. Its premises
cannot all belong to ordinary closure, since then the conclusion
would belong to it too. At least one premise must therefore be
a new denial. Only two rules use denials.

* `united` needs union and the denials of fusion and division.
* `healing` needs the maxim `requires(intellect)` and `!mind(word)`
  to conclude `!healed(intellect)`.

Neither conclusion feeds another rule, so every new inference
has this same form. To lose a needed denial by waiting, we would
have to infer the corresponding affirmation from the original
grants. But no rule infers `fusion`, `divided`, or `mind(word)`.
Thus **running the rules again on the late record recovers every
new inference**. With every blank selected in the 22 fragments,
a second pass would recover all four new affirmations without
the fifteen premature denials.

A new affirmation always distinguishes the editors because they
fill blanks only with denials. A new denial can escape notice.
In [Gregory’s Letter 101](../../sources/12-gregory/README.md),
Ep. CI, the argument against a Christ without a human mind rests on
the maxim that what Christ has not assumed he has not healed
([edition link](https://www.newadvent.org/fathers/3103a.htm), unconsulted).

Suppose a reader takes just the maxim as it applies to the human
intellect. If the editors fill only the blank about whether Christ
took a human mind, the early editor infers that the intellect is
unhealed. Healing is OPPOSED early and OPEN late. If they fill the
healing blank too, both print OPPOSED. Only the early editor can
give the argument.

The maxim and one default suffice, the smallest possible inputs.
Each of the two rules needs a positive grant that no rule supplies,
and at least one denial must be new.

If the reader also grants healing, as in
[case 12](../../sources/12-gregory/dialogue.txt), the early denial
of mind makes healing BOTH while the late answer remains SUPPORTED.
Gregory himself [expressly affirms the human mind](../../sources/12-gregory/case.json).
In the full fragment `Gregory101` neither editor can supply that denial.

[Healing.agda](../../agda/Healing.agda) distinguishes the explicit
objection in `Reports.conflict` from constructive negation, a function
into the empty type. Neither a blank nor a proof that a sign lacks
a derivation supplies its signed opposite. The timing argument here
is a paper proof about the current rules. The hypothetical records
have no new Agda certification.

To credit Vincent with the whole argument for `united`, we would
still need grounds in the text for excluding division. The editor’s
“no” tells us exactly where the evidence runs out.

## Offline check

```sh
python3.12 -B -m unittest tests.test_inquiry_negation_policy
```

The [companion](../../tests/test_inquiry_negation_policy.py) checks
the table by forward closure and independent backward search.
It varies the selection in the 22 fragments, the alternative Vincent
mapping, and all four subsets of the reader’s two grants. In each
context it tries every subset of the three questions whose denials
feed rules, healing (which can mask a result), and all affirmations
inferred beyond direct grants. Other choices neither supply a rule
nor contradict an inferred affirmation, so any denial they add
appears on both sides. The search ends after 848 selections across
those 27 contexts. The findings concern these mappings and the
registered rules, leaving the authors’ commitments beyond the
excerpts undecided.
