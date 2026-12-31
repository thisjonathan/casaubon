# Which conclusions change if silence counts as denial?

[Investigations](README.md) · [Source notes](../../sources/05-chalcedon/README.md#compare-vincent-on-union) · [Executable check](../../tests/test_inquiry_negation_policy.py)

Vincent of Lérins describes how the Word of God became human.
For *uniendo se homini, non confundendo* the [local gloss](../../sources/catalog.json#L285-L301)
gives “uniting himself to humanity, without confusion”. If Vincent
rules out mixing divinity and humanity into a single substance,
does he also rule out dividing Christ into two subjects?

On one reading, “one nature” means union without fusion or division.
Casaubon calls that claim `united`. The [mapping of *Commonitorium* XIV,
analogy of soul and flesh](../../sources/05-chalcedon/case.json#L28-L37)
credits `Vincent14` with `union` and takes *non confundendo* to
exclude fusion (`!fusion`). The third entry, `!changed`, denies
that the Word himself changed. None settles division.

Suppose an editor writes “no” beside every unanswered question.
Does the union divide Christ? The editor’s “no” supplies the missing
premise. **With the passage unchanged, the argument now turns on
when the editor fills the blanks.**

Only the local excerpt and notes were consulted. Catalog entry
`vincent-union` credits [The Latin Library](https://thelatinlibrary.com/vicentius.html)
for the Latin.

## When does a blank become a premise?

Ordinarily Casaubon starts with the claims a reader grants directly
and applies the [rules](../../casaubon/corpus.py#L63-L104) until nothing
new follows. It records affirmation and denial (marked `!`) separately.
An affirmation alone gives SUPPORTED, a denial alone OPPOSED and
the two together BOTH. For Vincent’s `united` the answer is OPEN
because neither sign follows from this fragment under these rules.

Two hypothetical editors start with those same grants. The **late**
editor prints a denial for each blank after reasoning ends. Since
division and `united` are both open, the editor prints `!divided`
and `!united`, leaving `united` OPPOSED. The **early** editor enters
both denials before reasoning begins. Now `!divided` combines with
`union` and `!fusion` to establish `united`. The editor keeps
`!united` too, so the answer is BOTH.

Here A reads Vincent alone and asks the same question twice.
The minus signs mark the early editor’s additions, chosen together
before A enters either one.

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

On a [more cautious reading of *non confundendo*](fragile-readings.md)
that withholds `!fusion`, denying division alone fails. The editor
must supply both exclusions. Filling every blank hides this
difference between readings.

## How often does a denial produce an affirmation?

Each cell pairs one of 22 fragments with one of 65 questions
drawn from the grants, rule premises and conclusions. We count a
claim and its denial as one question. Both editors fill every blank,
without pooling documents or adding speaker premises.

| Ordinary | Late | Early | Cells |
| --- | --- | --- | ---: |
| OPEN | OPPOSED | OPPOSED | 1249 |
| OPEN | OPPOSED | BOTH | 4 |
| SUPPORTED | SUPPORTED | BOTH | 15 |
| SUPPORTED | SUPPORTED | SUPPORTED | 86 |
| OPPOSED | OPPOSED | OPPOSED | 76 |

Why do two rows end in BOTH? Of the 1,253 ordinary OPEN answers,
four gain an affirmation, always `united`. Vincent needs one exclusion
from the editor, while `431`, `1994` and `681` each need both.
At Chalcedon (`451`), as at `553` and `2014`, union already comes
with both exclusions. **The editor supplies only the contradiction**,
denying `united` before deriving it.

Of the 15 premature denials, three thus concern `united`. The
other twelve concern the Word’s human birth and Mary’s title
*Theotokos* at `431` and `451`, suffering in the flesh at `431`,
`553` and `Leo28`, honour reaching the prototype at `787`, and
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

Write C(G) for the ordinary closure of grants G, the record after
all inferences. For a fixed selection of questions, N(X) supplies
a denial wherever a selected question has neither sign in record X.
Each editor fills blanks just once. The late record C(G) ∪ N(C(G))
adds denials to the finished argument. The early record C(G ∪ N(G))
lets them enter it.

Every late sign survives early, since ordinary proofs survive and
any question still open after inference was blank at the outset.
An early default is missing from the late record exactly when
inference alone would have made its question SUPPORTED.
For any further gain, take the first step in a proof that goes
beyond ordinary closure and the defaults. At least one premise must
be a new denial, since ordinary closure already contains everything
that follows from its own signs. Only two rules use denials.

* `united` needs union and the denials of fusion and division.
* `healing` needs the maxim `requires(intellect)` and `!mind(word)`
  to conclude `!healed(intellect)`.

Neither conclusion feeds another rule. Checking these two rules
against ordinary closure plus the early defaults therefore suffices.
In fact, **running the rules again on the late record recovers every
new inference**. The missing defaults deny inferred affirmations.
Since no rule infers `fusion`, `divided` or `mind(word)`, none of
those missing denials can help either rule. A second pass would
recover all four new affirmations without the fifteen premature
denials.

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
mapping and all four subsets of the reader’s two grants. In each
context it tries every subset of the three questions whose denials
feed rules, healing (which can mask a result) and all affirmations
inferred beyond direct grants. Other choices neither supply a rule
nor contradict an inferred affirmation, so any denial they add
appears on both sides. The search ends after 848 selections across
those 27 contexts. The findings concern
these mappings and the registered rules, leaving the authors’
commitments beyond the excerpts undecided.
