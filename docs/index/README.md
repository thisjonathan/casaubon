# Offline source index

**Does “one will” contradict the two wills of Constantinople III?**
The council distinguishes Christ’s human will from his divine will.
If we count natural faculties of willing, “one will” contradicts
the council’s count of two. Yet the editor also reads the council
as affirming one acting subject. Does that give us grounds to
attribute one personal will to Christ?

In the offline index we can look up the council by name and find
four turns on which the same words get different answers.
To explain the difference we need to know what each speaker counts
and which passages each can cite.

## Trace a question through its readings

In the [offline index](#export-and-replay) (`reference.md`), use your
viewer’s Find command for Constantinople III.
Under **Documents**, the council’s entry (`681`) lists two cases under
**Used in**. Follow **07** to the [case 07 exchange](../../sources/07-wills/dialogue.txt#L2-L14).
Beside `A ? one will`, **Line 3** opens all four occurrences of
**one will** under **Questions** (`#ref-question-one-will-17d819837a7c`).

On line 2, `use 681` gives both speakers the premises, or *grants*,
that the editor assigns to the selected council passages. A and B
share these premises by design but choose their readings independently.
We know what evidence A has on line 3 from the transcript. The index
shows no document list there because A has yet to say what to count.

| Transcript line | Reading | Evidence available | Result |
| --- | --- | --- | --- |
| 3 | A has yet to choose | `681` | `AMBIGUOUS` |
| 5 | A · `will=natural` → `count(naturalwills,one)` | `681` | `OPPOSED` |
| 11 | B · `will=personal` → `count(personalwills,one)` | `681` | `OPEN` |
| 14 | B · `will=personal` → `count(personalwills,one)` | `681`, `2014` | `SUPPORTED` |

On lines 5 and 11, A and B put different questions to the same
passages. A asks about one natural will and B about one personal
will. With the rules in use here, the selected clauses yield neither
B’s claim nor its denial. The first passage mapped under `681`,
*Exposition, following the five synods*, gives us one acting subject.
To infer one personal will from that premise we would need a rule
Casaubon lacks.

What changes for B on line 14? Both `will=personal` links lead to
line 10, `B read will personal`. With the reading fixed, we can
compare **Active documents**. On line 11 B has only `681`. On line 14
B also has the Cairo agreement (`2014`).

To find the passage that settles B’s question, follow
`count(personalwills,one)` from either row to its **Signed claims**
entry (`#ref-claim-affirm-count-personalwills-one`). Under **Direct grants**
the only link leads to the local mapping of
[Cairo §8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39).
That section alone supplies the proof. Even the link from line 11
leads here because the claim entry lists grants across the whole
index. Under **Asked as**, **one will** takes us back to the four
rows.

The index groups the questions together and skips the move that
changes B’s evidence. On line 13 of the [full transcript](../../sources/07-wills/dialogue.txt),
`B uses 2014` adds Cairo for B alone. The HTML collection shows that
move at `collection.html#case-07-line-13`, just above the proof on
line 14. Only at the end of the exchange do A and B pool their
premises for two questions.

Does Cairo’s answer to B conflict with the council’s answer to A?
On line 5, `will=natural` leads to A’s choice on line 4. On that
same row for line 5, **opposite** links to the denial,
`!count(naturalwills,one)`.
No passage grants this denial directly. Under **Possible rules**,
follow `count(naturalwills,two)` to find the passages that supply
this premise. Both the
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
For these witnesses the
[study of the two readings](../studies/07-wills.md) relies on
[local summaries](../../sources/07-wills/README.md) and mappings.
The index can tell us which passage the editor cites for a count.
It cannot tell us what words either witness used for it.

### When a speaker changes the reading

B keeps the meaning of “will” fixed while the evidence changes.
How can we tell when a speaker changes the meaning instead?
In [case 02](../../sources/02-hypostasis/dialogue.txt#L2-L15)
Lucian keeps the same document, `362`, throughout. On line 13,
under a temporary supposition, he asks about one *hypostasis*,
counting persons. The [local mapping of the Tomus §§5–6](../../sources/02-hypostasis/case.json#L8-L12)
gives three persons, which excludes one. After `pop` restores his
earlier reading, the same words on line 15 ask about essence.
The passage grants one essence.

The following command picks out Lucian’s declarations and the links
that show which declaration governs each question.

```sh
python3.12 -B -c 'from casaubon.index import render
for line in render().splitlines():
    if "Lucian read" in line or "#ref-read-02-" in line:
        print(line)'
```

The links from lines 13 and 15 lead to lines 12 and 4, respectively.
The later question points further back because Lucian’s choice on
line 12 expired with the supposition. Even across nested suppositions,
each link identifies the last `read` still in force for that speaker
and phrase key.

The index lists only declarations used to resolve questions. Lucian’s earlier
ambiguous question has no selected reading. Explicit formulas,
including pooled questions, need none. Choosing a reading determines
which claim to ask about without supplying a premise for its proof.

## Look up an exact signed claim

At Nicaea, did the bishops deny that the Son was created? The
[Greek and Latin entries](../../sources/catalog.json#L33-L63)
both gloss the relevant words as “not made”. If we follow the
editor in taking *made* to mean *created*, do we have two
independent grants?

With the excerpt ID `nicaea-son` we can go straight to the Greek
quotation under **Excerpts**. Its locator, *Profession, clause on
the Son*, places it in Urkunde 24. The Latin entry gives a rendering
of the same clause.

| Transcription fragment | Excerpt ID | Editorial reading |
| --- | --- | --- |
| γεννηθέντα οὐ ποιηθέντα | `nicaea-son` | The editor reads making as creation. |
| natum non factum | `nicaea-latin` | The Latin rendering supplies no independent premises. |

In `!created(word)`, `word` names the Son and the leading `!`
marks a signed denial. In either entry, follow that formula under **Direct grants** to
[Profession §1](../../sources/01-nicaea/case.json#L8-L13), the local
locator in `325`. Choose **Claim** beside the formula to see which
passages grant this exact denial. Both excerpt IDs appear under
one grant from `325`. The separate grant from `381` has its own
locator. Proving that the affirmative cannot be derived is a
separate task.

The Greek excerpt goes on to speak of the Son’s shared essence
with the Father. Its ID links the whole excerpt to the denial even
though only part of the quotation bears on making. To locate
particular words within a **Transcription**, use the catalog’s
phrase search. The **Local gloss** and **Editorial reading** add
neither premises nor rules. Unlinked excerpts retain both notes
under **Catalog only**.

## Follow a reference

The [Spirit clause](../../sources/catalog.json#L79-L94)
in `constantinople-spirit` includes *τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον*.
The editor takes these words to say that the Spirit proceeds from
the Father. In the dialogue about Florence two speakers agree on
this point. Can both cite a clause that grants it directly?

Beside `proceeds(spirit,father)`, **Claim** opens
`#ref-claim-affirm-proceeds-spirit-father`. Follow **Asked as** to
[case 09, lines 4 and 5](../../sources/09-florence/dialogue.txt#L2-L5).
Both speakers get `SUPPORTED`. Their **Active documents** tell us
where to look for their reasons.

GreekText uses `381`. Back at the claim entry, the key `381` under
**Direct grants** opens
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18).
There the excerpt ID returns to the quotation’s own locator and edition
link. The formula opens **Signed predicates**, where each key beside
that exact formula leads to a passage granting it.

UnionText uses Florence (`1439`), which is missing from **Direct grants**
for this claim. Under **Possible rules**, the premise of `jointfather`
leads to Florence’s grant of
[`jointorigin(spirit,father,word)`](../../sources/09-florence/case.json#L8-L11).
Florence names the Son alongside the Father. Why does that suffice
for the answer GreekText gave? Under **Editorial reason** the
[rule](../../casaubon/corpus.py#L78-L85) says “Read 'from' inclusively for this comparison.”
On that reading we can infer procession from the Father without
adding words to the decree or giving `1439` a direct grant of
`proceeds(spirit,father)`.

If “from the Father” meant “from the Father alone,” joint origin would
no longer suffice. The other rule, `solefather`, allows us to infer
procession from the stronger premise of exclusive origin. GreekText
temporarily assumes exclusive origin in the
[Florence exercise](../../sources/09-florence/dialogue.txt#L11-L14).
Does any document supply that premise on its own? The command below
prints the claim entry so we can compare **Applies in** for the two
rules.

```sh
python3.12 -B -c 'from casaubon.index import render
print(render().split("### `proceeds(spirit,father)`\n", 1)[1].split("<a id=", 1)[0])'
```

For `jointfather`, **Applies in** includes `1439`. For `solefather`
the entry reads **Applies in none**. No document supplies the
premise GreekText assumed.

For any signed claim, **Possible rules** lists every rule with that
conclusion. **Applies in** checks each document separately. Do its
grants and their consequences supply all the premises of the rule?
The index makes this check even if the document grants the conclusion
directly. It ignores speaker assumptions and pooling. **Opposite asked as**
links to questions about the other sign.

## Stable links and checks

### Export and replay

To follow the links within the index offline, you can save a copy
as `reference.md`. From the repository root, the exporter reads the
[local mappings and transcripts](../../sources/README.md) and
[catalog](../../sources/catalog.json). With Python 3.10 or newer,
the first command writes UTF-8 Markdown to standard output. The
second redirects that output to a file.

The shell opens `reference.md` before export, so even a failed run can
leave a new or existing file empty. Redirect to a fresh filename and
replace an earlier copy only after success.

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

Edition links are external. Viewers that strip inline HTML anchors
(`<a id="…"></a>`) may lose same-page navigation.

Which premises did the speakers actually use? Replaying cases 07
and 10 shows the intervening moves and the premises each proof
depends on. The two catalog queries retrieve the Nicene readings
in Greek and Latin. The last two commands test procession from the
Father separately in `381` and `1439` so we can compare the direct
grant with the inference.

```sh
python3 -B -m casaubon run 07
python3 -B -m casaubon run 10
python3 -B -m casaubon catalog nicaea-son
python3 -B -m casaubon catalog nicaea-latin
python3 -B -m casaubon source 381 'proceeds(spirit,father)'
python3 -B -m casaubon source 1439 'proceeds(spirit,father)'
```

### What the rows record

Why does case 09 list two documents when its `case.json` introduces
only one? In **Cases**, **Defines** names the documents introduced
there. Case `09` defines `1439` but uses both `381` and `1439`, one per
speaker. The entry for `381` links to its definition in case 03 and
its use in 03 and 09. A case with no new documents may use none,
as case 10 does, or reuse earlier ones, as case 11 does.

**Transcript uses** records every document selected during a fresh
replay, including temporary selections that lapse before a question,
speakers’ supplements, and the documents selected by `seven`.
Comments, notes, reports, and local assertions add no selections.
For a particular judgment, **Active documents** lists the shared
selection and the named speakers’ supplements once per key in sorted
order. After `pop` the previous selections apply again. Neither list
tells us which premises a proof used.

To compare answers to the same words, **Questions** groups `?`
turns by wording. The index lowercases the wording and folds
whitespace but retains the sign. Rows follow case and physical line
order, counting blank lines and comments. Each line number opens the
original question with spacing folded. **Line** returns to the group.
**Readings** lists the alternatives. Each row shows only the choice
in force. `AMBIGUOUS` and `ILL-TYPED` give no judgment or document list.

Why can we find a claim in the HTML collection even when the index
gives us no link for it? On line 5 of case 07, A asks about
`count(naturalwills,one)`. The index prints that formula as plain
code because **Signed claims** includes only direct grants and rule
conclusions. No passage grants one natural will and no rule concludes
it. Its denial gets a link because a rule concludes it. A formula
that occurs only as a rule premise likewise has no claim entry.

The collection’s **Claims** cards cover direct grants, single-document
conclusions, and claims judged during replay. A’s question earns the
affirmative a card even though A gets `OPPOSED`. The collection also
displays every nonblank transcript line, so we can read the commitments,
reports, and rule requests that **Questions** omits.

How can a question with **Active documents · none** get a proof?
In [case 10](../../sources/10-premises/dialogue.txt), A grants that Mary
bore the child in his humanity, and B affirms the Word’s divinity.
Under a temporary supposition B identifies the child with the Word.
Neither speaker alone can yet establish Mary’s title of *Theotokos*,
but together they can. A then denies the title. Ending the supposition
removes both the identification and the denial.

The four answers to `A&B ? theotokos(mary)` are thus `OPEN`,
`SUPPORTED`, `BOTH`, and `OPEN`. On the two middle turns, inside
the supposition, the speakers can prove the title and then also its
denial entirely from hypothetical commitments.

How do we know the speakers pooled their premises? **Multiple speakers**
counts distinct names within a case. It can also appear when speakers
ask separately, as A and B did about Christ’s will. The **pooled**
label tells us that a question combines their premises for one turn.
Comparing their conclusions instead would keep only what each could
reach independently.

### Fragment identifiers

Which links will still lead to the same entry after an edit?
The part of the link after `#` identifies its target. Some fragments
depend on a name. Others depend on the wording or position of a
passage or question.

* Case numbers, case-sensitive document keys, excerpt IDs, and signed predicate
  heads give `#ref-case-09`, `#ref-doc-381`, `#ref-excerpt-constantinople-spirit`,
  and `#ref-predicate-deny-created`, for example.
* Claim fragments join `affirm` or `deny`, the predicate, and ordered arguments
  with hyphens, as in `#ref-claim-deny-count-naturalwills-one`. Locator edits
  leave them intact.
* Passage fragments join `ref-passage`, the document key, a slug, and the first
  twelve hex digits of the SHA-256 digest of the exact UTF-8 registry locator.
  The slug lowercases the locator, replaces runs outside `[a-z0-9]` with
  hyphens, trims edge hyphens, and takes the first 48 characters, falling back
  to `text` if empty. Reordering records preserves links. Editing the locator
  changes its fragment.
* Question fragments join `ref-question`, the slug, and the same digest prefix,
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
