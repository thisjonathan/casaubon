# Browse the historical collection offline

**Who says “he was not”?** In [Arius’s letter and the Nicene anathema](../studies/01-nicaea.md),
the same Greek words, *οὐκ ἦν*, lead to opposite answers. The letter
affirms what the council quotes to condemn. A search finds both passages.
The sign of the claim depends on who takes responsibility for the words.

## Follow a phrase to a question

In [arius-before](../../sources/catalog.json#L18), §4, opening clause,
the editor singles out the first of several alternatives, the time before
generation. The [local mapping](../../sources/01-nicaea/case.json) gives
`Arius` the grant `priorabsence(word)`. Read in isolation, the second
reported proposition in [nicaea-before](../../sources/catalog.json#L65)
could give `325` the same grant. The short excerpt omits the condemnation.
The [case notes](../../sources/01-nicaea/README.md) explain why *Closing
anathemas §2* instead supplies `!priorabsence(word)`.

The **Transcriptions** list leads from `arius-before` to the question
`Reader ? priorabsence(word)`. **Other sign** leads to the denial and
its Nicene transcription. The catalog identifies [Urkunde 1](https://www.fourthcentury.com/urkunde-1/)
and [Urkunde 24](https://www.fourthcentury.com/urkunde-24/) as the Greek
sources. Edition links record provenance. No external edition was consulted.

## When does “one will” gain support?

In the [wills dialogue](../studies/07-wills.md), A and B share `681`
so that the evidence stays fixed while the meaning changes. “One will”
is initially `AMBIGUOUS`. A counts natural wills and gets `OPPOSED`
because the [Exposition](../../sources/07-wills/case.json#L16-L21)
supplies two. B counts personal wills and gets `OPEN`. The count of
natural faculties settles neither sign on B’s reading.

The [Cairo agreement, §8](../../sources/07-wills/case.json#L34-L38)
supplies `count(personalwills,one)` directly. When B adds `2014`, the
same question becomes `SUPPORTED`. The [two turns](#bookmark-a-judgment)
show where the evidence changes. The collection has no transcription
for `681`, so the [source notes](../../sources/07-wills/README.md) and
mapping matter here.

The case lists both documents under **Selected during replay**. Reading
that list as the evidence for every turn would give Cairo a say in B’s
earlier question. The builder records each document once, when a shared
`use` or a speaker’s `uses` first selects it. A later replacement or
`pop` can take the document out of the argument without erasing its
place in the history of the exchange.

Each transcript line keeps its own reply and links to the judgments
made on that turn. A commitment can therefore show both the prior
verdict and a clash that arose only after the speaker committed. The
builder reads those judgments as the interpreter produces them, without
saving a copy of every speaker after each line. The interpreter still
saves the current scope at `push` so that `pop` can restore it.

## What does agreement establish?

In the [procession study](../studies/13-procession.md), the Latin
[a Patre et Filio](../../sources/catalog.json#L222) in the Quicumque
gives a direct grant of `proceeds(spirit,word)` when “from” applies to
each name. That reading leaves the number of principles open.

[Augustine’s *unum principium*](../../sources/catalog.json#L239)
gives the count of one. How does the Son enter the proof? At V.14.15
the [editorial reading](../../sources/13-procession/README.md) takes
Father and Son together as the origin of the Spirit. The rule `jointson`
uses `jointorigin(spirit,father,word)` to reach the same answer as the
creed. A reading confined to the count would lose that premise.

## Build and check the collection

The following examples run offline from the checkout root with Python
3.10 or later and the standard library. The builder needs a new filename
and refuses to replace an existing file.

```sh
python3.12 -B -m casaubon.collection --output collection.html
python3.12 -B -m unittest tests.test_collection
```

The builder needs permission to create a temporary directory in the
destination directory and a filesystem that supports hard links. Before
creating the final name with a hard link, the builder checks that the
stream accepted every character and that the file closed successfully.
If another writer claims that name first, their file stays intact.

If writing or closing the temporary file fails, the error names the
requested output and gives the underlying cause. If the stream accepts
only part of the page, the `incomplete collection` message gives the
character count. In either case the builder removes its temporary files
and exits with status 2. Once the cause is fixed, the same command can
use the same filename if it is still free. An abrupt interruption can
leave temporary files behind.

`collection.html` opens in a modern browser with JavaScript enabled.
It needs no server or connection. Edition addresses are copyable text.
Source changes require a fresh build. In Python, after
`from casaubon.collection import render`, `render()` returns the same
HTML as a Unicode string.

The page shows recorded judgments and single-document deductions.
New questions run in the interpreter. The first pair tests the same
claim against each document separately.

```sh
python3.12 -B -m casaubon source Arius 'priorabsence(word)'  # SUPPORTED
python3.12 -B -m casaubon source 325 'priorabsence(word)'    # OPPOSED
python3.12 -B -m casaubon source 325 '!created(word)'
python3.12 -B -m casaubon run 07
```

The third question asks about a signed denial. In **Transcriptions**,
either `ομοουσιον` or `ὁμοούσιον` finds
`collection.html#transcription-nicaea-son`. The [Greek clause](../../sources/catalog.json#L33)
has *οὐ ποιηθέντα*, glossed “not made.” Taking making as creation gives
`!created(word)`. Its link opens `#claim-!created(word)`, which asks
`Reader ? !created(word)`. The **325** link
opens `#document-325`, where *Profession §1* is the registry locator
for the edition’s *Profession, clause on the Son*. The [Latin rendering, nicaea-latin](../../sources/catalog.json#L49)
shares the Greek mapping and adds no independent premises.

## Follow and print a reading tour

**Reading tours** (`collection.html#tours`) holds one typed question
fixed along each path. Each answer uses one whole mapped document,
without speaker commitments or pooling. `OPEN` is relative to that
fragment and the rules. A direct grant can also have an alternative proof.

On a fresh `collection.html` page, five presses of Tab reach **Reading
tours**. Enter brings the **Reading tours** heading into view and gives
it keyboard focus. The next Tab reaches **Person**, the first path.

| Start | Question | What changes along the path |
| --- | --- | --- |
| `collection.html#tour-person` | `suffered(word,human)` | [Nestorius](../../sources/catalog.json#L111) denies suffering in divinity, leaving this question open. [Cyril12](../../sources/catalog.json#L126) grants human suffering directly. [Leo28](../../sources/catalog.json#L142) reaches it through crucifixion in the [Ephesus study](../studies/04-ephesus.md). |
| `collection.html#tour-nature` | `count(natures,two)` | [Vincent14](../../sources/catalog.json#L286) grants union without fixing a number. The [Definition under 451](../../sources/catalog.json#L157) supplies the count in the [Chalcedon study](../studies/05-chalcedon.md). |
| `collection.html#tour-procession` | `proceeds(spirit,word)` | [John1526](../../sources/catalog.json#L207) names the Father and leaves the Son’s participation open. Quicumque and Augustine5 [agree on different grounds](#what-does-agreement-establish). |

The [person](../../sources/04-ephesus/README.md) and [nature](../../sources/05-chalcedon/README.md)
case notes explain the mappings. For the last two stops on procession,
the following commands reproduce the direct grant and the inference at
`collection.html#stop-augustine-principle`.

```sh
python3.12 -B -m casaubon source Quicumque 'proceeds(spirit,word)'
python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'
python3.12 -B -m unittest tests.test_collection_tours
```

A work title opens the transcription and editorial gloss, a document
key opens its grants and proofs, and the question opens the claim card.
The **#stop-…** link sets a bookmark before leaving a stop so Back can
return there. The four list filters leave the outline unchanged. The
browser’s Print command on the outline prints all three paths with stop
IDs, excerpts, locators and questions. Printing a linked card gives that card.

These eight editorial stops use catalog IDs, independent of display order.
For example, `collection.html#stop-leo-cross` keeps its work link, excerpt
and locator if the transcription loses its document mapping. The answer
then reads **Unavailable · no document mapping.** If the transcription
itself is missing, the bookmark still opens the stop, which reads
**Unavailable · transcription missing.** There is no link to a missing
transcription. Neither case gives a document link or a verdict.

## Navigate and check the scope

Tab moves to a list or link and Enter opens it. Each list remembers its
own filter during the page session. With `zzz` in the filter, Tab reaches
**Clear** and Enter restores the list.

Why does `she` find only `arius-before` in **Transcriptions**?
The letters occur in “established” in the editorial gloss. On the
`arius-ages` card, the heading “Editorial gloss” ends in *s* and
the gloss begins with “He”. A match cannot cross that
boundary. Headings, paragraphs, quotations and list items are separate
searchable blocks. The filter includes notes, link text and the contents
of closed disclosures, so a match can come from outside the transcription.
It shows all matching cards and ignores case, combining marks and the
distinction between final and medial sigma.

Back and Forward navigate entries and lists. A fragment bookmark opens
an item independently of filters. Keys are case-sensitive. An unknown
fragment shows a warning and leaves all four lists available.

### Bookmark a judgment

`collection.html#case-07-line-11` focuses B’s **OPEN** question.
Tab reaches `count(personalwills,one)` and Enter opens the claim.
Its **07-wills · line 14** link returns to the **SUPPORTED** turn
after B adds 2014 at line 13. Back returns to the claim and Forward
to the turn. The case heading has its own link, `collection.html#case-07`.

Line numbers count from 1 in the [original transcript](../../sources/07-wills/dialogue.txt),
including comments and blank lines. Each displayed nonblank line has one
destination, shared by any judgments on that move. Blank or unknown lines
show the unknown-link warning. After edits that renumber lines, check the
move before reusing a bookmark.

### What the lists cover

* **Cases** (`#cases`) shows definitions separately from all selections
  during replay, including temporary and supplementary ones. See
  `#case-09` for reuse of 381. A selection list does not imply simultaneous
  acceptance. In `#case-10` only hypothetical commitments supply premises.
  The pooled question combines voices for one turn. Comparing document
  entries keeps their premises separate.
* **Documents** (`#documents`) includes `#document-681` without a
  transcription. Absence of a transcription says nothing about derivability.
* **Transcriptions** (`#transcriptions`) links only the exact grants
  selected by each catalog record. The registry may supply others.
* **Claims** (`#claims`) indexes signed grants, consequences of individual
  documents and replayed judgment questions. This excludes unused
  combinations of terms. A document appears under inferences only when
  the claim is absent from its direct grants. The interpreter retains
  one proof per sign. A judgment before commitment precedes the addition
  of that hypothetical claim. OPEN concerns only that turn's fragment.
  Denial differs from a constructive proof of impossibility.

The page uses [Python replay](../../casaubon/dialogue.py). Forward closure
and backward certificates use the same premises and rules. [Agda](../../agda/README.md)
checks emitted contexts. The HTML, mapping choices and historical attributions
receive no such verification. The tours add no transcript turns or Agda
certificates.
