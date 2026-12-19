# Compare fragments offline

When does a pooled answer show agreement? In [Nicaea I and Arius](../studies/01-nicaea.md),
both sides already affirm that the Father begot the Son. In
[Who can prove the title?](../studies/10-premises.md), the speakers can justify calling
Mary *Theotokos* only by combining their premises. Both pools return
SUPPORTED. Agreement requires a proof on each side.

## Read the comparison

Each side answers the signed question separately. The pool starts again
with both sets of grants and applies the same rules. OPEN marks silence
on both signs. BOTH marks a conflict.

| Study and signed question | Left | Right | Pooled |
| --- | --- | --- | --- |
| `325` and `Arius` · `begotten(word,father)` | SUPPORTED | SUPPORTED | SUPPORTED |
| `325` and `Arius` · `!priorabsence(word)` | SUPPORTED | OPPOSED | BOTH |
| `325` and `Arius` · `count(naturalwills,two)` | OPEN | OPEN | OPEN |
| Case 10 · A and B inside the supposition, before the denial · `theotokos(mary)` | OPEN | OPEN | SUPPORTED |

### Who says “he was not”?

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

### Where silence ends

The [last question in case 01](../../sources/01-nicaea/dialogue.txt#L13)
asks about two natural wills. Neither sign follows even in the pool.
That silence belongs to the selected grants and rules. The
[`681` fragment](../../sources/07-wills/case.json) grants precisely
`count(naturalwills,two)` at “Exposition, natural volitions and action”.
The clash about prior absence gives no reason to answer the wills question
either way.

In the [hypothetical case 10 dialogue](../../sources/10-premises/dialogue.txt#L1-L16)
the speakers start without documents, commitments or readings. A grants
`born(child,mary,human)` and B grants `god(word)`. Even together they
lack a link between the child and the Word. Inside the supposition B adds
`sameperson(child,word)`. Now [`birth` and `title`](../../casaubon/corpus.py#L68-L77)
can run in succession. The first attributes the child’s human birth to the
Word. The second combines that result with the Word’s divinity. Neither
speaker alone can take even the first step.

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

## Reproduction and reference

The commands run offline from the repository root. Transcriptions,
glosses and mappings here come from local records. External links
identify recorded editions. None was consulted for this comparison.

```sh
python3.12 -B -m casaubon run 01
python3.12 -B -m casaubon run 10
python3.12 -B -m casaubon source 681 'count(naturalwills,two)'
```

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

Read each cell relative to the displayed sign. SUPPORTED means only that
sign follows, OPPOSED means only its opposite follows, BOTH means both
follow and OPEN means neither follows in this fragment. Remove the `!` to
exchange SUPPORTED and OPPOSED. The other two verdicts stay fixed.

Each named column closes just that document. The second row has independent
support in all three, including [381, Exposition of the 150, Son](../../sources/03-constantinople/case.json).
POOLED closes their combined **original grants**. In the first row each
sign already has a source, so the pooled clash needs no new deduction.
For a deduction that requires combining premises, see the hypothetical
[case 10 example below](#use-the-api-with-distributed-premises).

Append `--json` for the same data returned by the Python API.

```python
from casaubon.compare import matrix

table = matrix(["John1526", "Quicumque", "Augustine5"], ["proceeds(spirit, word)"])
assert table["rows"] == [{"claim": "proceeds(spirit,word)",
                          "statuses": ["open", "supported", "supported"],
                          "pooled": "supported"}]
```

Give a nonempty sequence of document keys and a nonempty sequence of
explicit typed formulas. Each row's `statuses` follows `documents` in
order. Repeated keys and claims retain their positions, even when formulas
normalize to the same text. Each distinct key contributes once to the pool.
The table prints every selected cell, so choose fewer keys for a narrow
terminal. Invalid selections raise `ValueError` or exit with status 2 on
the CLI. Keep positional comparisons separate from `--matrix` and `--claim`.

The matrix reports verdicts only. To inspect a grant or inference, try
`python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'`.
Use two-way comparison for proof indexes and hypothetical speaker grants.
Neither mode emits Agda certificates.

### Compare two fragments

The two case-sensitive document keys come from `python3.12 -B -m casaubon list`.
The optional signed formula is quoted for the shell.

```sh
python3.12 -B -m casaubon.compare 325 Arius
python3.12 -B -m casaubon.compare 325 Arius '!priorabsence(word)'
python3.12 -B -m casaubon.compare John1526 Quicumque 'proceeds(spirit,word)' --json
```

By default the query asks the same question in three contexts. It adds no grant and
doesn't filter the report. Use an explicit formula such as
`count(personalwills,one)`. To choose a reading for “one will”, use the
[dialogue language](../dialogues/README.md). Invalid keys and ill-typed
queries give a diagnostic on stderr and exit status 2.

* **Common** lists the signed claims each side establishes independently.
  **Left only** and **Right only** give the two differences. A claim missing
  on one side may be open there. Look for its opposite before inferring a clash.
* **New after pooling** starts with the two sets of original grants together,
  closes them under the same rules, then removes everything either side could
  already derive. A new proof of an old claim doesn't count.
* **Conflicts** lists each pair of opposite signs in the pooled closure,
  including any clash already present on one side. Check the independent
  sections to see where each sign first appears. A conflict can occur with
  zero new claims.

### Find direct grants that another fragment derives

In [case 13](../../sources/13-procession/README.md), `John1526` grants
procession from the Father without exclusivity (John 15:26, relative clause
on the Spirit of truth). The Latin “a Patre et Filio” in the
[`quicumque-spirit` entry](../../sources/catalog.json#L222) has the working
gloss “from Father and Son”. On the distributive reading the
[case 13 mapping](../../sources/13-procession/case.json) grants each
relation separately. For `proceeds(spirit,word)` the answers are OPEN,
SUPPORTED and SUPPORTED. Under a hypothetical exclusive reading of John,
`soleorigin(spirit,father)` would let `solenotson` derive the opposite
and the pool would give BOTH.

`Quicumque` and `Augustine5` agree about the Son on different grounds.

```sh
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5
python3.12 -B -m casaubon.compare --proof-diff Quicumque Augustine5 'proceeds(spirit,word)' --json
```

The first command shows two differences, for the Father and the Son. The
second selects just the signed claim about the Son. Both sides say SUPPORTED.
The [Quicumque](https://sourcebooks.fordham.edu/source/quicumque.asp)
Spirit clause grants it directly under the distributive reading.
[Augustine5, V.14.15](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)
grants `jointorigin(spirit,father,word)`. The rule `jointson` supplies the
conclusion.

**[Counterfactual readings](../../sources/13-procession/README.md).** A collective
reading that replaced the creed’s two relations with the joint origin would
make both proofs derived. Keeping only Augustine’s count would leave the
question OPEN in his fragment.

```python
from casaubon.compare import proof_diff

row, = proof_diff("Quicumque", "Augustine5", "proceeds(spirit,word)")["rows"]
assert [row[s]["kind"] for s in ("left", "right")] == ["direct", "derived"]
assert row["right"]["steps"][0]["origin"].startswith("jointson · ")
```

The API accepts the same keys or speakers as `compare`. JSON includes
`documents`, the normalized `query` (or null) and sorted `rows`. Each side
reports its status and the chosen proof, conclusion first, visiting each
signed premise once per side per row. Follow `premises` to the corresponding
steps. Origins retain rule names and reasons, document locators or local
labels for hypothetical grants.

Only signs established independently on both sides with exactly one direct
grant qualify. A direct grant takes precedence over any available deduction.
The other sign can still make a status BOTH. An empty list means no matching
difference, even if two grants cite different passages or two deductions
use different rules. The filter excludes pooled results and alternative
proofs. Use it with two positional inputs and an optional exact signed
formula. It cannot be combined with `--matrix` or `--claim`.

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
`title`. Add `a.claims["!theotokos(mary)"] = "A"` and compare again to see
the new deduction clash with a local denial.

Each input can be a document key or a `Speaker` with a tuple of document
keys in `books` and canonical signed literals mapped to origin strings in
`claims`. Include shared books on both sides. The API leaves speakers
unchanged and ignores their phrase readings. Invalid keys or formulas raise
`ValueError`.

The returned dictionary is the `--json` payload. `documents` records the
input keys by side. `left`, `right` and `pooled` index proofs by signed claim.
Follow each proof's `premises` in the same index to reach grants with empty
premise lists. `origin` names a document and passage, a local label or a rule
and its reason. The interpreter keeps one proof per sign per context. Swapping
inputs can change which shared origin wins in the pool while preserving
membership. The lists `common`, `left_only`, `right_only` and `new` are sorted.
Each `conflicts` pair gives the affirmation and denial as keys into `pooled`.
Without a formula, `query` is null.

### Scope of the results

OPEN concerns only the selected grants and rules. A signed denial is a
claim in this language. Constructively ruling out a derivation is a separate
obligation. These reports compute forward closure and emit no [Agda
certificates](../../agda/README.md). Forward closure and backward certificate
search share inputs. Agda checks the emitted contexts.

Signed intersection compares fixed claims. In the [patterns study](../patterns/README.md)
two structures can satisfy the same existential conjunction with different
witnesses. The product’s universal property gives a unique map into
the product for each pair of maps from the same structure to the factors. Neither question is tested by this report.
