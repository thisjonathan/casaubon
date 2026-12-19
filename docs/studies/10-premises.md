# Case 10 · Who can prove the title?

A can name the mother. B can identify the child with the Word and affirm
the Word’s divinity. Can either speaker call Mary *Theotokos* on those
grounds alone?

[Case 10](../../sources/10-premises/README.md) is a constructed exercise.
Its [document list](../../sources/10-premises/case.json) is empty. A and B
are hypothetical speakers. To see what the exercise borrows and what it
leaves behind, start with document `431` in [case 04](04-ephesus.md).

## What does Cyril deny?

From the repository root, find the clause and ask two different questions.

```sh
python3.12 -B -m casaubon catalog --document 431 'ἀρχὴν'
python3.12 -B -m casaubon source 431 'originates(mary,divine)'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
```

**431 · Cyril of Alexandria, Second letter to Nestorius**  
[cyril-birth](../../sources/catalog.json#L95-L109) · [Early Church Texts · indexed excerpt](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml) · **Closing explanation of the title Theotokos**

> οὐχ ὡς τῆς τοῦ Λόγου φύσεως, ἤτοι τῆς θεότητος αὐτοῦ τὴν ἀρχὴν τοῦ εἶναι λαβούσης ἐκ τῆς ἁγίας Παρθένου

**Local catalog gloss**

> Not as though the nature of the Word, that is, his divinity, took its beginning from the holy Virgin.

The catalog reports access only to the indexed passage. The transcription
and gloss above come from that record. The edition and the
[Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
are reference links. Neither external site was consulted here.

* **Did Mary give divinity its beginning?** Taking the title to imply this
  would run into the clause’s one linked grant, `!originates(mary,divine)`.
  The affirmative question is `OPPOSED` in `431`.
* **Whom did Mary bear?** The [editorial reading](../../sources/README.md#where-the-interpretation-enters)
  leaves the title out of the direct grants even though the letter discusses
  it. The answer is `SUPPORTED` by inference. Three positive grants come
  from the wider mapping [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
  The quoted denial alone supplies none of them.

Read [`born(Person,Person,Nature)`](../../casaubon/corpus.py#L37-L42)
in the order child, mother, respect. Follow the [two rules](../../casaubon/corpus.py#L68-L77).

1. `birth` combines `sameperson(child,word)` with `born(child,mary,human)`
   to derive `born(word,mary,human)`. The subject’s name changes and the
   respect stays human.
2. `title` combines that result with `god(word)` to derive `theotokos(mary)`.
   The rule says nothing about the origin of the divine nature.

## Replay the original

Run `python3.12 -B -m casaubon run 10` for the
[complete transcript](../../sources/10-premises/dialogue.txt#L1-L16).
Start fresh with no documents, commitments or lexical readings. In all
examples `+` and `-` show the status of the signed claim **before** adding it.
All four commitments in the original return `OPEN` at that point.

| Lines | Change | Answers in query order |
| --- | --- | --- |
| 2–6 | A grants the child’s birth and B grants divinity | B and the pool both get `OPEN` for the title |
| 7–11 | Inside `push`, B adds identity | B `OPEN`, A `OPEN`, pool `SUPPORTED` |
| 12–14 | A adds `!theotokos(mary)` | Pool gets `BOTH` for the title and `OPEN` for `originates(mary,divine)` |
| 15–16 | `pop` removes identity and the denial | Pool gets `OPEN` for the title |

The conflict retains both proofs. The exercise never imported Cyril’s
denial about origin. Here `OPEN` means neither sign follows from this
fragment and its rules. It leaves the historical question beyond those
grants undecided.

## Reduce the proof by deletion

For **each** block below start a fresh `python3.12 -B dialogue.py` at the
root and paste the block. Comments give expected answers. Keep original
lines 3, 4 and 8–11 to display all three perspectives.

```text
A + born(child,mary,human)     # OPEN
B + god(word)                  # OPEN
B + sameperson(child,word)     # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

For just the pooled proof, keep lines 3, 4, 8 and 11. Both speakers have
already been declared by their grants. No scope needs restoring in this
short replay. A lacks divinity and identity. B lacks the child’s birth.
Withhold identity while keeping the other two grants and even the pool
cannot change the subject name.

The [test](../../tests/test_study_10.py) keeps the three questions and
tries all eight subsets of the commitments. The solo questions declare
both speakers even when a grant is deleted. Only the full set supports
the pooled title. All seven proper subsets leave it `OPEN`. This minimum
holds for deletions from the original proof. Allowing a new premise
changes the minimum, as the next trial shows.

## Two controls with the same pooled grants

Write C(G) for [signed closure](../../casaubon/dialogue.py#L111-L140).
Comparison takes the intersection C(A) ∩ C(B). The [pooled question](../dialogues/README.md#commands)
takes C(A ∪ B) for one turn. In the reduction the intersection is empty.
Even the union of the separate closures lacks both the Word’s human birth
and the title. The pool contains all five claims.

**Split the inputs to the last rule.** Hypothetically grant the intermediate
conclusion directly to A. Give only the divinity premise to B.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
B ? theotokos(mary)            # OPEN
A ? theotokos(mary)            # OPEN
A&B ? theotokos(mary)          # SUPPORTED
```

**Share both inputs.** Give each speaker both premises in a new session.

```text
A + born(word,mary,human)      # OPEN
B + god(word)                  # OPEN
A + god(word)                  # OPEN
B + born(word,mary,human)      # OPEN
B ? theotokos(mary)            # SUPPORTED
A ? theotokos(mary)            # SUPPORTED
A&B ? theotokos(mary)          # SUPPORTED
```

| Hypothetical control | Intersection | Pooled closure |
| --- | --- | --- |
| Split | Empty | Both inputs and `theotokos(mary)` |
| Shared | Both inputs and `theotokos(mary)` | Both inputs and `theotokos(mary)` |

These are the complete signed sets. Both pools prove the same title.
Only the second pair can each give the proof independently.

## What the proofs cover

In [Conversation.agda](../../agda/Conversation.agda#L84-L145), `pooled`
builds the distributed proof and `neither` maps a purported solo proof to
the empty type. That constructive negation of derivability differs from
A’s signed denial on line 12. [Answer 93](../../agda/Sessions.agda#L1437-L1439)
checks the original pooled support. [Answers 95–96](../../agda/Sessions.agda#L1466-L1479)
cover conflict and open origin. [Answers 89 and 97](../../agda/Sessions.agda#L1336-L1342)
reuse the same absence proofs because `pop` restores the earlier grants.

Forward closure and backward certificates use the same grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The new controls are Python replays. These checks cannot establish the
historical reading of the title.
