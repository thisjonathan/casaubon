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
of a grant. Catalog glosses and readings are local commentary. Use
`python3 -B -m casaubon catalog constantinople-spirit` to read the transcription
alongside those notes.

## Stable links and checks

Case numbers, case-sensitive document keys, excerpt IDs and signed predicate
heads determine their fragments, for example `#ref-case-09`, `#ref-doc-381`,
`#ref-excerpt-constantinople-spirit` and `#ref-predicate-deny-created`.
Passage fragments use the document key, a readable slug and the first twelve
hex digits of the SHA-256 digest of the exact UTF-8 registry locator. Reordering
records leaves these links intact. Editing the locator changes its fragment.
Duplicate targets and unresolved links stop generation before output.

Run `python3 -B -m unittest tests.test_source_index` to check the links, direct
grants in both directions, transcript selections, escaping and deterministic
output. These checks do not verify external editions or historical attribution.
