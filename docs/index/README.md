# Offline source index

From the repository root, print a UTF-8 Markdown reference with Python 3.10 or newer.

```sh
python3 -B -m casaubon.index
```

To keep a copy, redirect stdout to a new file of your choice.

```sh
python3 -B -m casaubon.index > reference.md
```

The exporter reads the local [source mappings and transcripts](../../sources/README.md)
and [catalog](../../sources/catalog.json). It fetches nothing and creates no output
file itself. Edition links point outside the index. Open the Markdown in a viewer
that preserves inline HTML anchors and same-page fragment links. A viewer that
strips `<a id="…"></a>` can still display the text.

## Follow a reference

1. Under **Cases**, follow `09`. The [Florence exercise](../../sources/09-florence/README.md)
   defines `1439`. Its [speakers](../../sources/09-florence/dialogue.txt) select
   both `381` and `1439`, one each.
2. Follow `381` to its single entry. It links to its definition in case 03
   and use in both 03 and 09. Under **Exposition of the 150, Spirit**, follow
   `constantinople-spirit` to the excerpt’s edition and locator. The document
   and the excerpt have separate edition links.
3. Follow `proceeds(spirit,father)` from the passage to **Signed predicates**.
   Each document key there returns to the passage granting that exact formula.
   Florence grants `jointorigin(spirit,father,word)` directly. The rule
   `jointfather` supplies the separate conclusion about the Father, so `1439`
   has no entry under `proceeds`.

**Defines** follows each `case.json`. **Transcript uses** records the union of
documents selected at any turn of a fresh dialogue, including temporary selections,
supplementary lists and the expansion of `seven`. A selection counts even without
a subsequent question. The list says nothing about simultaneous acceptance or
which sources a proof needs. Comments, notes, reports and local assertions add
no documents. Case 10 is an exercise without documents. Case 11 reuses earlier
documents without defining any.

Direct grants are the repository’s signed interpretations. A leading `!` records
denial. An absent entry establishes neither denial nor impossibility of proof.
An excerpt ID marks an explicit catalog mapping, which may illustrate only part
of a grant. Each **Transcription** is followed by the catalog’s **Local gloss**
in English and **Editorial reading** explaining how the editors interpret the
passage. Both notes are local commentary. Neither adds a premise or a rule.
An excerpt without a document keeps both notes and is marked **Catalog only**.

## Look up an exact signed claim

Search the exported Markdown for `γεννηθέντα οὐ ποιηθέντα` or `natum non factum`.
Compare “not made” in the two glosses. The Greek entry’s **Editorial reading**
identifies the step from making to creation. The Latin entry explains why the
rendering supplies no independent premises. To check both notes against the
local catalog, run

```sh
python3 -B -m casaubon catalog nicaea-son
python3 -B -m casaubon catalog nicaea-latin
```

Under **Direct grants** in either excerpt, follow **Claim** beside
`!created(word)` to **Signed claims**.
The formula itself returns to the registry passage. The Greek `nicaea-son`
and Latin `nicaea-latin` transcriptions share one editorial mapping under
`325`, **Profession §1**. The separate grant from `381` has its own locator.
The signed denial is distinct from a proof that creation cannot be derived.

To compare a direct grant with a rule conclusion, try

```sh
python3 -B -m casaubon.index > reference.md
python3 -B -m casaubon source 381 'proceeds(spirit,father)'
python3 -B -m casaubon source 1439 'proceeds(spirit,father)'
```

Open `#ref-claim-affirm-proceeds-spirit-father` in the reference. **Direct grants**
links each document to its registry locator and lists only excerpts mapped to
that exact grant there. **Possible rules** lists every rule with that signed
conclusion. Follow the premise of `jointfather` to Florence’s joint origin.
This step reads “from” inclusively. The alternative `solefather` would require
exclusive origin, a hypothetical assumption in case 09.

**Applies in** checks every premise against each document’s forward closure
separately, even when the conclusion is also a grant. **None** means no single
document enables that rule. The index does not pool documents, adopt speaker
assumptions or decide a query’s verdict. An `OPEN` verdict in the CLI concerns
only the selected fragment. Agda checks emitted contexts, not these listings.

The entries cover direct grants and rule conclusions. Premises outside that
set appear as plain code. For example, `!count(naturalwills,one)` has a rule
from `count(naturalwills,two)` in `681` and `2014`. This leaves the personal
axis untouched. Only `2014` directly grants `count(personalwills,one)`.

## Stable links and checks

Case numbers, case-sensitive document keys, excerpt IDs and signed predicate
heads determine their fragments, for example `#ref-case-09`, `#ref-doc-381`,
`#ref-excerpt-constantinople-spirit` and `#ref-predicate-deny-created`.
Claim fragments join the sign, predicate and ordered arguments with hyphens,
as in `#ref-claim-deny-count-naturalwills-one`. They survive locator edits.
Passage fragments use the document key, a readable slug and the first twelve
hex digits of the SHA-256 digest of the exact UTF-8 registry locator. Reordering
records leaves these links intact. Editing the locator changes its fragment.
Duplicate targets and unresolved links stop generation before output.

Run `python3 -B -m unittest tests.test_source_index tests.test_reader_index`
to check links, grants, rule applicability, transcript selections, escaping
and deterministic output. These checks do not verify external editions or
historical attribution.
