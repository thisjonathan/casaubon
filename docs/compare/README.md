# Compare fragments offline

## Follow a phrase into a matrix

Find the Greek phrase in the [local catalog](../../sources/catalog.json).
In `nicaea-before` the transcription is “πρὶν γεννηθῆναι οὐκ ἦν”.
The local gloss reads “Before he was begotten he was not.” The editorial
mapping takes account of the condemnation surrounding those words.
Ask about the resulting **denial** alongside two other signed questions.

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

## Compare two fragments

From the repository root, choose two case-sensitive document keys from
`python3 -m casaubon list`. Quote the optional signed formula in the shell.

```sh
python3 -m casaubon.compare 325 Arius
python3 -m casaubon.compare 325 Arius '!priorabsence(word)'
python3 -m casaubon.compare John1526 Quicumque 'proceeds(spirit,word)' --json
```

By default the query asks the same question in three contexts. It adds no grant and
doesn't filter the report. Use an explicit formula such as
`count(personalwills,one)`. To choose a reading for “one will”, use the
[dialogue language](../dialogues/README.md). Invalid keys and ill-typed
queries give a diagnostic on stderr and exit status 2.

## Find direct grants that another fragment derives

Start with the [catalog](../../sources/catalog.json) entry `quicumque-spirit`.
Its Latin “a Patre et Filio” has the working gloss “from Father and Son”.
Follow the [case 13 mapping](../../sources/13-procession/case.json) to the
question about the Son.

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
conclusion. These links identify the editions recorded locally. The
[alternative readings](../../sources/13-procession/README.md) matter here.
A collective grant alone in the creed would make both proofs derived.
Keeping only Augustine's count would leave the question OPEN in that fragment.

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

## Read the comparison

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

For example, [325 and Arius](../../sources/01-nicaea/case.json) share
`begotten(word,father)`. The closing anathemas (§2) of 325 exclude prior
absence. The close of the letter in Church History I.4 grants it in the Arius
mapping. The query `!priorabsence(word)` gets SUPPORTED, OPPOSED and BOTH
in left, right and pooled order. Even pooled, `count(naturalwills,two)`
stays OPEN. The [short quotation](../../sources/catalog.json) under
`nicaea-before` omits the condemnation that determines the sign. Treating
the quoted words as an assertion would erase this conflict.

In [case 13](../../sources/13-procession/README.md), John1526 grants
procession from the Father without exclusivity. Quicumque grants that same
relation and, on the distributive reading, procession from the Son. The
query `proceeds(spirit,word)` therefore gets OPEN, SUPPORTED and SUPPORTED. Adding exclusivity to John would let `solenotson` derive
the opposite. No such premise is added here. Compare Quicumque with
Augustine5 to see a direct grant and a deduction by `jointson` agree.

## Use the API with distributed premises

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

OPEN concerns only the selected grants and rules. A signed denial is a
claim in this language. Constructively ruling out a derivation is a separate
obligation. These reports compute forward closure and emit no [Agda
certificates](../../agda/README.md). Signed intersection also makes no claim
about [existential patterns or product maps](../patterns/README.md).
