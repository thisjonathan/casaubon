# Offline source index

**Does “one will” contradict the two wills of Constantinople III?**
If A means one natural faculty, the answer is yes. If B means one will
of the acting subject, the same clauses leave the question open. A text
search finds the same words in both questions. The [offline index](#export-and-replay)
shows what each speaker counted and which passage could settle the question.

## Trace a question through its readings

In the [case 07 exchange](../../sources/07-wills/dialogue.txt#L2-L14),
A and B deliberately share all the grants of `681`. Each chooses a reading
privately. Under **Questions**, **one will** (`#ref-question-one-will-17d819837a7c`)
brings the four occurrences together.

| Transcript line | Reading | Evidence available | Result |
| --- | --- | --- | --- |
| 3 | A has yet to choose | `681` | `AMBIGUOUS` |
| 5 | A · `will=natural` → `count(naturalwills,one)` | `681` | `OPPOSED` |
| 11 | B · `will=personal` → `count(personalwills,one)` | `681` | `OPEN` |
| 14 | B · `will=personal` → `count(personalwills,one)` | `681`, `2014` | `SUPPORTED` |

The change in B’s answer might suggest a change of meaning. Following
`will=personal` from either row leads to the same declaration on line 10,
`B read will personal`. A’s `will=natural` leads to line 4. To see what
changed for B, we need to distinguish the evidence for a claim across
the collection from the evidence B accepts at each turn.

**Why does line 11 link to a source that B has yet to accept?** Both of
B’s rows link to the same entry in **Signed claims**,
`#ref-claim-affirm-count-personalwills-one`. Its only **Direct grants**
entry leads to [Cairo §8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39)
(`2014`). **Asked as** leads back to **one will**. Each line number opens
the original question in the case entry, where **Line** returns to the group.

The claim entry covers the whole index. **Active documents** records
what B can use on that turn. On line 11 neither sign follows in B’s
fragment. B adds Cairo on line 13 and keeps the reading. On line 14
both documents are active, but the proof needs only `2014`. The
[full transcript](../../sources/07-wills/dialogue.txt) ends with two pooled questions.

On line 5 the link is on **opposite**, `!count(naturalwills,one)`.
There is no direct grant of this denial. The rule
`naturalwillsTwoExcludesOne` takes its premise, `count(naturalwills,two)`,
from [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21).
Both `681` and `2014` supply that count. The [rule](../../casaubon/corpus.py#L94-L101)
excludes other counts of the same thing. Inferring one personal will from
one subject would require a further step the rules do not supply.

“One will” is an English dialogue phrase. The [study of the two readings](../studies/07-wills.md)
uses [local summaries](../../sources/07-wills/README.md) and mappings.
Neither document has a transcription or gloss in the catalog.

### When a speaker changes the reading

In [case 02](../../sources/02-hypostasis/dialogue.txt#L2-L15), Lucian
keeps the same document, `362`. Under a temporary supposition he counts
persons on line 13. The three hypostases of the [local mapping of the
Tomus §§5–6](../../sources/02-hypostasis/case.json#L8-L12) exclude one
on that reading. After `pop`, the question on line 15 again counts
essences, and the same passage grants one. This offline extract shows
both questions with the declarations that govern them.

```sh
python3.12 -B -c 'from casaubon.index import render
for line in render().splitlines():
    if "Lucian read" in line or "#ref-read-02-" in line:
        print(line)'
```

The first question row links to line 12 and the second to line 4.
The earlier ambiguous question has no selected reading. Each link
identifies the last `read` still in force for that speaker and phrase
key, even across nested suppositions. Only declarations used to resolve
questions appear. Explicit formulas, including pooled questions, need
no reading link. The declaration records a choice in the dialogue and
supplies no premise for the proof.

## Look up an exact signed claim

**Do two languages give us two independent grants?** In **Excerpts**, the
[Greek and Latin entries](../../sources/catalog.json#L33-L63) have different
words and the same denial.

| Transcription fragment | Excerpt ID | Editorial reading |
| --- | --- | --- |
| γεννηθέντα οὐ ποιηθέντα | `nicaea-son` | The editor reads making as creation. |
| natum non factum | `nicaea-latin` | The Latin rendering supplies no independent premises. |

Both English glosses say “not made”. Under **Direct grants**, the formula
`!created(word)` links to [Profession §1](../../sources/01-nicaea/case.json#L8-L13)
in `325`. **Claim** beside it opens **Signed claims**, where the two
excerpts share that one grant. The separate grant from `381` has its own
locator. A leading `!` records a signed denial. Proving that no derivation
of the affirmative exists would be a separate task.

Each **Transcription** has a **Local gloss** and an **Editorial reading**.
Both are commentary. Neither adds premises or rules. An excerpt ID marks
an explicit catalog mapping that may illustrate only part of a grant.
An excerpt without a document retains both notes under **Catalog only**.

## Follow a reference

**Can two speakers give the same answer for different reasons?** The
[Spirit clause](../../sources/catalog.json#L79-L94) in `constantinople-spirit`
includes *τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον*. Beside `proceeds(spirit,father)`,
**Claim** opens `#ref-claim-affirm-proceeds-spirit-father`. **Asked as**
leads to [case 09, lines 4 and 5](../../sources/09-florence/dialogue.txt#L2-L5).
Both speakers get `SUPPORTED`.

* **Direct grant.** GreekText uses `381`. The document key in **Direct grants**
  links to [Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18).
  The formula there opens **Signed predicates**, where each key returns to
  the passage granting that exact formula. The excerpt ID leads to its own
  locator and edition link, separate from the document’s.
* **Inference.** UnionText uses `1439`. Florence directly grants
  [`jointorigin(spirit,father,word)`](../../sources/09-florence/case.json#L8-L11).
  Under **Possible rules**, the premise of `jointfather` leads to this grant.
  Its **Editorial reason** says “Read 'from' inclusively for this comparison.”
  On that reading, naming the Son alongside the Father still permits the
  answer GreekText gave. The explanation belongs to the [rule](../../casaubon/corpus.py#L78-L85).
  It adds no words to the decree and gives `1439` no direct grant of `proceeds(spirit,father)`.

If “from the Father” meant “from the Father alone,” joint origin would
no longer suffice. The other route, `solefather`, explains why an exclusive
source would also count as a source. Its premise is stronger than the
claim under discussion. Although GreekText temporarily assumes exclusive
origin in the [Florence exercise](../../sources/09-florence/dialogue.txt#L11-L14),
no document supplies it. That is why this route reads **Applies in none**.

The two routes appear together in this offline extract from the repository root.

```sh
python3.12 -B -c 'from casaubon.index import render
print(render().split("### `proceeds(spirit,father)`\n", 1)[1].split("<a id=", 1)[0])'
```

**Possible rules** lists every rule with that signed conclusion. **Applies in**
checks all premises against each document’s forward closure separately,
even when the conclusion is also a grant. **None** means no single document
enables the rule. Speaker assumptions and pooling play no part in this check.
**Opposite asked as** links questions about the other sign. Only direct
grants and rule conclusions have claim entries. Other formulas, including
premises outside that set, remain plain code.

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

The exporter checks transcripts in case order and stops at the first error.
If both cases 07 and 09 contain invalid UTF-8, the diagnostic on standard
error names `sources/07-wills/dialogue.txt` and gives the decoder’s byte
position. The command exits with status 2 and writes no Markdown. After
you restore case 07 and rerun the command, the diagnostic names
`sources/09-florence/dialogue.txt`. Restoring both originals recovers the
same index on the next run.

The shell opens `reference.md` before the exporter starts, so `>` can
create an empty file or truncate an existing one even if the export fails.
To keep a previous index, redirect to a fresh filename and replace the old
copy only after a successful run.

Edition links are external. A viewer that strips inline HTML anchors
(`<a id="…"></a>`) can display the text but may lose same-page navigation.

The replays show intervening moves and proof dependencies. The catalog
queries return the two readings of the Nicene clause. The source queries
test the procession claim separately in each document.

```sh
python3 -B -m casaubon run 07
python3 -B -m casaubon run 10
python3 -B -m casaubon catalog nicaea-son
python3 -B -m casaubon catalog nicaea-latin
python3 -B -m casaubon source 381 'proceeds(spirit,father)'
python3 -B -m casaubon source 1439 'proceeds(spirit,father)'
```

### What the rows record

**Cases** distinguishes **Defines** (from each `case.json`) from **Transcript uses**.
Case `09` defines `1439` and uses both `381` and `1439`, one per speaker.
The single entry for `381` links to its definition in case 03 and use in
03 and 09. Case 10 has no documents. Case 11 reuses earlier ones.

**Transcript uses** includes every selection during a fresh replay, even
temporary selections without a question, supplementary lists and the expansion
of `seven`. Comments, notes, reports and local assertions add no documents.
**Active documents** lists the shared selection and the named speakers’
supplements once per key in sorted order. After `pop` the previous selections
apply again. Neither list identifies the premises a proof actually uses.

**Questions** groups every `?` turn by lowercasing and folding whitespace,
retaining the sign and keeping different wordings separate. Within a group,
rows follow case and physical line order, counting blank lines and comments.
Original questions display with spacing folded. **Readings** lists the
registered alternatives. A row shows only the choice active then.
`AMBIGUOUS` and `ILL-TYPED` are diagnostics without judgments or document
lists. Commitments, reports and rule requests create no question rows.

**Multiple speakers** counts distinct names within a case. **pooled**
combines premises for one joint question. In [case 10](../../sources/10-premises/dialogue.txt),
`A&B ? theotokos(mary)` gives `OPEN`, `SUPPORTED`, `BOTH`, `OPEN`.
The middle two turns occur inside a supposition. Even the supported turn
shows **Active documents · none**. The speakers supply all the premises.
Local commitments remain hypothetical throughout. Comparing separate
closures would keep only conclusions each speaker reaches independently.

### Fragment identifiers

* Case numbers, case-sensitive document keys, excerpt IDs and signed predicate
  heads give `#ref-case-09`, `#ref-doc-381`, `#ref-excerpt-constantinople-spirit`
  and `#ref-predicate-deny-created`, for example.
* Claim fragments join `affirm` or `deny`, the predicate and ordered arguments
  with hyphens, as in `#ref-claim-deny-count-naturalwills-one`. Locator edits
  leave them intact.
* Passage fragments join `ref-passage`, the document key, a slug and the first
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
selections, escaping and deterministic output.

```sh
python3 -B -m unittest tests.test_source_index tests.test_reader_index tests.test_case_links
python3 -B -m unittest tests.test_guide_index
```

[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The index listings, external editions and historical attributions lie
outside that check.
