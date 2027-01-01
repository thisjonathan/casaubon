# Browse the historical collection offline

How could Arius place the Son before the ages and still say “he was not”?
A search for *οὐκ ἦν* in **Transcriptions** finds the words in both
[Arius’s letter and the Nicene anathema](../studies/01-nicaea.md).
It misses the earlier passage in the letter that makes the claim puzzling.

Starting with the letter brings that passage into view. Under **Documents**
in `collection.html`, the card for **Arius to Eusebius, preserved by
Theodoret** (`#document-Arius`) lists both excerpts under **Transcriptions**.
In §3 (`arius-ages`), the editor’s gloss reads “He came to be before
times and before ages.” If the Son’s beginning itself preceded the ages,
Arius could still say in §4 (`arius-before`) that the Son did not exist
before that beginning.

When the bishops at Nicaea repeat “he was not”, do they speak of
the ages or of the Son’s own beginning?

## Follow a phrase to a question

The Nicene quotation goes straight from begetting to “he was not”.
In [arius-before](../../sources/catalog.json#L18), §4, opening clause,
begetting comes first in a list of alternatives. The editor singles
it out for comparison and takes Arius to be speaking for himself here.
On that reading, Arius affirms that the Son did not exist before he
was begotten.

The [local mapping](../../sources/01-nicaea/case.json) records this
claim as a starting point, or *grant*, for `Arius`. It appears under
**Mapped direct grants** as `priorabsence(word)`. Here `word` names
the Son, and the claim of absence already includes the force of “not”.

The grant opens a claim card with the question
`Reader ? priorabsence(word)`. Under **Dialogue judgments**, the reader
who accepts the letter gets `SUPPORTED` on line 8 of case 01. On line 9
the defender of the creed gets `OPPOSED` for the very same question.

On the same card, **Other sign** leads to the denial, `!priorabsence(word)`.
The denial’s card lists [nicaea-before](../../sources/catalog.json#L65)
under **Explicit transcription mappings**. Read alone, this second
reported proposition sounds like agreement. The [case notes](../../sources/01-nicaea/README.md)
restore the frame omitted from the excerpt. In *Closing anathemas §2*
the bishops quote the claim about absence before begetting to condemn
it. That is why `325` carries the denial.

The separate **reader** at `desk.html#arius-before,nicaea-before`
puts the Greek side by side and shows the two grants under
**Opposite signs**. It compares only the grants linked to those excerpts.

What if we want to know whether the two witnesses agree on who begot
the Son? Neither excerpt names the begetter. Back on the letter’s
document card, `begotten(word,father)` under **Direct signed grants**
leads to a claim card that lists both `Arius` and `325`. The editor
takes both works to say that the Father begot the Son. To check that
reading we would need more of each work than the two excerpts give us.

The catalog cites [Urkunde 1](https://www.fourthcentury.com/urkunde-1/)
and [Urkunde 24](https://www.fourthcentury.com/urkunde-24/).
No external edition was consulted.

## When does “one will” gain support?

On a document card, **Selected in** leads to each case that uses the
work. To understand a particular reply we also need to know which
documents the speaker had accepted by then. In the [wills dialogue](../studies/07-wills.md),
**Selected during replay** lists Constantinople III (`681`) and the
Cairo agreement (`2014`). Yet A and B initially share only `681` so
they can try different meanings of “one will” against the same evidence.

Until A chooses a meaning, the question is `AMBIGUOUS`. A counts natural
wills and gets `OPPOSED` because the [Exposition](../../sources/07-wills/case.json#L16-L21)
counts two. That count leaves B’s question about the will of the acting
subject `OPEN`. Only when B adds `2014` does the answer become `SUPPORTED`.
The [Cairo agreement, §8](../../sources/07-wills/case.json#L34-L38)
grants `count(personalwills,one)` directly. For `681` the collection
has no transcription, so the [source notes](../../sources/07-wills/README.md)
and mapping supply the evidence for the council’s count.

The collection shows B’s [two turns](#bookmark-a-judgment) in context.
To compare all four occurrences of **one will** together, we can turn
to **Questions** in the offline source index (`reference.md`). Both of
B’s rows link to the same reading on line 10. What changes is the
evidence listed under **Active documents**, from `681` alone on line 11
to both `681` and `2014` on line 14.

By contrast, **Selected during replay** in the collection records each
document once, when a shared `use` or a speaker’s `uses` first selects
it. Replacement or `pop` can withdraw it without erasing that history.
Each line links to its own judgments.
A commitment can thus show both the prior verdict and a clash that
arose only afterwards. The builder reads judgments as they arrive
without copying every speaker after each line. The interpreter saves
the current scope at `push` for `pop` to restore.

## What does agreement establish?

Two documents in the [procession study](../studies/13-procession.md)
agree that the Holy Spirit proceeds from the Son. On the Quicumque
card, `proceeds(spirit,word)` appears under **Direct signed grants**
because the editor reads [a Patre et Filio](../../sources/catalog.json#L222)
as applying “from” to each name. That leaves the number of principles open.

[Augustine’s *unum principium*](../../sources/catalog.json#L239) counts
one principle. On the `Augustine5` card, **Inferences from this document
alone** shows where the Son enters. The [editorial reading](../../sources/13-procession/README.md)
takes the preceding argument at V.14.15 to identify Father and Son
together as the Spirit’s origin. From `jointorigin(spirit,father,word)`
the rule `jointson` yields the creed’s answer. Restrict the passage
to the count alone and the inference loses its premise.

## Build and check the collection

Run from the checkout root with Python 3.10 or later and the standard
library. Choose a new filename for each build.

```sh
python3.12 -B -m casaubon.collection --output collection.html
python3.12 -B -m unittest tests.test_collection
```

Open `collection.html` offline in a modern browser with JavaScript
enabled. No server is needed. Edition addresses are copyable text.
Rebuild after source changes. After `from casaubon.collection import render`,
`render()` returns the same HTML as a Unicode string.

The builder needs permission to create a temporary directory beside
the output. It checks for a complete write and successful close before
creating the final name with a hard link. This requires filesystem
support and protects any file another writer creates there first.

Write or close errors report the requested path and cause. For a partial
write, `incomplete collection` gives the character count. The builder
removes temporary files and exits with status 2. After fixing the cause,
retry with the same name if still free. Abrupt interruption can leave
temporary files behind.

The page shows recorded judgments and single-document deductions.
Ask new questions in the interpreter. The first two commands check
the disputed claim separately against the letter and the creed.

```sh
python3.12 -B -m casaubon source Arius 'priorabsence(word)'  # SUPPORTED
python3.12 -B -m casaubon source 325 'priorabsence(word)'    # OPPOSED
python3.12 -B -m casaubon source 325 '!created(word)'
python3.12 -B -m casaubon run 07
```

The third command asks about a denial. In **Transcriptions**, both
`ομοουσιον` and `ὁμοούσιον` find `collection.html#transcription-nicaea-son`.
The [Greek clause](../../sources/catalog.json#L33) includes *οὐ ποιηθέντα*,
“not made.” Reading making as creation gives `!created(word)`.
Follow `#claim-!created(word)` for `Reader ? !created(word)` or **325**
for `#document-325`. There *Profession §1* is the registry locator for
the edition’s *Profession, clause on the Son*. The [Latin rendering, nicaea-latin](../../sources/catalog.json#L49)
shares this mapping and adds no independent premises.

## Follow and print a reading tour

Each path in **Reading tours** (`collection.html#tours`) puts one
question to successive documents. Each answer uses all the grants mapped
to that document alone, without speaker commitments or pooling. `OPEN`
means neither sign follows from that fragment under the rules.

On a fresh page, press Tab five times and Enter to bring **Reading tours**
into view and focus its heading. Tab again to reach **Person**.

| Start | Question | What changes along the path |
| --- | --- | --- |
| `collection.html#tour-person` | `suffered(word,human)` | [Nestorius](../../sources/catalog.json#L111) denies suffering in divinity, leaving this question open. [Cyril12](../../sources/catalog.json#L126) grants human suffering directly. [Leo28](../../sources/catalog.json#L142) reaches it through crucifixion in the [Ephesus study](../studies/04-ephesus.md). |
| `collection.html#tour-nature` | `count(natures,two)` | [Vincent14](../../sources/catalog.json#L286) grants union without fixing a number. The [Definition under 451](../../sources/catalog.json#L157) supplies the count in the [Chalcedon study](../studies/05-chalcedon.md). |
| `collection.html#tour-procession` | `proceeds(spirit,word)` | [John1526](../../sources/catalog.json#L207) names the Father and leaves the Son’s participation open. Quicumque and Augustine5 [agree on different grounds](#what-does-agreement-establish). |

Leo’s route from crucifixion to suffering is also available to Cyril,
even though his card lists suffering as a direct grant. The [person](../../sources/04-ephesus/README.md)
and [nature](../../sources/05-chalcedon/README.md) notes explain the
mappings. On the procession tour these commands check the creed’s grant
and the inference at `collection.html#stop-augustine-principle`.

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

The eight stops use catalog IDs, so reordering entries preserves
bookmarks. If `leo-cross` loses its document mapping,
`collection.html#stop-leo-cross` keeps the work link, excerpt and locator
but reads **Unavailable · no document mapping.** If the transcription
itself disappears, the stop omits the work link and reads
**Unavailable · transcription missing.** Neither case gives a document
link or verdict.

## Navigate and check the scope

Tab moves to a list or link and Enter opens it. Each list remembers its
own filter during the page session. With `zzz` in the filter, Tab reaches
**Clear** and Enter restores the list.

In **Transcriptions**, `she` finds only `arius-before`, in “established”
in the editorial gloss. On `arius-ages`, the final *s* of “Editorial gloss”
and the opening “He” belong to separate blocks. Matches stay within
headings, paragraphs, quotations or list items. The filter searches
notes, links and closed disclosures too. It shows every match, ignoring
case, combining marks and the distinction between final and medial sigma.

Back and Forward navigate entries and lists. Bookmarks bypass filters.
Keys are case-sensitive. Unknown fragments leave all four lists available
and show a warning.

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

* **Cases** (`#cases`) separates definitions from selections, including
  temporary and supplementary ones. Case `#case-09` reuses 381. In
  `#case-10` only hypothetical commitments supply premises. Pooling
  combines voices for one question. Comparing document cards keeps
  their premises separate.
* **Documents** (`#documents`) includes `#document-681`. A missing
  transcription says nothing about what follows from the document.
* **Transcriptions** (`#transcriptions`) links only the grants selected
  for each excerpt. The registry may supply others.
* **Claims** (`#claims`) covers signed grants, single-document consequences
  and replayed judgment questions, excluding unused combinations of terms.
  A document appears under inferences only if it lacks the direct grant.
  The interpreter keeps one proof per sign. A verdict before commitment
  excludes the proposed addition. `OPEN` concerns only that turn’s evidence
  and rules. A denial differs from a constructive proof that the affirmation
  cannot be derived.

The page uses [Python replay](../../casaubon/dialogue.py). Forward closure
and backward certificates use the same premises and rules. [Agda](../../agda/README.md)
checks emitted contexts. The HTML, mapping choices and historical attributions
receive no such verification. The tours add no transcript turns or Agda
certificates.
