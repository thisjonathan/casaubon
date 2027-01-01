# Offline source index

**Does “one will” contradict the two wills of Constantinople III?**
The council distinguishes Christ’s human will from his divine will.
If we mean a natural faculty of willing, “one will” contradicts
the council’s count of two. What if we mean the will of the person
who acts? To cite the council for one personal will, we would need
to show how that count follows from the passages we have selected.

## Trace a question through its readings

In the [offline index](#export-and-replay) (`reference.md`), use your
viewer’s Find command for Constantinople III. Under **Documents**,
the council’s entry (`681`) lists two cases under **Used in**.
Follow **07** to the [case 07 exchange](../../sources/07-wills/dialogue.txt#L2-L14).
There, **Line 3** beside `A ? one will` opens all four occurrences
of **one will** under **Questions** (`#ref-question-one-will-17d819837a7c`).

The editor assigns a set of premises, or *grants*, to the selected
passages of the council. A and B deliberately share those premises
but choose their readings independently. Lines 5 and 11 show
what the choice of reading changes when the evidence stays the same.
On lines 11 and 14 B keeps the reading fixed and varies the evidence.

| Transcript line | Reading | Evidence available | Result |
| --- | --- | --- | --- |
| 3 | A has yet to choose | `681` | `AMBIGUOUS` |
| 5 | A · `will=natural` → `count(naturalwills,one)` | `681` | `OPPOSED` |
| 11 | B · `will=personal` → `count(personalwills,one)` | `681` | `OPEN` |
| 14 | B · `will=personal` → `count(personalwills,one)` | `681`, `2014` | `SUPPORTED` |

Both of B’s `will=personal` links lead to line 10, `B read will personal`.
Follow `count(personalwills,one)` from line 11 to its **Signed claims**
entry (`#ref-claim-affirm-count-personalwills-one`).
Under **Direct grants** the only link leads to the local mapping of
[Cairo §8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39).

Why does the index point to Cairo while B’s question is still `OPEN`?
The claim entry lists grants across the whole index. To see which
documents B could use at the time, follow **Asked as** back to
**one will** and compare **Active documents**. On line 11 B has
only `681`. With the rules in use here, the selected clauses yield
neither the personal count nor its denial. The first passage mapped
under `681` does give us one acting subject, but inferring one personal
will from that premise would require a rule Casaubon lacks. On line 14
B also has the Cairo agreement (`2014`), and §8 alone supplies the proof.

The index groups the questions together and skips the move that
changes B’s evidence. On line 13 of the [full transcript](../../sources/07-wills/dialogue.txt),
`B uses 2014` adds Cairo for B alone. The HTML collection shows that
move at `collection.html#case-07-line-13`, just above the proof on
line 14. Only at the end of the exchange do A and B pool their
premises for two questions.

Does Cairo’s answer to B conflict with the council’s answer to A?
Back in the index, `will=natural` on line 5 leads to A’s choice on
line 4. On the same question row, follow **opposite**,
`!count(naturalwills,one)`, to see why A gets `OPPOSED`. No passage
grants this denial directly. Under **Possible rules**, follow
`count(naturalwills,two)` to see who grants the premise. Both the
[Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21)
and Cairo §8 give that count. The [rule](../../casaubon/corpus.py#L94-L101)
`naturalwillsTwoExcludesOne` rules out one natural will because
the two counts concern the same thing. The rule says nothing
about personal wills, so §8 can answer B without reversing A’s answer.

Can we quote either witness as saying “one will”? All four occurrences
under **Questions** belong to the English dialogue. Your viewer’s Find
command searches the exported page, including the catalog excerpts.
It cannot search the full texts or follow links into external editions.
Neither `681` nor `2014` has a catalog transcription or gloss.
The [study of the two readings](../studies/07-wills.md)
therefore relies on [local summaries](../../sources/07-wills/README.md) and mappings.

### When a speaker changes the reading

B keeps the meaning of “will” fixed while the evidence changes.
Lucian does the reverse. In [case 02](../../sources/02-hypostasis/dialogue.txt#L2-L15)
he keeps `362` throughout. Under a temporary supposition he asks about
one *hypostasis* on line 13, counting persons. The [local mapping of the
Tomus §§5–6](../../sources/02-hypostasis/case.json#L8-L12) gives three,
which excludes one. After `pop` restores his earlier reading, the same
words on line 15 ask about essence. The passage grants one essence.

```sh
python3.12 -B -c 'from casaubon.index import render
for line in render().splitlines():
    if "Lucian read" in line or "#ref-read-02-" in line:
        print(line)'
```

The links from lines 13 and 15 lead to lines 12 and 4 respectively.
Each identifies the last `read` in force for that speaker and phrase
key, even across nested suppositions. Only declarations used to resolve
questions appear. Lucian’s earlier ambiguous question has no selected
reading. Explicit formulas, including pooled questions, need none.
Choosing a reading supplies no premise for the proof.

## Look up an exact signed claim

If you know the name `nicaea-son`, start in **Excerpts**. Its locator,
*Profession, clause on the Son*, identifies the Greek quotation in
Urkunde 24. The [Greek and Latin entries](../../sources/catalog.json#L33-L63)
both gloss the relevant words as “not made”. Do they give us two
independent grants?

| Transcription fragment | Excerpt ID | Editorial reading |
| --- | --- | --- |
| γεννηθέντα οὐ ποιηθέντα | `nicaea-son` | The editor reads making as creation. |
| natum non factum | `nicaea-latin` | The Latin rendering supplies no independent premises. |

In either entry, follow `!created(word)` under **Direct grants** to
[Profession §1](../../sources/01-nicaea/case.json#L8-L13), the local
locator in `325`. Choose **Claim** beside the formula. Both excerpt
IDs appear under the same grant, while the separate grant from `381`
has its own locator. The leading `!` records a signed denial.
Proving that the affirmative cannot be derived is a separate task.

For positions within a **Transcription**, use the catalog’s phrase
search. An excerpt ID links the whole excerpt to a grant it may
illustrate only in part. Its **Local gloss** and **Editorial reading**
add neither premises nor rules. Unlinked excerpts retain both notes
under **Catalog only**.

## Follow a reference

The [Spirit clause](../../sources/catalog.json#L79-L94) in `constantinople-spirit`
includes *τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον*. Does the Spirit proceed
from the Father? Beside `proceeds(spirit,father)`, **Claim** opens
`#ref-claim-affirm-proceeds-spirit-father`. Follow **Asked as** to
[case 09, lines 4 and 5](../../sources/09-florence/dialogue.txt#L2-L5).
Both speakers get `SUPPORTED`. Only one can point directly to the clause.

GreekText uses `381`. Its key under **Direct grants** opens
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18).
There the excerpt ID returns to the quotation’s own locator and edition
link. The formula opens **Signed predicates**, where each key beside
that exact formula leads to a passage granting it.

UnionText uses `1439`. Under **Possible rules**, follow the premise of
`jointfather` to Florence’s grant of
[`jointorigin(spirit,father,word)`](../../sources/09-florence/case.json#L8-L11).
Under **Editorial reason** the [rule](../../casaubon/corpus.py#L78-L85)
says “Read 'from' inclusively for this comparison.” Naming the Son
alongside the Father then permits GreekText’s answer without adding
words to the decree or giving `1439` a direct grant of `proceeds(spirit,father)`.

If “from the Father” meant “from the Father alone,” joint origin would
no longer suffice. The other rule in the extract below, `solefather`,
allows us to infer procession from the stronger premise of exclusive
origin. Although GreekText temporarily assumes it in the
[Florence exercise](../../sources/09-florence/dialogue.txt#L11-L14),
no document supplies it. That explains **Applies in none**.

```sh
python3.12 -B -c 'from casaubon.index import render
print(render().split("### `proceeds(spirit,father)`\n", 1)[1].split("<a id=", 1)[0])'
```

**Possible rules** lists every rule with that signed conclusion.
**Applies in** checks for all its premises among each document’s
grants and their consequences, even if the document grants the
conclusion directly. It ignores speaker assumptions and pooling.
**Opposite asked as** links questions about the other sign.

## Stable links and checks

### Export and replay

From the repository root, the exporter reads the [local mappings and transcripts](../../sources/README.md)
and [catalog](../../sources/catalog.json) offline. With Python 3.10 or newer,
it writes UTF-8 Markdown to standard output. The second command redirects
that output to a file.

```sh
python3 -B -m casaubon.index
python3 -B -m casaubon.index > reference.md
```

The exporter stops at the first transcript error in case order. If
both cases 07 and 09 contain invalid UTF-8, standard error names
`sources/07-wills/dialogue.txt` and the decoder’s byte position. The
exporter exits with status 2 without writing Markdown. Restore case 07
and the next run names `sources/09-florence/dialogue.txt`. Restoring
both originals recovers the same index.

The shell opens `reference.md` before export, so even a failed run can
leave a new or existing file empty. Redirect to a fresh filename and
replace an earlier copy only after success. Edition links are external.
Viewers that strip inline HTML anchors (`<a id="…"></a>`) may lose
same-page navigation.

Replay shows intervening moves and proof dependencies. The catalog
queries retrieve the two Nicene readings. The source queries test
procession separately in each document.

```sh
python3 -B -m casaubon run 07
python3 -B -m casaubon run 10
python3 -B -m casaubon catalog nicaea-son
python3 -B -m casaubon catalog nicaea-latin
python3 -B -m casaubon source 381 'proceeds(spirit,father)'
python3 -B -m casaubon source 1439 'proceeds(spirit,father)'
```

### What the rows record

In **Cases**, **Defines** names the documents introduced in `case.json`.
Case `09` defines `1439` but uses both `381` and `1439`, one per speaker.
The entry for `381` links to its definition in case 03 and use in 03
and 09. Case 10 has no documents. Case 11 reuses earlier ones.

**Transcript uses** includes every selection during a fresh replay,
even temporary ones without a question, supplements, and the expansion
of `seven`. Comments, notes, reports, and local assertions add none.
**Active documents** lists the shared selection and the named speakers’
supplements once per key in sorted order. After `pop` the previous
selections apply again. Neither list tells us which premises a proof used.

**Questions** groups `?` turns by wording, lowercasing and folding
whitespace but retaining the sign. Rows follow case and physical line
order, counting blank lines and comments. Each line number opens the
original question with spacing folded. **Line** returns to the group.
**Readings** lists the alternatives. Each row shows only the choice in force.
`AMBIGUOUS` and `ILL-TYPED` give no judgment or document list.

To see what happened between questions, use the HTML collection.
It displays every nonblank transcript line, including commitments,
reports, and rule requests omitted from **Questions**. Its **Claims**
cards cover direct grants, single-document conclusions, and claims
judged during replay. A’s question on line 5 of case 07 therefore
earns `count(naturalwills,one)` a card even though A gets `OPPOSED`.

In the index, **Signed claims** includes only direct grants and rule
conclusions. No passage grants one natural will and no rule concludes
it, so the formula on line 5 appears as plain code. Its denial gets
a link because a rule concludes it. The same restriction applies
to formulas that appear only as premises.

**Multiple speakers** counts distinct names within a case. A **pooled**
question combines their premises for one turn. In [case 10](../../sources/10-premises/dialogue.txt),
`A&B ? theotokos(mary)` gives `OPEN`, `SUPPORTED`, `BOTH`, `OPEN`.
The middle two turns fall inside a supposition. Even the supported turn
shows **Active documents · none** because the speakers supply all the
premises as hypothetical commitments. Comparing their conclusions
instead would keep only what each could reach independently.

### Fragment identifiers

* Case numbers, case-sensitive document keys, excerpt IDs, and signed predicate
  heads give `#ref-case-09`, `#ref-doc-381`, `#ref-excerpt-constantinople-spirit`
  and `#ref-predicate-deny-created`, for example.
* Claim fragments join `affirm` or `deny`, the predicate, and ordered arguments
  with hyphens, as in `#ref-claim-deny-count-naturalwills-one`. Locator edits
  leave them intact.
* Passage fragments join `ref-passage`, the document key, a slug, and the first
  twelve hex digits of the SHA-256 digest of the exact UTF-8 registry locator.
  The slug lowercases the locator, replaces runs outside `[a-z0-9]` with
  hyphens, trims edge hyphens and takes the first 48 characters, falling back
  to `text` if empty. Reordering records preserves links. Editing the locator
  changes its fragment.
* Question fragments join `ref-question`, the slug and the same digest prefix,
  both computed from normalized wording, with no empty-slug fallback.
  Question lines such as `#ref-line-07-11` and reading declarations such
  as `#ref-read-07-10` use physical line numbers and move when earlier
  lines are inserted.

Duplicate targets and unresolved links stop generation before output.
The offline tests check links, grants, rule applicability, transcript
selections, escaping, and deterministic output.

```sh
python3 -B -m unittest tests.test_source_index tests.test_reader_index tests.test_case_links
python3 -B -m unittest tests.test_guide_index
```

[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The index listings, external editions, and historical attributions lie
outside that check.
