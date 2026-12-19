# Browse the historical collection offline

From the checkout root, choose a new filename and run

```sh
python3.12 -B -m casaubon.collection --output collection.html
python3.12 -B -m unittest tests.test_collection
```

Open the file in a modern browser with JavaScript enabled. Python 3.10 or
later and the standard library suffice to build it. No server or connection
is needed. Edition addresses are copyable text. Regenerate after source
changes. The command refuses to replace files. For an in-memory copy use
`from casaubon.collection import render` and call `render()` to get the
same HTML as a Unicode string.

## Follow a phrase to a question

1. Choose **Transcriptions**. Filter for `ομοουσιον` or `ὁμοούσιον`.
   Open [nicaea-son](../../sources/catalog.json) at
   `collection.html#transcription-nicaea-son`. Compare the Greek clause,
   editorial gloss and reading with the mapped grants.
2. Follow `!created(word)` to `#claim-!created(word)`. The question
   `Reader ? !created(word)` asks about a signed denial. Follow **325**
   to `#document-325` and compare the registry locator *Profession §1*
   with the edition locator *Profession, clause on the Son*. Follow
   `nicaea-latin` for the rendering. Both texts share one mapping.
3. To try the question with the existing interpreter, run
   `python3.12 -B -m casaubon source 325 '!created(word)'`.
   The page itself shows recorded judgments and single-document deductions.
   It cannot evaluate a new session.

The [local mapping](../../sources/01-nicaea/case.json) takes making as
creation. The [catalog](../../sources/catalog.json) identifies the
[Greek edition](https://www.fourthcentury.com/urkunde-24/) as Urkunde 24.
A different interpretive choice appears in `nicaea-before`, *Closing
anathemas, second reported proposition*. Read in isolation, the quoted
words could suggest `priorabsence(word)`, as in `arius-before` (Arius,
[Urkunde 1](https://www.fourthcentury.com/urkunde-1/), §4 opening clause).
The [case guide](../../sources/01-nicaea/README.md) reads the quotation
as condemned, giving 325 the opposite sign in *Closing anathemas §2*.
Use the other-sign link to compare the grants. These are local readings.
No external editions were consulted.

## Follow and print a reading tour

Open `collection.html#tours` or choose **Reading tours**. Each path holds
one typed question fixed. Follow a work title to its original transcription
and editorial gloss, a document key to its grants and proofs, or the question
to the collection-wide claim card. Select the **#stop-…** link before leaving
a stop to bookmark it or return there with Back. Use the browser’s Print
command on the outline to print all three paths, including the stop IDs,
excerpts, locators and questions. Printing a linked card gives that card.

| Start | Question | What changes along the path |
| --- | --- | --- |
| `collection.html#tour-person` | `suffered(word,human)` | Nestorius’s denial concerns divinity. Cyril12 grants human suffering directly. Leo28 reaches it through crucifixion. |
| `collection.html#tour-nature` | `count(natures,two)` | Vincent14 grants union without fixing a number. The Definition under 451 supplies the count. |
| `collection.html#tour-procession` | `proceeds(spirit,word)` | John1526 leaves this open. Quicumque grants it directly. Augustine5 reaches it by `jointson`. |

Try `collection.html#stop-augustine-principle`. Compare the last two
answers independently from the checkout root.

```sh
python3.12 -B -m casaubon source Quicumque 'proceeds(spirit,word)'
python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'
python3.12 -B -m unittest tests.test_collection_tours
```

The [procession guide](../../sources/13-procession/README.md) explains
why the joint reading matters. Restricting Augustine V.14.15 to the count
alone would remove the premise for `jointson`. Compare the [person](../../sources/04-ephesus/README.md)
and [nature](../../sources/05-chalcedon/README.md) readings in their case guides.

These eight editorial stops use catalog IDs, independent of display order.
For example, `collection.html#stop-leo-cross` keeps its work link, excerpt
and locator if the transcription loses its document mapping. The answer
then reads **Unavailable · no document mapping.** If the transcription
itself is missing, the bookmark still opens the stop, which reads
**Unavailable · transcription missing.** There is no link to a missing
transcription. Neither case gives a document link or a verdict.

The four list filters do not affect the outline. Each answer uses the whole mapped document
alone, with no speaker commitments or pooling. A direct grant can also
have an alternative proof. OPEN is local to the fragment and rules.
The outline adds no transcript turns or Agda certificates.

## Navigate and check the scope

Tab to a list or link and press Enter. On a list, filter by a substring
of the entry including its notes and related links. Lookup ignores case,
combining marks and final sigma. A match can come from a cross-reference.
All matches are shown. Try `zzz`, then Tab to **Clear** and press Enter.
Filters stay with each list in this page session. Back and Forward navigate
entries and lists. Bookmark the fragment to reopen an item independently
of filters. Use the exact case of a key. An unknown fragment shows a
warning and leaves all four lists available.

### Bookmark a judgment

Open `collection.html#case-07-line-11` to focus B’s **OPEN** question.
Tab to `count(personalwills,one)` and press Enter. From the claim, follow
**07-wills · line 14** to see **SUPPORTED** for the same words after B
adds 2014 at line 13. Back returns to the claim and Forward to the turn.
Use `collection.html#case-07` for the case heading.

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
  transcription. Follow case 07 to compare the natural and personal
  readings of “one will” before and after B selects 2014. Absence of a
  transcription says nothing about derivability.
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
receive no such verification.
