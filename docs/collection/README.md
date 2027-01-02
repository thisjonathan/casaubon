# Browse the historical collection offline

How could Arius place the Son before the ages and still say “he was not”?
A search for *οὐκ ἦν* in **Transcriptions** finds the words in both
[Arius’s letter and the Nicene anathema](../studies/01-nicaea.md).
It misses what Arius says about the ages just before he uses those words.

If we start with the letter, we can read the two passages in order.
Under **Documents** in `collection.html`, the card for **Arius to
Eusebius, preserved by Theodoret** (`#document-Arius`) lists both
excerpts under **Transcriptions**.

In §3 (`arius-ages`), the editor’s gloss reads “He came to be before
times and before ages.” What precedes the ages, on this reading, is
the Son’s coming to be. In §4 (`arius-before`), the editor takes Arius to
say that the Son did not exist before he was begotten. The two claims
can stand together if the Son’s own beginning preceded the ages.

When the bishops at Nicaea repeat “he was not”, which of these two
claims do they address?

## Follow a phrase to a question

The Nicene quotation goes straight from begetting to “he was not”.
In [arius-before](../../sources/catalog.json#L18), §4, opening clause,
begetting comes first in a list of alternatives. To compare the two
passages, the editor singles out that first alternative and takes
Arius to be speaking for himself here. On that reading, Arius affirms
the very claim the bishops quote.

The [local mapping](../../sources/01-nicaea/case.json) records this
claim as a starting point, or *grant*, for `Arius`. On the transcription
card it appears under **Mapped direct grants** as `priorabsence(word)`.
Here `word` names the Son, and the claim of absence already includes
the force of “not”.

Do the bishops affirm the same claim? The grant opens a claim card with
the question `Reader ? priorabsence(word)`.
Under **Dialogue judgments**, the reader who accepts the letter gets
`SUPPORTED` on line 8 of case 01. On line 9 the defender of the creed
gets `OPPOSED` for the very same question.

On the same card, **Other sign** leads to the denial, `!priorabsence(word)`.
The denial’s card lists [nicaea-before](../../sources/catalog.json#L65)
under **Explicit transcription mappings**. Read alone, this second
reported proposition sounds like agreement. The [case notes](../../sources/01-nicaea/README.md)
restore the frame omitted from the excerpt. In *Closing anathemas §2*
the bishops quote the claim about absence before begetting to condemn
it. That is why `325`, the Nicene creed, carries the denial.

To compare the wording side by side, we can turn to the separate
**reader** at `desk.html#arius-before,nicaea-before`. It shows the Greek
passages and lists the two grants under **Opposite signs**. The reader
compares only the grants linked to those excerpts.

Do the two witnesses agree on who begot the Son? Neither excerpt names
the begetter. Back on the letter’s document card, `begotten(word,father)`
under **Direct signed grants** leads to a claim card that lists both
`Arius` and `325`. The editor takes both works to say that the Father
begot the Son. To check that reading we would need more of each work
than the two excerpts give us.

The catalog cites [Urkunde 1](https://www.fourthcentury.com/urkunde-1/)
and [Urkunde 24](https://www.fourthcentury.com/urkunde-24/).
No external edition was consulted.

## When does “one will” gain support?

On a document card, **Selected in** leads to each case that uses the
work. From the Cairo agreement (`2014`), for instance, we can follow
the [wills dialogue](../studies/07-wills.md) between A and B. Cairo attributes
one personal will to Christ. If the case lists Cairo under **Selected
during replay**, why does B’s first question about one personal will
remain open?

The list covers the whole exchange. At first A and B share only
Constantinople III (`681`) so they can try different meanings of
“one will” against the same evidence. Until A chooses a meaning,
the question is `AMBIGUOUS`. A counts natural wills and gets `OPPOSED`
because the council’s [Exposition](../../sources/07-wills/case.json#L16-L21)
counts two. For `681` the collection has no transcription, so the
[source notes](../../sources/07-wills/README.md) and mapping supply
the evidence for the council’s count.

B asks about the will of the person who acts. Counting two natural
wills neither establishes nor rules out one personal will. With `681`
alone, B’s question remains `OPEN`. The collection shows the move
between B’s [two turns](#bookmark-a-judgment). On line 13 B adds
`2014` without changing A’s evidence. The [Cairo agreement, §8](../../sources/07-wills/case.json#L34-L38)
grants `count(personalwills,one)` directly, so B now gets `SUPPORTED`.

To compare all four occurrences of **one will** together, we can turn
to **Questions** in the offline source index (`reference.md`). Both of
B’s rows link to the same choice of reading on line 10. What changes
is the evidence listed under **Active documents**, from `681` alone on
line 11 to both `681` and `2014` on line 14.

A document can also drop out of use. In the collection, **Selected
during replay** records each document once, when a shared `use` or a
speaker’s `uses` first selects it. Neither replacing the selection nor
withdrawing it at the end of a supposition erases that history. The
interpreter saves the current scope at `push` for `pop` to restore.

Each transcript line links to its own judgments. A commitment can
show both the prior verdict and a clash that arose only afterwards.
The builder reads judgments as they arrive without copying every
speaker after each line.

## What does agreement establish?

In the [procession study](../studies/13-procession.md), the Latin creed
known as the Quicumque and Augustine’s *De Trinitate* agree that the
Holy Spirit proceeds from the Son. Do they give the same grounds for
saying so?

On the Quicumque card, `proceeds(spirit,word)` appears under **Direct
signed grants**. The editor reads [a Patre et Filio](../../sources/catalog.json#L222)
as applying “from” to each name. That tells us from whom the Spirit
proceeds but leaves open how many principles of procession to count.

[Augustine’s *unum principium*](../../sources/catalog.json#L239) counts
one principle. The phrase alone leaves that principle unnamed.
The [editorial reading](../../sources/13-procession/README.md) takes
the preceding argument at V.14.15 to identify Father and Son together
as the Spirit’s origin. On the `Augustine5` card, **Inferences from
this document alone** shows how the rule `jointson` yields the creed’s
answer from `jointorigin(spirit,father,word)`. If we kept only
Augustine’s count, the inference would lose its premise.

## Build and check the collection

The first command builds the offline page from the local sources.
The second checks the collection, including the links between cards
and the judgments on individual turns. Run both from the checkout root
with Python 3.10 or later and the standard library. Choose a new
filename for each build.

```sh
python3.12 -B -m casaubon.collection --output collection.html
python3.12 -B -m unittest tests.test_collection
```

Open `collection.html` offline in a modern browser with JavaScript
enabled. No server is needed. Edition addresses are copyable text.
Rebuild after source changes. To get the same HTML as a Unicode string
in Python, use `from casaubon.collection import render`, then call `render()`.

The builder needs permission to create a temporary directory beside
the output. It checks for a complete write and successful close before
creating the final name with a hard link. The filesystem must support
hard links. If another writer takes the name first, their file stays intact.

On a write or close error, the builder reports the requested path and
cause, removes temporary files, and exits with status 2. For a partial
write, `incomplete collection` gives the character count. After fixing
the cause, retry with the same name if still free. Abrupt interruption
can leave temporary files behind.

The page shows recorded judgments and deductions from individual
documents. To ask a question of your own, use the interpreter. The
first two commands below check separately whether the letter and the
creed support the claim that the Son did not exist before he was
begotten. The third asks whether the creed denies that the Son was
created. The last replays case 07 so you can see when B adds Cairo.

```sh
python3.12 -B -m casaubon source Arius 'priorabsence(word)'  # SUPPORTED
python3.12 -B -m casaubon source 325 'priorabsence(word)'    # OPPOSED
python3.12 -B -m casaubon source 325 '!created(word)'
python3.12 -B -m casaubon run 07
```

Where does the denial in the third command come from? In **Transcriptions**,
both `ομοουσιον` and `ὁμοούσιον` find `collection.html#transcription-nicaea-son`.
The [Greek clause](../../sources/catalog.json#L33) includes *οὐ ποιηθέντα*,
“not made.” Reading making as creation gives `!created(word)`.

Follow `#claim-!created(word)` for `Reader ? !created(word)` or **325**
for `#document-325`. On the document card, *Profession §1* is the
registry locator for the edition’s *Profession, clause on the Son*.
The [Latin rendering, nicaea-latin](../../sources/catalog.json#L49)
shares this mapping and adds no independent premises.

## Follow and print a reading tour

When two works give the same answer, can we follow the same argument
in both? Each path in **Reading tours** (`collection.html#tours`)
puts one question to successive documents. Each answer uses all the
grants mapped to that document alone, without speaker commitments or
pooling. `OPEN` means neither sign follows from that fragment under
the rules.

On a fresh page, press Tab five times and Enter to bring **Reading tours**
into view and focus its heading. Tab again to reach **Person**.

| Start | Question | What changes along the path |
| --- | --- | --- |
| `collection.html#tour-person` | `suffered(word,human)` | [Nestorius](../../sources/catalog.json#L111) denies suffering in divinity, leaving this question open. [Cyril12](../../sources/catalog.json#L126) grants human suffering directly. [Leo28](../../sources/catalog.json#L142) reaches it through crucifixion in the [Ephesus study](../studies/04-ephesus.md). |
| `collection.html#tour-nature` | `count(natures,two)` | [Vincent14](../../sources/catalog.json#L286) grants union without fixing a number. The [Definition under 451](../../sources/catalog.json#L157) supplies the count in the [Chalcedon study](../studies/05-chalcedon.md). |
| `collection.html#tour-procession` | `proceeds(spirit,word)` | [John1526](../../sources/catalog.json#L207) names the Father and leaves the Son’s participation open. Quicumque and Augustine5 [agree on different grounds](#what-does-agreement-establish). |

The first tour gives us a reason to look beyond the proof on a card.
Cyril’s card lists suffering as a direct grant, but Cyril also affirms
that the Word was crucified in the flesh. We can infer suffering from
crucifixion in both Cyril and Leo. The [person](../../sources/04-ephesus/README.md)
and [nature](../../sources/05-chalcedon/README.md) notes explain the
mappings for the first two tours.

For the procession tour, the first two commands compare the creed’s
direct grant with the inference at `collection.html#stop-augustine-principle`.
The last checks the tours, including what happens when a stop loses
its source.

```sh
python3.12 -B -m casaubon source Quicumque 'proceeds(spirit,word)'
python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'
python3.12 -B -m unittest tests.test_collection_tours
```

At each stop, the work title opens the transcription and editorial
gloss, the document key opens its grants and proofs, and the question
opens the claim card. Before following a link, select **#stop-…** to
bookmark the stop so Back can return there.

The four list filters leave the outline unchanged. The browser’s Print
command on the outline prints all three paths with stop IDs, excerpts,
locators, and questions. Printing a linked card gives just that card.

The eight stops use catalog IDs, so reordering entries preserves
bookmarks. If `leo-cross` loses its document mapping,
`collection.html#stop-leo-cross` keeps the work link, excerpt, and locator
but reads **Unavailable · no document mapping.** If the transcription
itself disappears, the stop omits the work link and reads
**Unavailable · transcription missing.** Neither case gives a document
link or verdict.

## Navigate and check the scope

Tab moves to a list or link and Enter opens it. Each list remembers its
own filter during the page session. With `zzz` in the filter, Tab reaches
**Clear** and Enter restores the list.

What does a match in **Transcriptions** tell us about the original
wording? A search for `she` finds only `arius-before`. The letters occur
in “established” in the editorial gloss. The filter also searches notes,
links, and closed disclosures. It shows every match, ignoring case,
combining marks, and the distinction between final and medial sigma.

Matches stay within headings, paragraphs, quotations, or list items.
That explains why `she` misses `arius-ages`. The final *s* of “Editorial gloss”
and the opening “He” of the gloss itself belong to separate blocks.

Back and Forward navigate entries and lists. Bookmarks bypass filters.
Keys are case-sensitive. Unknown fragments leave all four lists available
and show a warning.

### Bookmark a judgment

To cite B’s answer before Cairo enters the discussion, open
`collection.html#case-07-line-11`. It focuses B’s **OPEN** question.
Tab reaches `count(personalwills,one)` and Enter opens the claim.
Its **07-wills · line 14** link leads to the **SUPPORTED** turn
after B adds `2014` on line 13. Back returns to the claim and Forward
to the turn. The case heading has its own link, `collection.html#case-07`.

Line numbers count from 1 in the [original transcript](../../sources/07-wills/dialogue.txt),
including comments and blank lines. Each displayed nonblank line has one
destination, shared by any judgments on that move. Blank or unknown lines
show the unknown-link warning. After edits that renumber lines, check the
move before reusing a bookmark.

### What the lists cover

What can we conclude if a search comes up empty? Each list covers a
different part of the evidence.

* **Cases** (`#cases`) distinguishes the documents a case defines from
  those its speakers select, including temporary and supplementary
  selections. Case `#case-09` reuses `381`. In `#case-10` only hypothetical
  commitments supply premises. Pooling combines the speakers’ premises
  for one question. Comparing document cards keeps the premises of
  each work separate.
* **Documents** (`#documents`) includes `#document-681` even though the
  catalog has no transcription for it. The absence of a transcription
  says nothing about what follows from the mapped passages.
* **Transcriptions** (`#transcriptions`) links only the grants selected
  for each excerpt. The registry may supply others for the same work.
* **Claims** (`#claims`) covers signed grants, single-document consequences,
  and questions judged during replay. It excludes unused combinations
  of terms. A document appears under inferences only if it lacks the
  direct grant. The interpreter keeps one proof per sign.

For a dialogue judgment, the relevant evidence is what the speakers
could use on that turn. A verdict before commitment excludes the proposed
addition. `OPEN` means that neither sign follows from that evidence under
the rules. A denial is a claim in its own right. A constructive proof
that the affirmation cannot be derived is a separate matter.

The page uses [Python replay](../../casaubon/dialogue.py). Forward closure
and backward certificates use the same premises and rules. [Agda](../../agda/README.md)
checks the proofs against the emitted contexts. That check does not
cover the HTML, mapping choices, or historical attributions. The tours
add no transcript turns or Agda certificates.
