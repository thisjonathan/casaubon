<a id="compare-fragments-offline"></a>

# Does agreement on a conclusion establish common premises?

Suppose we want to cite two witnesses for the claim that the Holy
Spirit proceeds from the Son. The Latin creed known as the *Quicumque*
names Father and Son together. Augustine speaks of *unum principium*,
one principle or source. Whom does Augustine take that one source
to be? On the reading adopted here, he means Father and Son together.

Both citations now belong in the margin. Could we also give a single
argument for the claim and cite either passage for its premises?
To find out, we trace each answer back to the text. Combining the
evidence too soon can make an argument available to one writer look
like common ground.

## Read the comparison

The [Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp)
says *a Patre et Filio*, “from Father and Son”
([quicumque-spirit](../../sources/catalog.json#L221-L237)).
Reading *from* distributively, once with each name, gives us two
claims. The Spirit proceeds from the Father and from the Son. In
the second claim, `proceeds(spirit,word)`, the Word is the Son.

The [case mapping](../../sources/13-procession/case.json) records
both claims as **grants**, premises the editor assigns directly to
the passage. The third and last grant for `Quicumque` denies that
the Spirit was created.

For [Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
the local catalog gives *sic relative ad Spiritum Sanctum unum principium*,
“So in relation to the Holy Spirit, one principle.”
We take this as an [exact count of principles of procession](../studies/13-procession.md),
`count(principles,one)`. The excerpt names neither Father nor Son.
In [augustine-principle](../../sources/catalog.json#L238-L253) the
editor identifies them jointly as the source on the strength of
the preceding argument. We rely on that account for the second
grant in `Augustine5`, `jointorigin(spirit,father,word)`, since
the preceding Latin is missing from the local record.

From joint origin the rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L81)
let us infer each person’s participation. Both relations of
procession thus belong to each passage’s **closure**, the set of
its grants and everything the rules let us infer from them.

The comparison report lists both relations under **Common**. For
`proceeds(spirit,word)` it cites the creed’s Spirit clause on one
side and the inference by `jointson` on the other.

Could a reader of the creed also use `jointson`? The
[study of common ground](../research/common-ground.md) shows how
a direct grant can hide a second proof. Here the full lists of
grants settle the question. On our distributive reading the creed
grants neither the joint origin that `jointson` requires nor the
count of one principle. Those are Augustine’s only two grants, so
**the two lists have no premise in common**.

That is why the first row below gives SUPPORTED for each passage
and OPEN for **Shared grants**. Starting with only what both grant,
we can establish neither procession from the Son nor its denial.
The [worked calculation](#reproduction-and-reference) shows how to
recover this column.

What if we start with everything *either* passage grants? To see
whose answer the **Pooled grants** give us, we also ask whether
the Spirit proceeds from two principles. The rules are the same
in all four columns.

| Question | Quicumque | Augustine5 | Shared grants | Pooled grants |
| --- | --- | --- | --- | --- |
| `proceeds(spirit,word)` | SUPPORTED | SUPPORTED | OPEN | SUPPORTED |
| `count(principles,two)` | OPEN | OPPOSED | OPEN | OPPOSED |

The pooled answers match Augustine’s in both rows. Only the first
reflects agreement. Augustine’s exact count of one excludes two
principles (OPPOSED). Naming two persons, as the creed does, leaves
the number of principles OPEN.

Would the pooled answers reveal a change in the grounds of agreement?
On one of the [alternative readings](../../sources/13-procession/README.md#three-readings),
we take *a Patre et Filio* collectively. Joint origin replaces the
creed’s two separate relations. Now either citation warrants the same
argument by `jointson`, and **Shared grants** changes from OPEN to
SUPPORTED in the first row.

If instead we keep the distributive reading and cite Augustine
only for the count, `jointson` loses its premise on his side.
His answer about the Son becomes OPEN. The creed still supplies
procession from the Son and Augustine still excludes two principles.
That is enough to keep both pooled answers fixed even as we lose
the agreement we set out to explain.

### Where silence ends

In the Latin example we could trace each pooled conclusion to at least
one passage. This holds for [whole documents under the registered rules](../research/theory.md#one-theorem-about-all-selections).
For each rule there is a premise such that every document establishing
it already establishes the conclusion. Could two readers who accept
only parts of an argument establish a claim together that neither
can establish alone?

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
bore is divine, which warrants the title Mother of God. These are
the two steps called [`birth` and `title`](../../casaubon/corpus.py#L68-L77).
Neither speaker alone can take the first step. Here the pooled
SUPPORTED answer comes from **two OPEN answers**.

The [two hypothetical controls](../studies/10-premises.md#two-controls-with-the-same-pooled-grants)
isolate the last step. A grants the intermediate conclusion
`born(word,mary,human)` directly and B grants `god(word)`. Only the
pool proves the title until each speaker also grants the other’s
premise. Then each can prove it independently, although the pool
contains exactly the same claims.

In the original supposition A goes on to deny the title. The pooled
proof survives alongside the denial (BOTH). The exercise borrows
Cyril’s argument for the title from his second letter but omits
[`431`’s denial about origin](../studies/10-premises.md#what-does-cyril-deny).
Whether Mary gave divinity its beginning therefore remains OPEN.
Ending the supposition with `pop` removes B’s identification and A’s
denial, leaving the pooled title OPEN.

### Who says “he was not”?

A denies a title that B cannot establish alone. What would entitle
us to say that two witnesses take opposite sides independently?
In [Nicaea I and Arius](../studies/01-nicaea.md) the difficulty is
that both texts contain the same Greek ending, οὐκ ἦν.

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

The two witnesses disagree about the Son’s prior absence even
though they agree that the Father begot him. In the
[case mapping](../../sources/01-nicaea/case.json), `begotten(word,father)`
is their only common claim. It comes from Profession §1 and the close
of the letter in *Church History* I.4. Pooling brings the affirmation
and denial of prior absence together without adding a single claim.

If we treated the quotation as a bare report, keeping the profession
but omitting the denial, `!priorabsence(word)` would be OPEN for `325`
and OPPOSED in the pool because Arius affirms prior absence. Crediting
the quoted assertion to the council would instead make prior absence
a second point of agreement. The quoted words alone cannot decide
between these attributions.

How far does the disagreement reach? The
[last question in case 01](../../sources/01-nicaea/dialogue.txt#L13)
asks about two natural wills. The clash about prior absence supplies
no answer either way, even in the pool. For that count we need
another witness. The [`681` fragment](../../sources/07-wills/case.json)
supplies `count(naturalwills,two)` at “Exposition, natural volitions and action”.

## Reproduction and reference

The catalog pairs the Latin excerpts with the grants for procession.
The three dialogues trace the arguments about procession, prior
absence, and Mary’s title. The last command locates the council’s
count of natural wills.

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

Which conclusions can we attribute to each passage independently?
A comparison lists them for two case-sensitive document keys from
`python3.12 -B -m casaubon list`. An optional question adds verdicts
for each side and the pool without changing the grants. Quoting the
formula protects it from the shell. A leading `!` asks about a denial.

```sh
python3.12 -B -m casaubon.compare Quicumque Augustine5 'proceeds(spirit,word)'
python3.12 -B -m casaubon.compare 325 Arius
python3.12 -B -m casaubon.compare 325 Arius '!priorabsence(word)'
python3.12 -B -m casaubon.compare John1526 Quicumque 'proceeds(spirit,word)' --json
```

The query requires an explicit formula such as `count(personalwills,one)`.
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

The first command gives three SUPPORTED verdicts for procession
from the Son. Why doesn’t it give the OPEN verdict we saw in the
table? The **Shared grants** column requires a separate calculation.
With `direct_origins=True` we can match the complete lists of document
grants by signed claim even when their passage labels differ.
Here the two indexes have no key in common, so we apply the rules
to an empty set of grants.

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

The last command pairs the creed with [John 15:26, Nova Vulgata](../../sources/catalog.json#L206-L220).
The relative clause on the Spirit of truth names the Father without
saying *alone*. Asked about the Son, `proceeds(spirit,word)`, `John1526`
answers OPEN. The creed supplies the pool’s SUPPORTED answer. On an
exclusive reading of John, `soleorigin(spirit,father)` would let
`solenotson` derive the denial, giving BOTH in the pool.

### Find direct grants that another fragment derives

Which claims does the creed grant directly that Augustine’s reader
must infer? The first comparison checks both passages for differences
of this kind. The second asks only about procession from the Son.

```sh
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5 'proceeds(spirit,word)' --json
```

Both relations qualify. For the Son the report shows SUPPORTED on
both sides. The creed supplies the claim directly. Reading Augustine’s
proof backwards takes us from `jointson` to the grant of joint origin.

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

Each side of `compare`, `proof_diff`, or `pooled_proof` takes a document
key or a `Speaker`. The comma in `("John1526",)` makes a one-element
tuple. The program reads the keys once to validate them and again
to build the contexts, so `Speaker.books` requires standard tuple
iteration. Iterators and tuple subclasses overriding iteration raise
`ValueError` before the first key is read. A bare string in
`Speaker.books`, or a list or `None` as a side, raises `ValueError`
before query validation.

A `proof_diff` row requires independent support on both sides and a
direct grant on exactly one. A direct grant takes precedence over a
deduction. Two direct grants with different citations or two
deductions by different rules yield no row. The opposite sign can
still make a verdict BOTH. The filter excludes pooled results and
alternative proofs. It accepts two positional inputs and an optional
exact signed formula and cannot accompany `--matrix` or `--claim`.

JSON gives `documents`, the normalized `query` (or null), and sorted
`rows`. Each side reports its status and chosen proof, conclusion first,
visiting each signed premise once per side per row. Each step’s
`premises` link to its support. Origins retain rule names and reasons,
document locators, or local labels for hypothetical grants.

### Which passages supply the same premise?

John and the [creed read distributively](../../sources/13-procession/README.md)
both grant procession from the Father. If a speaker accepts John
first, the chosen proof cites John. To find out where else that
speaker could have found the premise, we can ask `proof_diff` for
the direct origins of each step.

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
appears once in first-use order with `document`, `locator`, and `url`.
A purely local grant has an empty list. The default omits these lists.

### Can one citation serve every comparison?

Suppose an editor combines [John 15:26 and Augustine V.14.15](../../sources/13-procession/case.json)
in one entry on procession from the Father. Either citation justifies
the entry. Can one citation preserve the grounds of agreement
with each of two councils?

The [Spirit clause of 381](../../sources/03-constantinople/case.json#L15-L18)
shares John’s direct affirmation. [Florence, *Laetentur caeli* §1300](../../sources/catalog.json#L255-L269)
shares Augustine’s premise of joint origin, from which `jointfather`
derives the same conclusion. To preserve the shared argument with
381 the editor must cite John. To preserve the one with Florence
the editor must cite Augustine.

Why would a comparison of all three entries miss this difficulty?
Each entry forms a **block** whose passages contribute their grants
to a pool. A group of blocks succeeds when the grants shared by
their pools prove the claim under the accepted rules.

The councils share neither premise. Testing all three entries
together, `common_representatives` accepts either citation because
there is no common argument to preserve.
`fixed_representatives` asks for a choice that works in every
successful group, including an entry on its own. The two pairs
already rule out such a choice. The last trial asks whether we still need
Augustine if we withhold `jointfather`.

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

Without `jointfather`, Florence can no longer infer procession from
the Father, so the comparison that required Augustine disappears.
Reading Augustine for the count alone also frees the editor to cite
John, but leaves Florence able to prove the claim on its own.
Neither change supplies a denial.

The [fixed-selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection)
explains why `maximal_groups` reports just the two pairs in the
original comparison, numbering the blocks from zero. Dropping a
block preserves every shared premise, so a choice that works for a
pair also works for each member alone. The same names must work in
every maximal successful group across all supplied readings. A
passage granting both premises could use a different proof with
each council. The test concerns one sign and leaves its opposite
unchecked.

Both helpers require nonempty disjoint blocks and at least one reading.
Each reading pairs direct grants for every name (possibly empty) with
accepted registered rule names. The product of block sizes gives
`total`. The nonnegative integer `max_checks` (default 10,000) limits
complete choices in input product order. `fixed_representatives` lists
all successes among the `checked` choices. Even when `truncated` is true,
one witness establishes `possible=True`. Without a witness the result
is `None` until exhaustion establishes `False`.

### Can the reader withhold either inference?

We saw how withholding one rule freed the editor to cite John.
Could the choice of citation depend on which of two rules a reader
withholds? This time we compare two letters, grouped in one entry
on the Word’s suffering in the flesh, with Cyril’s Anathema XII.

On the registered reading, [Leo’s Letter 28 V](../../sources/catalog.json#L141-L155)
and [Cyril’s Anathema XII](../../sources/catalog.json#L125-L140) both
affirm crucifixion in the flesh. Cyril also affirms suffering directly,
whereas Leo needs the inference from crucifixion to suffering (`cross`).
In [Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L23)
(`431`), the child suffered and the child is the Word, so `passion`
attributes that suffering to the Word in his humanity.

Can Leo represent the two letters? We first let readers accept both
inferences or neither. We then let them accept either one alone as well.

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
and both can infer suffering. With neither, only the anathema
establishes suffering, so the choice of letter makes no difference.

Accepting just `cross` still requires Leo for the pair. The anathema
lacks the second letter’s premises about the child. With `passion`
alone the combined entry therefore loses its shared argument with
the anathema while retaining a proof **on its own**. Only `431` can preserve that
proof. No one letter will do for both readers.

The result depends on how we read Leo’s contrast between the two
natures. If it warrants [recording suffering directly in Leo](../../sources/04-ephesus/README.md#god-suffered),
Leo shares the anathema’s direct affirmation and works under all
four assignments.

With `withdrawable`, one selection must work for every subset of the
designated accepted rules in every reading. Other rules stay as supplied.
To tie the two decisions together, list the admissible readings explicitly
and omit the option. Either way, `maximal_groups` describes each reading
before withdrawals.

### When can the editor shorten Cyril?

Even if we cut the direct affirmation of suffering from Cyril’s
[Anathema XII](../../sources/catalog.json#L125-L140), he still
shares crucifixion with Leo. Now suppose Cyril represents an entry
that also includes [Gregory’s Letter 101](../../sources/catalog.json#L175-L190).
On the registered reading Gregory too affirms that the Word suffered
in the flesh. Can we still cite Cyril if a reader questions `cross`?
We try the cut and the withdrawal of the rule separately, then together.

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

With `cross` available, only Cyril shares Leo’s premise, even
after the cut. Without `cross`, Leo can no longer establish suffering.
We still have to preserve what the combined entry establishes on its
own. The uncut anathema supplies suffering directly. After the cut,
**only Gregory can preserve the entry’s independent answer**.
No single citation covers both situations.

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
to prove the claim. For each support the test groups all blocks whose
pools supply every required grant, skipping empty groups. It allows
only the required permissions alongside the fixed rules.

How little can the citations retain while their blocks still supply
that support? The test leaves uncited passages intact. Each citation
keeps its fixed grants and any optional premise the support needs
that it alone supplies in its block. Since Gregory also grants
suffering, for example, Cyril can lose that premise. A different
support for the same group may force different premises to remain.

The pools still have the support, so the citations must pass this
check. Conversely, every successful comparison after withdrawals
has a minimal support. Its blocks belong to the group tested for
that support, and its citations retain at least the grants forced
there. Otherwise a required premise would lose its only supplier.
The required permissions are still available too, so the citations’
proof survives even if it differs from the pools’ proof.

The potentially exponential search for supports, indexing suppliers,
computing retained grants, and finding maximal groups all fall outside
`max_checks`.

### Use the API with distributed premises

Which steps in the [case 10 supposition](../../sources/10-premises/dialogue.txt)
require both speakers? A grants that Mary bore the child in his
humanity. B identifies the child with the Word and affirms the Word’s
divinity. The report lists under `new` what the pool alone establishes.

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

The list includes both the Word’s human birth and Mary’s title
because `title` depends on the joint inference by `birth`. After
`a.claims["!theotokos(mary)"] = "A"`, a fresh comparison shows the
deduction clashing with a local denial.

A `Speaker` lists document keys in the tuple `books` and maps canonical
signed literals to origin strings in `claims`. Include shared books on
both sides. The API ignores phrase readings, leaves speakers unchanged,
and raises `ValueError` for invalid keys or formulas.

In the returned dictionary (the `--json` payload), `documents` records
keys by side. Each of `left`, `right`, and `pooled` indexes one proof per
sign. Its `premises` point within that index and are empty for grants.
The `origin` names a document and passage, local label, or rule and reason.
Swapping inputs can change the chosen pooled origin without changing
membership.

The lists `common`, `left_only`, `right_only`, and `new` are sorted.
Each `conflicts` pair gives the affirmation and denial as keys into
`pooled`. Without a formula, `query` is null.

### Follow a phrase into a matrix

Does the creed of 381 take a side in the dispute between Nicaea and
Arius? The catalog search locates the Nicene quotation. The first
row asks about the denial supplied by the council’s condemnation
of those words.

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
follow, and OPEN means neither follows in this fragment. Removing the `!`
exchanges SUPPORTED and OPPOSED. The other two verdicts stay fixed.

Each named column uses only that document’s grants and their
consequences. The selected clauses of 381 leave prior absence OPEN.
Yet all three witnesses agree that the Father begot the Son, as
the [Son clause of 381, Exposition of the 150](../../sources/03-constantinople/case.json)
affirms directly.

POOLED applies the rules to the combined **original grants**. In the
first row each sign already has a source, so the pooled clash needs
no new deduction. For a deduction that requires combining premises,
see the hypothetical [case 10 example above](#use-the-api-with-distributed-premises).

The `--json` option returns the same data as the Python API. For
example, one row suffices to compare all three Latin passages
on procession from the Son.

```python
from casaubon.compare import matrix

table = matrix(["John1526", "Quicumque", "Augustine5"], ["proceeds(spirit, word)"])
assert table["rows"] == [{"claim": "proceeds(spirit,word)",
                          "statuses": ["open", "supported", "supported"],
                          "pooled": "supported"}]
```

The first sequence must contain at least one document key and the
second at least one explicit typed formula. In each row the values
in `statuses` follow the order of `documents`. Repeated keys and claims
retain their positions, even when formulas normalize to the same
text. Each distinct key contributes once to the pool. The table
prints every selected cell, so fewer keys fit on a narrow terminal.
Invalid selections raise `ValueError` in Python or exit with status 2
on the CLI. Positional comparisons cannot be combined with `--matrix`
or `--claim`.

The matrix reports verdicts only. To see how Augustine’s answer
depends on joint origin, use
`python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'`.
Two-way comparison provides proof indexes and accepts hypothetical grants.

### Which formula replaces “one will”?

Why did the last row of the Nicene matrix specify *natural* wills?
In the [wills dialogue](../../sources/07-wills/dialogue.txt), A and B
begin with the same clauses of the council of 681. The phrase
“one will” is ambiguous. A asks whether Christ has one natural
faculty of willing. B asks whether the person who acts has one
personal will. The council’s count of two natural wills rules out
a single natural faculty. Does it also rule out one personal will?

A matrix must ask the same question across every column, so
`--matrix 681 --claim union --claim 'one will'` flags **matrix claim 2**.
An explicit formula asks about an affirmation unless prefixed by `!`.
For B we ask about a personal count of one.

```sh
python3.12 -B -m casaubon.compare --matrix 681 --claim 'count(personalwills,one)'
```

The council describes the two wills as being in accord, but the
selected clauses leave the personal count OPEN. With only `681` in
the pool, `POOLED` gives the same answer. In the dialogue B alone
adds the Cairo statement. Putting the two readings on separate
rows lets us see which answer changes with the new evidence.

```sh
python3.12 -B -m casaubon.compare --matrix 681 2014 \
  --claim 'count(naturalwills,one)' --claim 'count(personalwills,one)'
```

Both fragments oppose a count of one natural will. The pooled
SUPPORTED answer on the second row comes from [Cairo §8](../../sources/07-wills/README.md).
A’s denial and B’s affirmation concern different counts.

Document keys are checked before claims, which are numbered from one in
input order. An invalid key or formula leaves standard output empty even
with `--json`. The CLI uses `SortError.diagnostic()` to escape embedded
line breaks in the error detail. In Python the same method gives a
single line, while `str(error)` can contain a literal line break.
The exception retains the offending value and, for an invalid argument,
its position within the formula.

### Scope of the results

OPEN concerns only the selected grants and rules. A signed denial
can coexist with a proof of the claim it opposes, as in the Nicene
pool. Constructively ruling out a derivation is a separate obligation.
These reports compute forward closure and emit no [Agda certificates](../../agda/README.md).
Forward closure and backward certificate search share inputs.
Agda checks the emitted contexts.

When we intersect two lists of signed claims, we look for the same
affirmation or the same denial in each. In the [patterns study](../patterns/README.md)
two structures can satisfy the same existential conjunction with
different witnesses. The product’s universal property says that
for each pair of maps from the same structure to the factors, there
is a unique map into the product whose projections recover that pair.
The comparison report tests neither of these properties.
