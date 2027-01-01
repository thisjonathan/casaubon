<a id="compare-fragments-offline"></a>

# Does agreement on a conclusion establish common premises?

The Latin creed known as the *Quicumque* names Father and Son when it
says where the Holy Spirit comes from. Augustine speaks of *unum principium*,
one principle or source. Can we cite both for the claim that the Spirit
proceeds from the Son? The answer depends on how far back we read in
Augustine.

On the reading adopted here, we can cite both for that conclusion.
But could we also cite them for the same argument? We can see the
difference by tracing each answer back to the [Latin evidence](../studies/13-procession.md).
Then we can ask what a reader who combines the two accounts might
mistake for agreement.

## Read the comparison

In the Spirit clause of the [Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp),
the catalog glosses *a Patre et Filio* as “from Father and Son”
([quicumque-spirit](../../sources/catalog.json#L221-L237)).
On a distributive reading, *from* goes with each name in turn.
The [case mapping](../../sources/13-procession/case.json) therefore
records two **grants**, premises the editor takes directly from the
passage. One says the Spirit proceeds from the Father, the other
from the Son. In the second, `proceeds(spirit,word)`, the Word is the Son.

The Son goes unnamed in the few words quoted here from
[Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm).
The catalog renders *sic relative ad Spiritum Sanctum unum principium*
as “So in relation to the Holy Spirit, one principle.”
That gives us a count, `count(principles,one)`. Who constitutes that
one principle? According to the [augustine-principle](../../sources/catalog.json#L238-L253)
record, the preceding argument identifies Father and Son together.
The editor therefore grants `Augustine5` a second premise,
`jointorigin(spirit,father,word)`.

From joint origin alone, the rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L81)
let us name each participant separately. Augustine’s argument thus
yields both relations that `Quicumque` grants outright.

A passage’s **closure** includes its grants and everything the rules
let us infer from them. The comparison lists claims that occur in
both closures under **Common**. There we find both relations of
procession. For `proceeds(spirit,word)` the report cites the creed’s
Spirit clause on one side and the inference by `jointson` on the other.

Those two proofs differ, but there could still be another argument
available to both. The study of [common ground across the collection](../research/common-ground.md)
asks how to tell. Here we can settle the question by comparing the
full lists of grants.

The creed’s third and final grant is a denial that the Spirit was
created. Augustine’s two grants are the count and the joint origin.
Neither occurs on the creed’s list. **The two passages have no
premise in common** on this reading. That is why the first row
below gives two SUPPORTED answers yet leaves the question OPEN
under **Shared grants**. Starting with only what both grant, we
can establish neither procession from the Son nor its denial.
The [offline examples](#reproduction-and-reference) show how to
recover this column from the grants.

For **Pooled grants** we start with everything *either* passage
grants. We apply the same rules in all four columns. The second
row asks whether naming two persons gives us reason to count two
principles.

| Question | Quicumque | Augustine5 | Shared grants | Pooled grants |
| --- | --- | --- | --- | --- |
| `proceeds(spirit,word)` | SUPPORTED | SUPPORTED | OPEN | SUPPORTED |
| `count(principles,two)` | OPEN | OPPOSED | OPEN | OPPOSED |

The creed leaves the number of principles OPEN. Augustine’s exact
count of one excludes two, so his answer is OPPOSED. The pool
inherits that answer from Augustine alone. The pooled column thus
matches Augustine’s in both rows, though the two passages agree
only on the first.

The [alternative readings](../../sources/13-procession/README.md#three-readings)
show how much the pooled answers conceal. If we read *a Patre et Filio*
collectively, we replace the creed’s two relations with joint origin.
Now both passages supply the very premise that `jointson` needs.
The first row changes under **Shared grants** from OPEN to SUPPORTED.

If instead we keep the distributive reading of the creed and quote
Augustine only for the count, we lose the premise that `jointson`
needs. His answer to the first question becomes OPEN, though he still
excludes two principles. In all three comparisons the creed can
supply procession from the Son and Augustine can supply the count,
so neither pooled answer changes.

### Where silence ends

In the Latin example we could trace each pooled conclusion to at least
one passage. This holds for [whole documents under the registered rules](../research/theory.md#one-theorem-about-all-selections).
For each rule there is a premise such that every document establishing
it already establishes the conclusion. What happens if two readers
divide the premises of a single argument between them?

In [Who can prove the title?](../studies/10-premises.md) the title
at issue is *Theotokos*, Mother of God. The speakers in the
[hypothetical case 10 dialogue](../../sources/10-premises/dialogue.txt#L1-L16)
begin without documents, commitments, or readings. A says that Mary
bore the child in his humanity, `born(child,mary,human)`. B affirms
the Word’s divinity, `god(word)`. Even together they lack a reason
to identify the child with the Word.

Suppose B now grants `sameperson(child,word)`. With A’s account of
the birth and B’s identification, we can say that Mary bore the Word
in his humanity. B’s remaining premise tells us that the person she
bore is divine. These are the two steps called
[`birth` and `title`](../../casaubon/corpus.py#L68-L77).
Neither speaker alone can take the first step. Here the pooled
SUPPORTED answer comes from **two OPEN answers**.

The [two hypothetical controls](../studies/10-premises.md#two-controls-with-the-same-pooled-grants)
isolate the last step. A grants the intermediate conclusion
`born(word,mary,human)` directly and B grants `god(word)`. Only the
pool proves the title until each speaker also grants the other’s
premise. Then each can prove it independently, although the pool
contains exactly the same claims.

When A denies the title in the original supposition, the pooled proof
survives alongside the denial (BOTH). Whether Mary gave divinity its
beginning remains OPEN because the exercise borrows Cyril’s argument
without importing [`431`’s denial about origin](../studies/10-premises.md#what-does-cyril-deny)
from his second letter. Ending the supposition with `pop` removes
B’s identification and A’s denial, leaving the pooled title OPEN.

### Who says “he was not”?

A pooled clash can also arise when each side already has a complete
argument. In [Nicaea I and Arius](../studies/01-nicaea.md) the same
Greek ending, οὐκ ἦν, appears on opposite sides of a dispute.

The [local catalog](../../sources/catalog.json) transcribes the second
reported proposition in the closing anathemas of `325` as
“πρὶν γεννηθῆναι οὐκ ἦν” ([nicaea-before](../../sources/catalog.json#L64-L78)).
Its English gloss reads “Before he was begotten he was not.”
In the opening clause of §4 of Arius’s letter to Eusebius
([arius-before](../../sources/catalog.json#L17-L31)), the editor takes
the first of several alternatives, “begotten.” On this reading Arius
affirms that the Son once did not exist. The claim `priorabsence(word)`
already includes the negative sense of “was not”.

Why then does [Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16)
give the council `!priorabsence(word)`? The catalog note restores
what the short quotation leaves out. The council **condemns** the
proposition it quotes. The `!` marks its denial of the whole claim.

In the [case mapping](../../sources/01-nicaea/case.json), Profession §1
and the close of the letter in *Church History* I.4 agree that the
Father begot the Son, `begotten(word,father)`. This is their only
common claim. Pooling brings the affirmation and denial of prior
absence together without adding a single claim.

If we treated the quotation as a bare report, keeping the profession
but omitting the denial, `!priorabsence(word)` would be OPEN for `325`
and OPPOSED in the pool because Arius affirms prior absence. Crediting
the quoted assertion to the council would instead make prior absence
a second point of agreement. The quoted words alone cannot decide
between these attributions.

The [last question in case 01](../../sources/01-nicaea/dialogue.txt#L13)
asks about two natural wills. The clash about prior absence supplies
no answer either way, even in the pool. The
[`681` fragment](../../sources/07-wills/case.json) supplies the missing
`count(naturalwills,two)` at “Exposition, natural volitions and action”.

## Reproduction and reference

The commands run offline from the repository root. Transcriptions,
glosses, and mappings here come from local records. External links
identify recorded editions. None was consulted for this comparison.

```sh
python3.12 -B -m casaubon catalog --case 13
python3.12 -B -m casaubon run 13
python3.12 -B -m casaubon run 01
python3.12 -B -m casaubon run 10
python3.12 -B -m casaubon source 681 'count(naturalwills,two)'
```

### Compare two fragments

The comparison uses two case-sensitive document keys from
`python3.12 -B -m casaubon list`. Quoting the optional formula protects
it from the shell. A leading `!` asks about a denial.

```sh
python3.12 -B -m casaubon.compare Quicumque Augustine5 'proceeds(spirit,word)'
python3.12 -B -m casaubon.compare 325 Arius
python3.12 -B -m casaubon.compare 325 Arius '!priorabsence(word)'
python3.12 -B -m casaubon.compare John1526 Quicumque 'proceeds(spirit,word)' --json
```

A query adds verdicts for the two sides and the pool without changing
the grants. It requires an explicit formula such as `count(personalwills,one)`.
In the [dialogue language](../dialogues/README.md) a speaker can also
choose a reading for “one will”. Invalid keys and ill-typed queries
produce a diagnostic on stderr and exit status 2.

* **Common** lists claims both sides establish independently, counting
  affirmations and denials separately. **Left only** and **Right only**
  include differences due to silence as well as disagreement.
* **New after pooling** lists claims that require combining grants.
  A new proof of an old claim adds nothing here.
* **Conflicts** pairs opposite signs in the pool, including clashes
  already present on one side. The independent results show where each
  sign arose. A conflict need add no new claim.

In the first comparison, **Common** lists both relations of
procession. The three query verdicts for the Son are all SUPPORTED.
The table’s **Shared grants** column requires a separate calculation.
With `direct_origins=True` we can match grants by signed claim even
when their passage labels differ. Here the two indexes have no key
in common, so we apply the rules to an empty set of grants.

```python
from casaubon.compare import compare
from casaubon.dialogue import close, status

report = compare("Quicumque", "Augustine5", direct_origins=True)
grants = report["direct_origins"]
shared = grants["left"].keys() & grants["right"].keys()
assert not shared
assert report["common"] == ["proceeds(spirit,father)", "proceeds(spirit,word)"]
assert report["new"] == []
known = close(local=dict.fromkeys(shared, "shared"))
assert status(known, "proceeds(spirit,word)") == "open"
```

These indexes cover direct document grants only. A speaker’s local
commitments need separate treatment.

[John 15:26, Nova Vulgata](../../sources/catalog.json#L206-L220)
offers a third reading of procession. The relative clause on the Spirit
of truth names the Father without saying *alone*. Asked about the Son,
`proceeds(spirit,word)`, `John1526` answers OPEN. The creed supplies
the pool’s SUPPORTED answer. On an exclusive reading of John,
`soleorigin(spirit,father)` would let `solenotson` derive the denial,
giving BOTH in the pool.

### Find direct grants that another fragment derives

```sh
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5 'proceeds(spirit,word)' --json
```

Both relations of procession qualify. For the Son alone the report
shows SUPPORTED on both sides, with the creed as a direct witness.
Reading Augustine’s proof backwards takes us from `jointson` to the
grant of joint origin.

```python
from casaubon.compare import proof_diff

row, = proof_diff("Quicumque", "Augustine5", "proceeds(spirit,word)")["rows"]
assert [row[s]["kind"] for s in ("left", "right")] == ["direct", "derived"]
assert row["right"]["steps"][0]["origin"].startswith("jointson · ")
```

Replacing the creed with John leaves just the Father row. John grants
the relation directly, while Augustine’s account of joint origin supplies
the premise for `jointfather`. A speaker who adopts John alone gives
the same result as the document key.

```python
from casaubon.compare import proof_diff
from casaubon.dialogue import Speaker

john = Speaker(books=("John1526",))
assert proof_diff(john, "Augustine5") == proof_diff("John1526", "Augustine5")
```

Each side of `compare`, `proof_diff` or `pooled_proof` takes a document
key or a `Speaker`. The comma in `("John1526",)` makes a one-element
tuple. Validation and the contexts must be able to read the same keys
repeatedly, so `Speaker.books` requires standard tuple iteration.
Iterators and tuple subclasses overriding iteration raise `ValueError`
before the first key is read. A bare string in `Speaker.books`, or a
list or `None` as a side, raises `ValueError` before query validation.

The `proof_diff` filter keeps signs established independently by both
sides and granted directly by exactly one. A direct grant takes
precedence over a deduction. The opposite sign can still make a verdict
BOTH. Two direct grants with different citations or two deductions by
different rules yield no row. Pooled results and alternative proofs
are excluded. The filter accepts two positional inputs and an optional
exact signed formula. It cannot accompany `--matrix` or `--claim`.

JSON gives `documents`, the normalized `query` (or null) and sorted
`rows`. Each side reports its status and chosen proof, conclusion first,
visiting each signed premise once per side per row. Each step’s
`premises` link to its support. Origins retain rule names and reasons,
document locators or local labels for hypothetical grants.

### Which passages supply the same premise?

John and the [creed read distributively](../../sources/13-procession/README.md)
both grant procession from the Father. If a speaker accepts John
first, the chosen proof cites John. Where does the creed appear?

```python
from casaubon.compare import proof_diff
from casaubon.dialogue import Speaker

left = Speaker(books=("John1526", "Quicumque"))
report = proof_diff(left, "Augustine5", "proceeds(spirit,father)", direct_origins=True)
row, = report["rows"]
grant, = row["left"]["steps"]
assert grant["origin"].startswith("John1526 · ")
assert [r["document"] for r in grant["direct_origins"]] == ["John1526", "Quicumque"]
rule, premise = row["right"]["steps"]
assert rule["origin"].startswith("jointfather · ")
assert premise["direct_origins"][0]["document"] == "Augustine5"
```

On the left, `direct_origins` lists both John and the creed. On the
right, Augustine’s citation belongs to the premise of joint origin.
Reading *De Trinitate* V.14.15 for the count alone would remove that
premise and the entire row.

This Python option adds a list to each direct step in retained rows,
leaving rule steps and proof choice unchanged. Each granting book
appears once in first-use order with `document`, `locator` and `url`.
A purely local grant has an empty list. The default omits these lists.

### Can one citation serve every comparison?

Suppose an editor combines [John 15:26 and Augustine V.14.15](../../sources/13-procession/case.json)
in one entry on procession from the Father. Which passage should appear
in the margin? The [Spirit clause of 381](../../sources/03-constantinople/case.json#L15-L18)
shares John’s direct affirmation. [Florence, *Laetentur caeli* §1300](../../sources/catalog.json#L255-L269)
shares Augustine’s premise of joint origin, from which `jointfather`
derives the same conclusion.

Each entry forms a **block** whose passages contribute their grants
to a pool. A group of blocks succeeds when the grants shared by their
pools prove the claim under the accepted rules.

Since the councils share neither route, all three entries together
have no success to preserve. Testing just that group,
`common_representatives` accepts either citation. The difficulty
appears when `fixed_representatives` checks the pairs too. To preserve
the shared argument with 381 the editor must cite John, and to preserve
the one with Florence the editor must cite Augustine.

```python
from casaubon.compare import common_representatives, fixed_representatives
from casaubon.corpus import DOCS, RULES

blocks = [("John1526", "Augustine5"), ("381",), ("1439",)]
grants = {k: DOCS[k].claims for block in blocks for k in block}
readings = {"registered": (grants, RULES)}
claim = "proceeds(spirit,father)"
whole = common_representatives(blocks, readings, claim)
assert whole["merged"] == {"registered": False}
assert len(whole["intersection"]) == 2
fixed = fixed_representatives(blocks, readings, claim, max_checks=2)
assert fixed["maximal_groups"] == {"registered": [[0, 1], [0, 2]]}
assert fixed["checked"] == 2 and fixed["possible"] is False

trial = {"withheld": (grants, RULES.keys() - {"jointfather"})}
early = fixed_representatives(blocks, trial, claim, max_checks=1)
assert early["truncated"] and early["possible"] is True
assert early["selections"] == [["John1526", "381", "1439"]]
```

Withholding `jointfather` removes the comparison that required Augustine,
so John works throughout. Reading Augustine for the count alone also
frees the editor to cite John, but leaves Florence able to prove the
claim on its own. Neither change supplies a denial.

The [fixed-selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection)
explains why `maximal_groups` reports just the two pairs, numbered by
block from zero. Dropping a block preserves every shared premise.
The same names must work in every maximal successful group across all
supplied readings, though a passage granting both premises could use a
different proof with each council. The test concerns one sign and leaves
its opposite unchecked.

Both helpers require nonempty disjoint blocks and at least one reading.
Each reading pairs direct grants for every name (possibly empty) with
accepted registered rule names. The product of block sizes gives
`total`. The nonnegative integer `max_checks` (default 10,000) limits
complete choices in input product order. `fixed_representatives` lists
all successes among the `checked` choices. Even when `truncated` is true,
one witness establishes `possible=True`. Without a witness the result
is `None` until exhaustion establishes `False`.

### Can the reader withhold either inference?

[Leo’s Letter 28 V](../../sources/catalog.json#L141-L155) and
[Cyril’s Anathema XII](../../sources/catalog.json#L125-L140) both
affirm crucifixion in the flesh on the registered reading. Cyril also
affirms suffering directly, whereas Leo needs the inference from
crucifixion to suffering (`cross`).

In [Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L23)
(`431`), the child suffered and the child is the Word, so `passion`
attributes that suffering to the Word in his humanity. Can Leo
represent the two letters if a reader accepts only one inference?

```python
from casaubon.compare import fixed_representatives
from casaubon.corpus import DOCS, RULES

blocks = [("Leo28", "431"), ("Cyril12",)]
grants = {k: DOCS[k].claims for block in blocks for k in block}
claim = "suffered(word,human)"
permissions = {"cross", "passion"}
both = {"both": (grants, RULES)}
endpoints = {**both, "neither": (grants, RULES.keys() - permissions)}
restricted = fixed_representatives(blocks, endpoints, claim)
assert restricted["selections"] == [["Leo28", "Cyril12"]]
independent = fixed_representatives(blocks, both, claim,
                                    withdrawable=permissions, max_checks=2)
assert independent["checked"] == 2 and independent["possible"] is False
```

If the rules stand or fall together, Leo works. With both, the
combined entry shares Leo’s crucifixion premise with the anathema
and both can infer suffering. With neither, only the anathema succeeds.

Accepting just `cross` still requires Leo for the pair. But with
`passion` alone the combined entry loses its shared argument with the
anathema while retaining a proof **on its own**. Only `431` can
preserve it. If Leo’s contrast between the two natures warrants
[recording suffering directly in Leo](../../sources/04-ephesus/README.md#god-suffered),
he works under all four assignments.

With `withdrawable`, one selection must work for every subset of the
designated accepted rules in every reading. Other rules stay as supplied.
To tie the two decisions together, list the admissible readings explicitly
and omit the option. Either way, `maximal_groups` describes each reading
before withdrawals.

### When can the editor shorten Cyril?

[Anathema XII](../../sources/catalog.json#L125-L140) gives the editor two
grounds for saying that the Word suffered in the flesh. Even if the editor
omits the direct affirmation, Cyril still shares crucifixion with Leo.
But suppose Cyril now represents an entry that also includes
[Gregory’s Letter 101](../../sources/catalog.json#L175-L190). Can the
editor still cite Cyril if a reader questions the inference from
crucifixion to suffering?

```python
from casaubon.compare import fixed_representatives
from casaubon.corpus import DOCS, RULES

blocks = [("Cyril12", "Gregory101"), ("Leo28",)]
grants = {k: DOCS[k].claims for block in blocks for k in block}
readings = {"registered": (grants, RULES)}
claim = "suffered(word,human)"
cut = {("Cyril12", claim)}
citation = [["Cyril12", "Leo28"]]
assert fixed_representatives(blocks, readings, claim,
                             withdrawable_grants=cut)["selections"] == citation
assert fixed_representatives(blocks, readings, claim,
                             withdrawable={"cross"})["selections"] == citation
report = fixed_representatives(blocks, readings, claim, withdrawable={"cross"},
                               withdrawable_grants=cut, max_checks=2)
assert report["maximal_groups"] == {"registered": [[0, 1]]}
assert report["checked"] == 2 and report["possible"] is False
```

As long as the reader accepts `cross`, only Cyril shares Leo’s
premise, even after the cut. If the reader withholds `cross`, Leo
drops out of the comparison. The uncut anathema can still establish
suffering directly. After the cut, **only Gregory can preserve the
entry’s independent answer**. No single citation covers both situations.

That last result depends on the [case reading](../../sources/12-gregory/case.json#L12-L16).
Gregory describes Christ as capable of suffering in the flesh. Does
that warrant saying he did suffer? If we withhold the event grant
from Gregory at the outset, the shortened entry loses its last proof
when the reader withholds `cross`. Cyril then works throughout because
there is no longer a success to preserve in that situation.

Each pair in `withdrawable_grants` makes a direct signed grant optional
for that name alone. Every subset can be withdrawn independently of the
rules in `withdrawable`. An absent grant or rule stays absent in its
reading. Omitting a grant leaves other suppliers and possible inferences
intact. It supplies no denial.

#### Why one check per support suffices

A **minimal support** gives just enough premises and rule permissions
to prove the claim. For each support, the test takes all blocks whose
pools supply all its grants, skipping empty groups. It allows only the
required permissions alongside the fixed rules.

Leave uncited passages intact. Each citation keeps its fixed grants
and any optional premise needed by this support that it alone supplies
in its block. Even after removing its other optional grants, the pools
still have the support, so the citations must pass this test. Different
supports for the same group can force different premises to remain.

Every successful edited comparison contains a minimal support. Its
group lies within the one tested for that support. The citations keep
at least the grants forced there, so their proof survives, even if it
differs from the pools’ proof.

The potentially exponential search for supports, indexing suppliers,
computing retained grants and finding maximal groups all fall outside
`max_checks`.

### Use the API with distributed premises

```python
from casaubon.compare import compare
from casaubon.dialogue import Speaker

a = Speaker(claims={"born(child,mary,human)": "A"})
b = Speaker(claims={"god(word)": "B", "sameperson(child,word)": "B"})
report = compare(a, b, "theotokos(mary)")
assert report["common"] == []
assert report["new"] == ["born(word,mary,human)", "theotokos(mary)"]
assert report["query"] == {"claim": "theotokos(mary)", "left": "open",
                           "right": "open", "pooled": "supported"}
```

Inside the [case 10 supposition](../../sources/10-premises/dialogue.txt),
both `birth` and the ensuing `title` need the pool. After
`a.claims["!theotokos(mary)"] = "A"`, a fresh comparison shows the
deduction clashing with a local denial.

A `Speaker` lists document keys in the tuple `books` and maps canonical
signed literals to origin strings in `claims`. Include shared books on
both sides. The API ignores phrase readings, leaves speakers unchanged
and raises `ValueError` for invalid keys or formulas.

In the returned dictionary (the `--json` payload), `documents` records
keys by side. Each of `left`, `right` and `pooled` indexes one proof per
sign. Its `premises` point within that index and are empty for grants.
The `origin` names a document and passage, local label or rule and reason.
Swapping inputs can change the chosen pooled origin without changing
membership.

The lists `common`, `left_only`, `right_only` and `new` are sorted.
Each `conflicts` pair gives the affirmation and denial as keys into
`pooled`. Without a formula, `query` is null.

### Follow a phrase into a matrix

The search locates the Nicene quotation. The first row asks about
the denial supplied by its frame.

```sh
python3.12 -B -m casaubon catalog 'πρὶν γεννηθῆναι'
python3.12 -B -m casaubon.compare --matrix 325 Arius 381 \
  --claim '!priorabsence(word)' --claim 'begotten(word,father)' \
  --claim 'count(naturalwills,two)'
```

```text
Claim                    325        Arius      381        POOLED
!priorabsence(word)      SUPPORTED  OPPOSED    OPEN       BOTH
begotten(word,father)    SUPPORTED  SUPPORTED  SUPPORTED  SUPPORTED
count(naturalwills,two)  OPEN       OPEN       OPEN       OPEN
```

Each cell answers the displayed sign. SUPPORTED means only that
sign follows, OPPOSED means only its opposite follows, BOTH means both
follow and OPEN means neither follows in this fragment. Removing the `!`
exchanges SUPPORTED and OPPOSED. The other two verdicts stay fixed.

Each named column closes just that document. The second row has independent
support in all three, including [381, Exposition of the 150, Son](../../sources/03-constantinople/case.json).
POOLED closes their combined **original grants**. In the first row each
sign already has a source, so the pooled clash needs no new deduction.
For a deduction that requires combining premises, see the hypothetical
[case 10 example above](#use-the-api-with-distributed-premises).

The `--json` option returns the same data as the Python API.

```python
from casaubon.compare import matrix

table = matrix(["John1526", "Quicumque", "Augustine5"], ["proceeds(spirit, word)"])
assert table["rows"] == [{"claim": "proceeds(spirit,word)",
                          "statuses": ["open", "supported", "supported"],
                          "pooled": "supported"}]
```

Both sequences must be nonempty. The first contains document keys and
the second explicit typed formulas. Each row's `statuses` follows `documents` in
order. Repeated keys and claims retain their positions, even when formulas
normalize to the same text. Each distinct key contributes once to the pool.
The table prints every selected cell, so fewer keys fit on a narrow
terminal. Invalid selections raise `ValueError` or exit with status 2 on
the CLI. Positional comparisons cannot be combined with `--matrix` or `--claim`.

The matrix reports verdicts only. The proof behind one cell appears in
`python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'`.
Two-way comparison provides proof indexes and accepts hypothetical grants.

### Which formula replaces “one will”?

In the [wills dialogue](../../sources/07-wills/dialogue.txt), A and B
share the council text so that only the meaning of “one will” varies.
A counts natural faculties and B counts the will of the acting person.
A matrix must ask the same question across every column, so
`--matrix 681 --claim union --claim 'one will'` flags **matrix claim 2**.
An explicit formula asks about an affirmation unless prefixed by `!`.
B’s question specifies a personal count of one.

```sh
python3.12 -B -m casaubon.compare --matrix 681 --claim 'count(personalwills,one)'
```

Both `681` and `POOLED` answer OPEN because the pool still contains
only the council. Adding Cairo and putting the two readings on separate
rows shows which answer depends on the new evidence.

```sh
python3.12 -B -m casaubon.compare --matrix 681 2014 \
  --claim 'count(naturalwills,one)' --claim 'count(personalwills,one)'
```

Both fragments oppose a count of one natural will. Although the council
describes the two wills as being in accord, the selected clauses leave
the personal count OPEN. The pooled SUPPORTED answer on the second row
comes from [Cairo §8](../../sources/07-wills/README.md).

Document keys are checked before claims, which are numbered from one in
input order. An invalid key or formula leaves standard output empty even
with `--json`. The CLI uses `SortError.diagnostic()` to escape embedded
line breaks in the error detail. In Python the same method gives a
single line, while `str(error)` can contain a literal line break.
The exception retains the offending value and, for an invalid argument,
its position within the formula.

### Scope of the results

OPEN concerns only the selected grants and rules. A signed denial is a
claim in this language. Constructively ruling out a derivation is a separate
obligation. These reports compute forward closure and emit no [Agda
certificates](../../agda/README.md). Forward closure and backward certificate
search share inputs. Agda checks the emitted contexts.

Signed intersection compares fixed claims. In the [patterns study](../patterns/README.md)
two structures can satisfy the same existential conjunction with different
witnesses. The product’s universal property gives a unique map into
the product for each pair of maps from the same structure to the factors.
Neither question is tested by this report.
