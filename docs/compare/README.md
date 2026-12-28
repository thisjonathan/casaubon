<a id="compare-fragments-offline"></a>

# Does agreement on a conclusion establish common premises?

The *Quicumque* names Father and Son in its account of the Spirit’s
procession. Augustine speaks of *unum principium*, one principle.
If both witnesses agree that the Spirit proceeds from the Son, what
premise could a reader cite on the authority of both?

On the readings adopted here, **the two fragments share two conclusions
and no direct premise**. The difficulty lies in getting from Augustine’s
count to the persons he counts together.

[The Latin evidence](../studies/13-procession.md) · [Common ground across the collection](../research/common-ground.md) · [Offline examples](#reproduction-and-reference)

## Read the comparison

In the Spirit clause of the [Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp),
*a Patre et Filio* names both persons. The catalog glosses the phrase
as “from Father and Son” ([quicumque-spirit](../../sources/catalog.json#L221-L237)).
Reading the complements distributively gives us a separate claim for
each person. The [case mapping](../../sources/13-procession/case.json)
therefore grants `proceeds(spirit,word)` directly to `Quicumque`.
Here `word` designates the Son.

In [Augustine, *De Trinitate* V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm),
the catalog renders *sic relative ad Spiritum Sanctum unum principium*
as “So in relation to the Holy Spirit, one principle.”
The [augustine-principle](../../sources/catalog.json#L238-L253) record
distinguishes what the excerpt counts from what the preceding argument
identifies. On the editor’s account of that argument, `Augustine5`
grants `jointorigin(spirit,father,word)` as well as
`count(principles,one)`. From joint origin alone the rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L81)
derive the two relations the creed grants outright.

A **grant** is a premise the editor assigns to a passage. A fragment’s
**closure** consists of all its grants and everything that follows from them.
The first two columns below give each fragment’s answer after inference.
The last two start the reasoning afresh, first from just the grants
found in both fragments, then from every grant found in either.

| Question | Quicumque | Augustine5 | Shared grants | Pooled grants |
| --- | --- | --- | --- | --- |
| `proceeds(spirit,word)` | SUPPORTED | SUPPORTED | OPEN | SUPPORTED |
| `count(principles,two)` | OPEN | OPPOSED | OPEN | OPPOSED |

Both pooled answers coincide with Augustine’s, for different reasons.
Each witness independently establishes procession from the Son, whereas
only Augustine’s exact count excludes two principles. Naming two persons
leaves the count open in the creed. Neither question can be settled from
shared grants. Even the creed’s remaining premise, a denial that the
Spirit was created, has no counterpart among Augustine’s grants.

The order of comparison matters. Intersecting the two closures preserves
both relations of procession. Intersecting the grants first leaves
nothing from which to derive either relation. A difference between two
chosen proofs alone could never show this, since a further proof might
use only shared premises.

The [alternative readings](../../sources/13-procession/README.md#three-readings)
show where the result turns. If we read the creed collectively, replacing
its two relations with joint origin, both witnesses can derive procession
from the Son on **the same grounds**. If instead we restrict Augustine
to the count alone, his answer about the Son becomes OPEN even as he
continues to exclude two principles. The pooled verdicts would look the
same in all three comparisons.

### Where silence ends

Could pooling ever supply a conclusion that neither side reaches alone?
For [whole documents under the registered rules](../research/theory.md#one-theorem-about-all-selections),
each rule has a premise whose every supplier already proves the conclusion.
Consequently every sign in a pool has an individual witness. The Latin
pair illustrates this result. The guarantee depends on how the premises
are distributed, as we can see by giving speakers parts of an argument.

The question in [Who can prove the title?](../studies/10-premises.md)
is whether Mary may be called *Theotokos*. In the
[hypothetical case 10 dialogue](../../sources/10-premises/dialogue.txt#L1-L16)
the speakers start without documents, commitments or readings. A grants
`born(child,mary,human)` and B grants `god(word)`. Even together they
lack a link between the child and the Word. Inside the supposition B adds
`sameperson(child,word)`. Now [`birth` and `title`](../../casaubon/corpus.py#L68-L77)
can run in succession. The first attributes the child’s human birth to the
Word. The second combines that result with the Word’s divinity. Neither
speaker alone can take even the first step.

The pool therefore answers SUPPORTED in both studies. Only in the
argument for the title do two OPEN answers precede it.
The [two hypothetical controls](../studies/10-premises.md#two-controls-with-the-same-pooled-grants)
make the distinction exact. A grants the intermediate conclusion
`born(word,mary,human)` directly and B grants `god(word)`. If each also
grants the other’s premise, the pooled claims stay the same.
Only in the second trial does each speaker independently prove the title.

In the original exercise A next denies the title. The pooled proof
survives, so the verdict becomes BOTH. Whether Mary gave divinity its
beginning remains OPEN. The exercise borrows an argument from Cyril’s
second letter without importing [`431`’s denial about origin](../studies/10-premises.md#what-does-cyril-deny).
After `pop`, both the identity premise and A’s denial expire. The pooled
title returns to OPEN.

### Who says “he was not”?

Even where pooling adds no conclusion, it can reveal a conflict.
In [Nicaea I and Arius](../studies/01-nicaea.md) both witnesses affirm
that the Father begot the Son. They divide over the claim that before
he was begotten he did not exist.

The [local catalog](../../sources/catalog.json) transcribes the second
reported proposition in the closing anathemas of `325` as
“πρὶν γεννηθῆναι οὐκ ἦν” ([nicaea-before](../../sources/catalog.json#L64-L78)).
Its English gloss reads “Before he was begotten he was not.”
The same ending, οὐκ ἦν, occurs in the opening clause of §4 of Arius’s
letter to Eusebius ([arius-before](../../sources/catalog.json#L17-L31)).
The editorial reading takes the first of the letter’s alternatives,
“begotten.” Arius affirms the absence. The negative sense of “was not”
is already in `priorabsence(word)`.

The short Nicene quotation omits the condemnation recorded in the
catalog note. That framing accounts for the direct denial
`!priorabsence(word)` in [Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16).
In the [case mapping](../../sources/01-nicaea/case.json), Profession §1
and the close of the letter in *Church History* I.4 each grant
`begotten(word,father)`. It is their only common claim. Pooling brings
the two signs of prior absence together without adding a single claim.

**Counterfactual.** A transcription stripped of its frame could be read
as a bare report. With the profession intact and the denial omitted,
`!priorabsence(word)` becomes OPEN for `325` and OPPOSED in the pool.
Attributing the quoted assertion to the council instead would make prior
absence a second point of agreement. The words alone cannot decide
between these attributions.

The [last question in case 01](../../sources/01-nicaea/dialogue.txt#L13)
asks about two natural wills. Neither sign follows even in the pool.
That silence belongs to the selected grants and rules. The
[`681` fragment](../../sources/07-wills/case.json) grants precisely
`count(naturalwills,two)` at “Exposition, natural volitions and action”.
The clash about prior absence gives no reason to answer the wills question
either way.

## Reproduction and reference

The commands run offline from the repository root. Transcriptions,
glosses and mappings here come from local records. External links
identify recorded editions. None was consulted for this comparison.

```sh
python3.12 -B -m casaubon catalog --case 13
python3.12 -B -m casaubon run 13
python3.12 -B -m casaubon run 01
python3.12 -B -m casaubon run 10
python3.12 -B -m casaubon source 681 'count(naturalwills,two)'
```

### Compare two fragments

The two case-sensitive document keys come from `python3.12 -B -m casaubon list`.
The optional signed formula is quoted for the shell.

```sh
python3.12 -B -m casaubon.compare Quicumque Augustine5 'proceeds(spirit,word)'
python3.12 -B -m casaubon.compare 325 Arius
python3.12 -B -m casaubon.compare 325 Arius '!priorabsence(word)'
python3.12 -B -m casaubon.compare John1526 Quicumque 'proceeds(spirit,word)' --json
```

The optional query adds three verdicts to the full report without changing
the grants. It takes an explicit formula such as `count(personalwills,one)`.
The [dialogue language](../dialogues/README.md) also lets a speaker choose
a reading for “one will”. Invalid keys and ill-typed queries give a
diagnostic on stderr and exit status 2.

* **Common** lists the signed claims each side establishes independently.
  **Left only** and **Right only** give the two differences. A claim missing
  on one side may be open there. A clash requires the opposite sign.
* **New after pooling** starts with the two sets of original grants together,
  closes them under the same rules, then removes everything either side could
  already derive. A new proof of an old claim doesn't count.
* **Conflicts** lists each pair of opposite signs in the pooled closure,
  including any clash already present on one side. The independent
  sections show where each sign first appears. A conflict can occur with
  zero new claims.

The first command reports two common conclusions. To recover the shared
grants column as well, the following example intersects the keys of the
two direct grant indexes before applying the rules. The passage labels
can differ even when the signed claims match.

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

These indexes record direct document grants only. A speaker’s local
commitments would need separate treatment.

The last command pairs [John 15:26, Nova Vulgata](../../sources/catalog.json#L206-L220)
with the creed. The relative clause on the Spirit of truth gives `John1526`
procession from the Father without exclusivity. For `proceeds(spirit,word)`
John answers OPEN, the creed SUPPORTED and the pool SUPPORTED. Under a
hypothetical exclusive reading of John,
`soleorigin(spirit,father)` would let `solenotson` derive the opposite
and the pool would give BOTH.

### Find direct grants that another fragment derives

```sh
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5 'proceeds(spirit,word)' --json
```

The first command shows two differences, for the Father and the Son. The
second selects just the signed claim about the Son. Both sides say SUPPORTED.
The right-hand proof starts with `jointson` and leads back to the grant
of joint origin.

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
key or a `Speaker`. The comma in `("John1526",)` makes a one-element tuple.
Validation reads the keys once and each context needs them again, so
`Speaker.books` requires a tuple of document keys with standard tuple
iteration. Iterators and tuple subclasses that override iteration raise
`ValueError` before the first key is read. A bare string in `Speaker.books`
or a list or `None` passed as a side also raises `ValueError` before
the query is checked.

The JSON report from `proof_diff` includes
`documents`, the normalized `query` (or null) and sorted `rows`. Each side
reports its status and the chosen proof, conclusion first, visiting each
signed premise once per side per row. `premises` links each step to its
support. Origins retain rule names and reasons, document locators or local
labels for hypothetical grants.

Only signs established independently on both sides and granted directly
on just one side qualify. A direct grant takes precedence over any available deduction.
The other sign can still make a status BOTH. An empty list means no matching
difference, even if two grants cite different passages or two deductions
use different rules. The filter excludes pooled results and alternative
proofs. It takes two positional inputs and an optional exact signed
formula. It cannot be combined with `--matrix` or `--claim`.

### Which passages supply the same premise?

John’s relative clause names the Father. On the [distributive reading of
the creed](../../sources/13-procession/README.md), the creed grants that
same relation alongside procession from the Son. When a speaker accepts
John first, the chosen proof cites John. Where does the creed appear?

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

Augustine’s citation belongs to the premise of joint origin. Reading
*De Trinitate* V.14.15 only as a count of principles would remove that
premise and with it the comparison row.

The Python option adds `direct_origins` only to direct steps in retained
rows. Each list gives `document`, `locator` and `url` for every book on
that side granting the exact sign, once per book in first-use order.
A purely local grant has an empty list. Rule steps keep their usual
fields, and the selected proof stays the same. Omitting the option
preserves the default output.

### Can one citation serve every comparison?

Suppose an editor combines [John 15:26 and Augustine V.14.15](../../sources/13-procession/case.json)
in one entry on procession from the Father. Which passage should appear
in the margin? The [Spirit clause of 381](../../sources/03-constantinople/case.json#L15-L18)
shares John’s direct affirmation. [Florence, *Laetentur caeli* §1300](../../sources/catalog.json#L255-L269)
shares Augustine’s premise of joint origin, from which `jointfather`
derives the same conclusion. The choice of citation depends on which
council the reader sets beside the entry.

Each block pools its members’ direct grants. A group of blocks succeeds
when the grants common to those pools prove the signed claim under the
reading’s accepted rules. Since the two councils share neither route,
the group of all three blocks fails. That leaves `common_representatives`,
which tests only that group, free to accept both citations vacuously.
The two successful pairs impose incompatible demands on the first block.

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

Withholding the inference removes the comparison that required Augustine,
so John works throughout. Restricting Augustine to the count alone would
also free the editor to cite John, but Florence would still prove the
claim on its own under the registered rules. Neither change supplies a
denial.

The [fixed-selection criterion](../research/theory.md#a-criterion-for-a-fixed-selection)
explains why the report gives only maximal successful groups, indexed
from zero. Dropping a block leaves every shared premise available.
One selection must therefore work on each maximal group in every supplied
reading. The names stay fixed while the proof can vary. A passage granting
both premises could share a different argument with each council.
The test preserves the existence of a proof of one sign, without requiring
a particular derivation or testing the opposite sign.

Both helpers take nonempty, disjoint blocks of names and at least one
reading. Each reading pairs direct grants for every name (possibly empty)
with accepted registered rule names. The product of block sizes gives
`total`. The nonnegative integer `max_checks` (default 10,000) limits
complete choices in input product order, excluding the computation of
supports and maximal groups. Support enumeration can be exponential.
`fixed_representatives` lists every successful selection among the
`checked` choices. When `truncated` is true, a witness still establishes
`possible=True`, while an unsuccessful prefix gives `None`. Only an
exhaustive failure gives `False`.

### Can the reader withhold either inference?

[Leo’s Letter 28 V](../../sources/catalog.json#L141-L155) gives the editor
a crucifixion to set beside [Cyril’s Anathema XII](../../sources/catalog.json#L125-L140).
The anathema also affirms suffering directly. On the registered reading,
Leo needs `cross` to get there. [Cyril’s second letter](../../sources/04-ephesus/case.json#L4-L23)
(`431`) takes another route. The child suffered, and the child is the
Word, so `passion` attributes that suffering to the Word in his humanity.
Can Leo represent an entry combining the two letters whenever the
reader can establish that the Word suffered in the flesh?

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

When the two rules stand or fall together, Leo works. With both rules
the letters’ entry shares crucifixion with the anathema, and with neither
only the anathema succeeds on its own. Allowing `cross` alone still
requires Leo for the pair. Allowing `passion` alone breaks the pair,
yet the letters’ entry still succeeds **on its own**. Only `431` can
preserve that success. If the editor instead [records suffering directly
in Leo](../../sources/04-ephesus/README.md#god-suffered), Leo works under
all four assignments. The choice turns on how the editor uses Leo’s
contrast between the two natures.

With `withdrawable`, one selection must work across every supplied reading
and every subset of its designated accepted rules. Other accepted rules
stay fixed and absent rules stay absent. For restrictions such as accepting
both rules together or neither, the admissible readings can be listed
explicitly with the option omitted. In either mode `maximal_groups`
describes each supplied reading before any withdrawals.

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

Either liberty by itself leaves Cyril available. With `cross` in force,
only Cyril shares Leo’s premise. Without the rule, the comparison with
Leo falls away, but the first entry can still succeed alone. If the
editor has also shortened Cyril, **only Gregory can account for that
success**. No single citation covers both situations.

This last obligation depends on the [case reading](../../sources/12-gregory/case.json#L12-L16)
of Gregory as affirming an event. His contrast between flesh and divinity
speaks of capacity. If the editor withholds the event grant from Gregory
at the outset, the shortened entry loses its last proof when the reader
withholds `cross`. Cyril then works throughout because there is no longer
a success to preserve in that situation.

Each pair in `withdrawable_grants` makes a direct signed grant optional
for that name alone. Every subset can be withdrawn independently of the
rules in `withdrawable`. An absent grant or rule stays absent in its
reading. Omitting a grant leaves other suppliers and possible inferences
intact. It supplies no denial.

#### Why one check per support suffices

The fixed-selection criterion applies to every edited reading. To avoid
listing them all, the helper finds minimal supports consisting of direct
grants and required rule permissions. For each support it takes the
largest nonempty group of blocks whose pools supply all its grants and
allows just the required permissions alongside the fixed rules.

For a particular selection, leave every unchosen witness intact. A chosen
name must retain its fixed grants and each optional premise of this
support that nobody else in its block supplies. All its other optional
grants can go at once. The pools still supply the support, so this is an
admissible test that any working selection must pass. Two supports covering
the same blocks can force different premises to remain.

Conversely, every successful edited comparison contains a minimal support.
Its group lies inside the group tested for that support, and its selected
names retain at least the grants forced there. Whatever proof those names
shared in the test survives dropping blocks and allowing the additional
grants and permissions. The proof may differ from the one in the pools.
Finding minimal supports can take exponential time. That search, indexing
suppliers, computing retained grants and finding maximal groups all lie
outside the `max_checks` bound on complete selections.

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

This takes a snapshot inside the [case 10 supposition](../../sources/10-premises/dialogue.txt).
The rule `birth` needs grants from both speakers. Its conclusion feeds
`title`. With `a.claims["!theotokos(mary)"] = "A"`, a fresh comparison
shows the deduction clashing with a local denial.

Each input can be a document key or a `Speaker` with a tuple of document
keys in `books` and canonical signed literals mapped to origin strings in
`claims`. Shared books belong on both sides. The API leaves speakers
unchanged and ignores their phrase readings. Invalid keys or formulas raise
`ValueError`.

The returned dictionary is the `--json` payload. `documents` records the
input keys by side. `left`, `right` and `pooled` index proofs by signed claim.
Each proof’s `premises` refer to entries in the same index. Grants have
empty premise lists. `origin` names a document and passage, a local label or a rule
and its reason. The interpreter keeps one proof per sign per context. Swapping
inputs can change which shared origin wins in the pool while preserving
membership. The lists `common`, `left_only`, `right_only` and `new` are sorted.
Each `conflicts` pair gives the affirmation and denial as keys into `pooled`.
Without a formula, `query` is null.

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

In the [wills dialogue](../../sources/07-wills/dialogue.txt), A and B can
choose different readings of “one will”. A matrix needs the same question
across every column. With `--matrix 681 --claim union --claim 'one will'`,
the error identifies **matrix claim 2** as the row that needs an explicit
signed formula. An unprefixed formula asks about an affirmation and a
leading `!` asks about its denial.

To ask B’s question while keeping the council as the only witness,
the typed formula names what B counts and gives the proposed number.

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
