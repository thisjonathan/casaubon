# The conciliar dialogues

What does B concede by reading “one will” as the will of the acting
subject? In the [wills dialogue](../studies/07-wills.md), B fixes the
question but leaves the answer open. The evidence for one personal will
comes with a second document. In the [dialogue on the Marian title](../studies/10-premises.md),
the speakers supply the evidence themselves. Their proof depends on a
premise they accept only for the duration of a supposition.

[Runnable sessions](#a-first-session) · [Commands](#commands) ·
[Judgments](#what-the-results-mean) · [Documents](#choosing-the-documents) ·
[Proofs](#produce-and-verify-proofs)

## What does “one” count?

A and B deliberately share a **source**, Constantinople III (`681`), so
that the evidence stays fixed while their readings differ. In the
[local account](../../sources/07-wills/README.md) of the *Exposition of faith*,
the human will follows the divine. Agreement here presupposes two wills.
The [editorial mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21)
grants both `concord` and `count(naturalwills,two)`.

A **reading** selects a formula for a speaker’s future uses of a phrase.
Before A chooses, “one will” gives the diagnostic `AMBIGUOUS`. A’s natural
reading asks about `count(naturalwills,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101)
derives its denial from two, so the answer is `OPPOSED`. B’s personal
reading asks about `count(personalwills,one)`. The answer is `OPEN`
because neither sign follows in this fragment.

Could the unity of the acting subject itself imply one personal will?
Then the [passage following the five synods](../../sources/07-wills/case.json#L8-L15)
would already settle B’s question through `count(subjects,one)`. The rules
keep those counts separate. B retains the personal reading and adds the
Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision
(`2014`). The mapping of [§8, p. 5](../../sources/07-wills/case.json#L34-L39)
grants one personal will directly. B now gets `SUPPORTED`. A still has
only the council.

“One will” is an English [dialogue phrase](../../casaubon/dialogue.py#L39-L57).
For these two documents the local evidence consists of summaries and
mappings. The catalog supplies neither a transcription nor a translation.
No external edition was consulted.

## Who supplies the missing premise?

[Case 10](../../sources/10-premises/README.md) distributes an argument
from the [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15)
(`431`, union and birth) between two hypothetical speakers. Neither adopts
a document. A report (`~`) would merely mention a claim. A **commitment**
(`+` or `-`) adds a signed premise to the speaker’s account.

A affirms that Mary bore the child in his humanity. B affirms the Word’s
divinity. Even together they lack a reason to identify the child with
the Word. After `push`, B grants that identity. In the pool, the
[rule `birth`](../../casaubon/corpus.py#L68-L69) now gives
`born(word,mary,human)`. The [rule `title`](../../casaubon/corpus.py#L76-L77)
combines this with B’s divinity premise to yield `theotokos(mary)`.
Each speaker alone still gets `OPEN`. Pooling joins their premises for
one question without transferring either speaker’s claims to the other.

A then denies the title. The pool retains the proof and gains a denial
(`BOTH`). At `pop` the speakers recover the documents, readings and
commitments they had at `push`. B’s identification and A’s denial both
disappear. A’s claim about birth and B’s about divinity survive. The
pooled title returns to `OPEN`. The earlier judgments remain on record.

## A first session

All commands start in the [repository root](../../README.md) with Python
3.10 or newer. Only proof verification requires Agda. Start a fresh
`python3 dialogue.py` for each block, with no documents, readings or
commitments. Enter the lines or save them for `python3 dialogue.py my-dialogue.txt`.
Input is a controlled language. Lines beginning with `#` are comments.

### Two readings of “one will”

This reduction of [case 07](../../sources/07-wills/dialogue.txt) retains
the four responses above and the final pooled question.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
A&B ? count(naturalwills,two)
```

The last answer is `SUPPORTED`. Both mappings grant two natural wills.

### A temporary identity premise

This reduction of [case 10](../../sources/10-premises/dialogue.txt) keeps
all four pooled questions about the title. Each commitment displays the
status of the signed claim **before** adding it.

```text
A + born(child,mary,human)
B + god(word)
A&B ? theotokos(mary)        # OPEN
push
B + sameperson(child,word)
A&B ? theotokos(mary)        # SUPPORTED
A - theotokos(mary)
A&B ? theotokos(mary)        # BOTH
pop
A&B ? theotokos(mary)        # OPEN
```

**Counterfactual with the same premises.** If `B + sameperson(child,word)`
moves immediately before `push`, only A’s denial is discharged. The first
three answers stay the same. The last becomes `SUPPORTED` because B
keeps the identity needed for `birth`.

**Counterfactual with a shared source.** With `use 681` before the block
as printed, the four pooled answers are `SUPPORTED`, `SUPPORTED`, `BOTH`
and `SUPPORTED`. The [first passage of the Exposition](../../sources/07-wills/case.json#L8-L15)
already grants both divinity and the title. Even A alone can prove the
title, so A’s denial creates a local clash. Discharge removes the denial
and the identity but leaves the shared grant intact.

### Reproduction and reference

The first two commands replay the complete sessions. The
[source directory](../../sources/README.md) records the historical examples
and their interpretations. The [vocabulary and rules](../../casaubon/corpus.py)
specify which inferences are available to everyone.

```sh
python3 -m casaubon run 07
python3 -m casaubon run 10
python3 -m casaubon run 04
python3 -m casaubon run 11
python3 dialogue.py --common 431 Nestorius
python3 dialogue.py --sources
python3 dialogue.py --language
python3 dialogue.py --rules
```

## Commands

| Input | Effect |
| --- | --- |
| `use 325 381` | Replace the shared document list. Personal claims and individual source lists survive. |
| `use seven` | Select the seven council extracts. |
| `use none` | Clear shared documents. A new file begins with an empty session. |
| `A uses 431` | Replace A's supplementary list. `A uses none` clears it. |
| `A read will natural` | Resolve this sense for future utterances by A. Previous claims keep their meaning. |
| `A ? P` | Ask for proofs of P and its opposite from A's perspective. |
| `A + P` | Check P against prior commitments and then add it, even when opposed. |
| `A - P` | Check and add the opposite of P. |
| `A ~ P` | Mention a claim without adding it. |
| `A by title` | Check the named rule and show the required premises or the derivation. |
| `A&B ? P` | Pool the sources and assumptions of the declared voices for one query. Use an explicit formula. |
| `push` and `pop` | Open and discharge a supposition, restoring all sources, voices, commitments and readings. Nesting is allowed. |

Use short alphanumeric speaker names beginning with a letter. Document codes are case sensitive. The only permitted English phrases are the ones printed by `--language`. A bare formula such as `!suffered(word,divine)` is a **denial**. `A - !fusion` commits A to fusion. A failed or ambiguous reading adds no claim. A conflicting assertion adds a local commitment and displays any new clashes. Existing commitments do not disappear when a speaker changes source lists.

### Rejected commands and displayed answers

When `Session.turn` raises `ValueError`, only the line number advances. Shared
documents, speakers, readings, commitments, saved suppositions and judgment
samples stay unchanged. The interactive prompt lets you continue after an
error. A transcript file stops at the first error and reports its line.

For example, try these lines at the prompt in a fresh session.

```text
A ~ fusion
B uses missing
A&B ? fusion
```

The report declares A without committing A to anything. The unknown source
leaves B undeclared, so the pooled question is rejected. An unknown reading
or rule would have the same effect on B's first turn.

Now enter `B ? one will`. The displayed `AMBIGUOUS` answer declares B, so
repeating `A&B ? fusion` yields `OPEN` in this empty context. A single speaker's
`ILL-TYPED` answer or a known rule's `BLOCKED` answer also declares the speaker.
None of these three answers adds a premise or a judgment sample. A pooled
question requires an explicit, well-typed formula and already declared speakers.

## What the results mean

| Judgment | Derivation of the query | Derivation of its opposite |
| --- | --- | --- |
| supported | yes | no |
| opposed | no | yes |
| open | no | no |
| both | yes | yes |

There are also diagnostics before a judgment, including ambiguous phrases, incorrect argument types and a particular rule whose premises are unavailable. A blocked rule does not imply that its conclusion lacks another proof. The interactive engine stores one derivation per sign. The distinction between knowing a denial and failing to derive a claim is essential throughout.

A **person** term is a syntactic name. The `child` names the one Mary bore. `word` names the Son. Two syntactic names need not denote distinct persons. `sameperson(child,word)` authorizes two specified substitutions in the fragment. `sameessence` does not authorize those substitutions. The interpreter has no implicit general equality solver. `mind(word)` refers to the human mind of the incarnate Word. The nature in `born`, `suffered`, and `crucified` gives the respect of predication.

Counts of `essences` and `hypostases` concern the Trinity. `subjects`, `natures`, `naturalwills`, `personalwills` and `operations` concern the incarnation. `principles` concerns the Spirit's procession. The finite vocabulary admits counts from one to three. The form `count(axis,n)` is exact, so it excludes alternative counts on that axis. An explicit denial of one value need not fix the other values. `united` is a deliberately weak reading of the one-nature expression. It follows from union together with denial of fusion and division. `icon` denotes a representative image of Christ. `honourreaches` expresses where veneration is directed. It makes no claim that someone actually performed a ritual.

### Choosing the documents

The seven codes are 325, 381, 431, 451, 553, 681 and 787. The last two stand for Constantinople III (680–681) and Nicaea II. The code 431 selects the received second letter of Cyril. The word `Nestorius` selects his reply. The latter's silence in this fragment about a two-person thesis cannot by itself settle historical attribution. `Arius` represents portions of his letter to Eusebius. Codes 362 and 382 select other fourth-century synodal witnesses. Code 1439 selects a clause of Florence. Codes 1994 and 2014 select modern agreements. `Gregory101` selects Gregory of Nazianzus on the human mind, the passion and the Marian title. Each is a separate fragment and there is no hidden chronological inheritance. The rules are explicit interpretations. A closed table from the first study is never silently applied to an open documentary question.

`--common` intersects the signed atomic consequences of each specified source **after** taking each closure separately. This is a small comparison language. A pooled question allows a proof to draw on premises from multiple people. [Case 10](../../sources/10-premises/README.md) and the hand-written module [Conversation.agda](../../agda/Conversation.agda) exhibit a strict difference.

The [relational product and core](../patterns/README.md) address a different
question. Which finite existential conjunctions have witnesses in every
input? For a fixed signature the core preserves their existence. Two
homomorphisms from a pattern into the respective factors determine a
unique map into the product, pointwise. Passing to the core can merge
distinct assignments.

## Identify a missing premise

```sh
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
```

The first query traces a proof through `birth` and `title`. The second reports `OPEN` and lists the premise `born(word,mary,human)` missing from `title`. The checker can show a blocked rule even when its missing premise could itself be the conclusion of another rule.

**Hypothetical trial in a fresh session**

```text
N uses Nestorius
N by birth
N by title
push
N + born(word,mary,human)
N by title
pop
N ? theotokos(mary)
```

Adding the birth suffices in this context. It need not be the only way to supply a proof. On `pop`, N loses the assumption and keeps `Nestorius`. The title is `OPEN` again.

## Produce and verify proofs

```sh
python3 -m casaubon run 07 --emit agda/MyTrial.agda
(cd agda && agda --no-libraries MyTrial.agda)
```

Use a fresh module name beginning with an uppercase letter. The emitter refuses to overwrite a file. For a custom transcript, substitute `python3 dialogue.py my-dialogue.txt --emit agda/MyTrial.agda`. To capture live input, use `python3 dialogue.py --emit agda/MyTrial.agda` and finish with Ctrl-D.

There are certificates for questions, judgments before a commitment, new clashes and successful rule applications. Reports, lexical commands, blocked attempts and failed elaborations produce no signed judgment. Each distinct context gets its own type of grants. The comment above each answer gives the transcript location. Answer numbers follow the original input order even when certificates share lemmas.

Forward closure and backward certificate search share the same grants and
rules. [Agda checks each verdict against its emitted context](../../agda/README.md#what-the-check-establishes).
For `OPEN`, the certificate rules out derivations of either sign. This
constructive negation of derivability differs from a speaker’s signed
denial. The check leaves historical interpretation and the translation
of turns into contexts outside its scope.

The [Agda guide](../../agda/README.md) explains how Agda checks an open answer. For any change to a checked-in case, follow the [regeneration instructions](../../sources/README.md).
