# From a passage to a session answer

**If Mary’s child suffered, can we say that God suffered?** In the
[Ephesus dialogue](../../sources/04-ephesus/dialogue.txt), the reader C accepts
Cyril’s second letter to Nestorius and asks `C ? God suffered` twice.
Once C specifies **in the flesh**, the answer is yes. Another reader,
N, puts the same words to the reply attributed to Nestorius and gets
a denial. Do the letters disagree?

To see whether N denies what C affirms, we can use the crosswalk
to trace each answer through its proof to the passages the editor
cites. At [Nicaea](#two-claims-in-one-clause)
we follow the argument in the other direction, from the Greek for
“made” to the answer that depends on how we understand that word.
The [wills dialogue](#which-other-books-grant-the-same-claim) shows
how to tell which document a proof cites when two supply the same
premise.

## Whose suffering does the line describe?

At [line 14](../../sources/04-ephesus/dialogue.txt#L14) C’s question is
AMBIGUOUS. Both [readings](../../casaubon/dialogue.py#L48-L51) name the
Word, God’s Son, as the sufferer. They differ over whether he suffered
in his humanity or in his divinity. Once C [chooses flesh](../../sources/04-ephesus/dialogue.txt#L15),
the same words at [line 16](../../sources/04-ephesus/dialogue.txt#L16)
ask whether the Word suffered in his humanity, `suffered(word,human)`.

Under the key `431` the editor records the premises, or *grants*,
that come with accepting [Cyril’s letter alone](../../sources/04-ephesus/dialogue.txt#L2).
One grant from [§2 on suffering](../../sources/04-ephesus/case.json#L16-L19)
names Mary’s child, `suffered(child,human)`. What licenses the change
from `child` in the premise to `word` in C’s answer?

The editor reads Cyril’s account of union and birth as identifying
Mary’s child with the Word, `sameperson(child,word)`. Both this
identity and the child’s suffering come from the editor’s reading
of the wider letter. The only catalog excerpt from it, `cyril-birth`,
denies that the Word’s divinity took its beginning from Mary. It
supplies neither premise.

The [proof of the affirmation](../../agda/Sessions.agda#L427-L431)
pairs [the identity already used for the birth](../../agda/Sessions.agda#L378-L385)
(`proof-3`) with the child’s suffering (`proof-14`). In `proof-15`
the rule `passion` lets us change the name of the sufferer while
keeping the qualification “in the flesh”.

C’s answer, [Scope-9.answer-32](../../agda/Sessions.agda#L437), is
**SUPPORTED** because [the other half of the answer](../../agda/Sessions.agda#L433-L438),
`absent-16`, also shows that C cannot derive a denial from these grants.

What, then, does N deny? The catalog places
[nestorius-passion](../../sources/catalog.json#L110-L124) after the
citations on Christ suffering in the flesh. Yet the local gloss warns
against thinking **the divinity of the Son** susceptible to bodily
suffering (πάθους σωματικοῦ δεκτικήν). The warning concerns a
capacity. The editor takes it to mean that the Son’s divinity could
not undergo bodily suffering and so concludes that the Son did not
suffer in his divinity.
The [mapping of the reply](../../sources/04-ephesus/case.json#L25-L34)
records that judgment as `!suffered(word,divine)`, where `!` marks a denial.

Since N [chose divinity](../../sources/04-ephesus/dialogue.txt#L17),
the question at [line 18](../../sources/04-ephesus/dialogue.txt#L18)
is `suffered(word,divine)`. In
[Scope-10.answer-33](../../agda/Sessions.agda#L489), `proof-1` draws
[that direct denial](../../agda/Sessions.agda#L444-L448) from the reply
and `absent-2` rules out a proof of the affirmation from N’s grants.
That pair gives N the verdict **OPPOSED**.

As the [earlier exchange](../../sources/04-ephesus/dialogue.txt#L4-L5)
shows, C accepts the same denial. Only by extending the warning to
suffering in Christ’s humanity would we contradict C’s affirmation.
On the editor’s narrower reading, the question of the Word’s human suffering
remains OPEN for N. Neither answer follows from this fragment of the reply.

## Could the same claim rest on different premises?

If we put C’s question about suffering **in the flesh** to Leo’s
letter to Flavian, we can still establish `suffered(word,human)`.
Leo already names the Son. Does Leo affirm that the Son suffered?

| Document | Direct premises used | Rule |
| --- | --- | --- |
| [Cyril, second letter](../../sources/04-ephesus/case.json#L8-L19) (`431`) | `sameperson(child,word)` and `suffered(child,human)` | `passion` |
| [Leo, Letter 28, V](../../sources/04-ephesus/case.json#L61-L69) (`Leo28`) | `crucified(word,human)` | `cross` |

In [leo-cross](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* says, in the catalog’s gloss, that the
Son of God “is said to have been crucified”. The Latin excerpt alone
leaves the nature unspecified. The [source notes](../../sources/04-ephesus/README.md#god-suffered)
take “in His weak human nature” from the following contrast and read
*dicitur* as warrant for attributing the crucifixion to the Son.
If *dicitur* merely reported another speaker’s words, withholding
that sole grant would leave the question OPEN in this fragment.

The [Agda proof for Leo](../../agda/KnowledgeOrder.agda#L1030-L1050)
takes `crucified(word,human)` from his letter alone and applies
`rule-cross` to [infer suffering from crucifixion](../../casaubon/corpus.py#L70-L73).

Leo supplies no premise to C. Even Cyril’s [twelfth anathema](../../sources/catalog.json#L125-L140)
belongs to a separate reading, `Cyril12`. Crediting the second letter
with the anathema’s direct affirmation of the Word’s human suffering
would hide the work done by the passage about birth.

Could a different document supply the identity that C needs? In the
[Agda analysis of the two premises](../../agda/GrantSupports.agda#L205-L220),
one proof takes the identity from [Chalcedon’s final confession](../../sources/05-chalcedon/case.json#L11-L15)
(`451`) and the suffering from `431`. We can withdraw `451` because
`431` supplies the identity too. To see whether the argument can
dispense with the identity itself, we can allow only
[the two premises as separate assumptions](../../agda/GrantSupports.agda#L225-L254).
Withdrawing either then leaves no proof.

The [Ephesus study](../studies/04-ephesus.md#does-the-same-subject-carry-over-to-the-passion)
traces the identity back to Mary’s title. In the Nicene Creed,
withdrawing one premise lets us see how much depends on the reading
of a single word.

## Two claims in one clause

**What does οὐ ποιηθέντα deny?** The [catalog](../../sources/catalog.json)
records the Greek of Nicaea I, Creed (325), under [nicaea-son](../../sources/catalog.json#L32-L47),
“Profession, clause on the Son”.

> γεννηθέντα οὐ ποιηθέντα, ὁμοούσιον τῷ πατρὶ

The local English gloss reads “Begotten, not made, of the same substance
as the Father.” The catalog credits Fourth Century Christianity,
[Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/).
The edition links record attribution only. No external edition was consulted.

The contrast with γεννηθέντα, “begotten”, excludes being “made”.
To get from **οὐ ποιηθέντα** to `!created(word)` we have to take
“made” here to mean created. The editor records that denial under
[`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13).

The Latin rendering of the same clause, [nicaea-latin](../../sources/catalog.json#L48-L63),
credited to [Early Church Texts](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm),
has *non factum*.

A search for ὁμοούσιον finds the clause because of its last
expression, which the editors read as shared essence,
`sameessence(word,father)`. Both records link to these two grants.
As the [Nicaea study](../studies/01-nicaea.md#compare-the-two-languages-of-the-profession)
explains, the links cover only part of the profession. Although the
Greek begins with γεννηθέντα (“Begotten”), neither record links the
further grant `begotten(word,father)` in §1.

### Why the certificate needs two proofs

The invented reader Defender accepts [`325` alone](../../sources/01-nicaea/dialogue.txt#L4)
and asks `Defender ? created(word)` on [line 10](../../sources/01-nicaea/dialogue.txt#L10).
In the [typed vocabulary](../../casaubon/corpus.py#L12-L24), `created` takes
a Person and `word` names the Son. The question asks whether the Son
was created. Even with grounds for denial, Defender might also have
grounds for saying yes.

The crosswalk prints the certificate [Scope-2.answer-6](../../agda/Sessions.agda#L75)
as `absent-5 , proof-6`. The left side concerns the affirmation
and the right side concerns the denial.

On the right, [`from-325-2`](../../agda/Councils.agda#L90) makes the
denial in Profession §1 available to anyone accepting `325`.
[`proof-6`](../../agda/Sessions.agda#L71-L72) applies it to `read-325`,
Defender’s acceptance of the creed. The crosswalk lists `nicaea-son`
and `nicaea-latin` under this one step because both records link
the same document to the same denial, `!created(word)`.

On the left, [`absent-5`](../../agda/Sessions.agda#L68-L69) shows that
any proof of the affirmation would yield a value of the empty type
`⊥`, which has no values. The only possible way to affirm creation
here would be to assume it personally. The notation `given ()`
rules that out because [Scope-2](../../agda/Sessions.agda#L43-L45)
admits only the book. Absence alone would supply no denial. Together
the two proofs establish **OPPOSED**.

Agda checks that pair in the supplied context. A reader might
accept the contrast between “begotten” and “made” yet hesitate to
identify making with creation. In a [hypothetical trial](#hypothetical-trial-without-the-identification)
we keep the other four grants of `325` and ask the same question.
Neither the affirmation nor the denial follows. Restoring just the
denial changes OPEN to OPPOSED. The trial isolates the effect of
the editor’s reading without attributing the hesitation to the council.

## Which other books grant the same claim?

At Nicaea two excerpts led us to one document. In the
[dialogue on the wills](../../sources/07-wills/dialogue.txt), two
documents grant the same count of Christ’s natural wills. Why does
the crosswalk list the Cairo agreement as an **Unused alternative**
just one turn after B needed it?

A and B initially accept only Constantinople III (`681`), so answers
61 and 66 share the same premises (`Scope-15`). The readers differ
over what “one will” counts. For A, the
[council’s count of two natural wills](../../sources/07-wills/case.json#L16-L21)
excludes one natural will (OPPOSED). B asks about one **personal**
will. As the [two absence proofs](../../agda/Sessions.agda#L884-L885)
show, neither sign follows from these clauses (OPEN, `unsettled` in Agda).

B adds the [Cairo agreement of 2014, §8](../../sources/07-wills/README.md).
On the editor’s reading, Cairo attributes one will to the person
and a will to each nature. The direct grant of one personal will
makes answer 67 SUPPORTED.

B’s [next question](../../sources/07-wills/dialogue.txt#L15) concerns
the second claim, **two natural wills**, `count(naturalwills,two)`.
When [A asked the same question](../../sources/07-wills/dialogue.txt#L6),
only `681` was available for answer-62. For [answer-68](../../agda/Sessions.agda#L925)
either book would suffice. Although `2014` sorts first, the proof uses
[`from-681-7 read-681`](../../agda/Sessions.agda#L910-L911).

Of the two entries for this count, only
[the council’s entry](../../agda/Councils.agda#L258) accepts `read-681`.
[Cairo’s entry](../../agda/Councils.agda#L276) requires `read-2014`.
The text view therefore cites `agda/Councils.agda:258` for
“Exposition, natural volitions and action” and lists
[2014, §8, natural faculties and personal will](../../sources/07-wills/case.json)
as an alternative for this premise alone.

Each premise drawn directly from a document is a *leaf* of the proof.
The list of alternatives at that leaf names the other active books
that grant the same claim directly with the same sign, in document
key order. Each entry gives the document, locator, and local mapping
path without adding lemmas, roots, or answers. The lookup excludes
inferred support, personal premises, and inactive books, so an empty
list leaves other derivations possible.

## Reproduction and command reference

The crosswalk shows C’s and N’s turns in context. The two `source`
commands compare Cyril’s and Leo’s grounds for the same claim by
taking each letter on its own. Run these read-only examples offline
from the repository root with Python 3.10 or newer and the standard
library. They fetch no editions.

```sh
python3.12 -B -m casaubon.crosswalk --case 04
python3.12 -B -m casaubon source 431 'suffered(word,human)'
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
```

To check whether the intervening exchanges affect the replies, start
a fresh `python3.12 -B dialogue.py` session with no books, readings,
or commitments. Enter lines 2–3 and 14–18 of the
[original exchange](../../sources/04-ephesus/dialogue.txt).

```text
C uses 431
N uses Nestorius
C ? God suffered
C read suffering flesh
C ? God suffered
N read suffering divinity
N ? God suffered
```

The replies remain AMBIGUOUS, SUPPORTED, and OPPOSED. The answer
numbers belong to the full replay.

The catalog search below finds `nicaea-son` even without accents on
ὁμοούσιον. The next command shows where Defender’s proof uses the
clause. The last two commands show the wills dialogue in JSON and
the totals and proofs for all cases in the text view.

```sh
python3.12 -B -m casaubon catalog 'ομοουσιον'
python3.12 -B -m casaubon.crosswalk --case 01
python3.12 -B -m casaubon.crosswalk --case wills --json
python3.12 -B -m casaubon.crosswalk
```

### Hypothetical trial without the identification

Accepting `325` would introduce all five grants at once. To find out
whether the other four settle the question of creation, we need to
withhold just `!created(word)`.

Start `python3.12 -B dialogue.py` with no books, commitments, or readings.
Enter three grants from the profession and one from the [closing anathemas](../../sources/01-nicaea/case.json#L14-L16)
as personal assumptions. Ask about creation before and after adding
the fifth grant.

```plaintext
Trial + begotten(word,father)
Trial + sameessence(word,father)
Trial + god(word)
Trial - priorabsence(word)
Trial ? created(word)
Trial - created(word)
Trial ? created(word)
```

The two questions give OPEN and OPPOSED. Each commitment displays the
judgment **before** the premise enters the context. This Python trial
has no answer number in the bundled Agda sessions.

### Which questions use the excerpt?

To find questions whose proofs cite `nicaea-son`, the example below
searches every step, including premises of rules. The Python API
matches an excerpt to a step by both the document key and the exact
signed grant.

```sh
python3.12 -B - <<'PY'
from casaubon.crosswalk import build

for row in build()["rows"]:
    if row["op"] != "?":
        continue
    for a in row["answers"]:
        for step in a["lemmas"]:
            if "nicaea-son" in step.get("excerpts", []):
                print(row["case"], row["line"], a["query"], a["scope"], a["name"], step["literal"])
PY
```

This prints `01-nicaea 10 created(word) Scope-2 answer-6 !created(word)`.
The last field identifies which of the two claims linked to the
excerpt enters the proof. The catalog supplies the excerpt locator,
transcription, gloss, and reading notes. Even when a leaf has no
linked excerpt, its registry locator identifies the mapping.

### Wills comparison and replay totals

We can reproduce the four replies to “one will” without asking
about two natural wills. Start a fresh `python3.12 -B dialogue.py`
session with no books, readings, or commitments, as in
[the full wills dialogue](../../sources/07-wills/dialogue.txt).
Enter lines 2–5, 10–11, and 13–14.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

Both versions give AMBIGUOUS, OPPOSED, OPEN, and SUPPORTED.
To see which book supplies the count of **two** natural wills,
we need lines 6 and 15, omitted above. Both `--case 07` and
`build("07")` return the same rows and totals for the full exchange.
The Python example selects those two lines and prints each selected
leaf, its declaration, and its alternatives.

```sh
python3.12 -B -m casaubon.crosswalk --case 07
python3.12 -B - <<'PY'
from casaubon.crosswalk import build

for row in build("07")["rows"]:
    if row["line"] in (6, 15):
        answer = row["answers"][0]
        leaf = next(s for s in answer["lemmas"] if s["name"] == answer["left"])
        print(answer["name"], leaf["constructor"], leaf["grant"], leaf["locator"])
        print(f"agda/Councils.agda:{leaf['constructor_line']}")
        print(leaf["unused_alternatives"])
PY
```

### Which questions have no answer?

B’s OPEN answer has a certificate because the question is precise
enough to check both signs. Seven other `?` moves have an empty
`answers` list. In each, the interpreter could not form a single
well-typed question. The `diagnostic` field gives the alternatives
or the failed argument check. Each case starts with no documents,
readings, or commitments. Line numbers include comments.

| Case and line | Reason |
| --- | --- |
| 02:3 | AMBIGUOUS · hypostasis as essence or person |
| 04:13 | ILL-TYPED · divine is a Nature where born requires a Person |
| 04:14 | AMBIGUOUS · suffering in flesh or divinity |
| 06:3 | AMBIGUOUS · nature as union, fusion or number |
| 07:3 | AMBIGUOUS · natural or personal will |
| 08:7 and 08:8 | ILL-TYPED · icon is an Image where both predicates require a Person |

C resolves the ambiguity at 04:14 by choosing a reading. At 08:8
the reader has already specified suffering in the flesh. Changing
that reading would still leave an image in the place of a person.

### Reconcile the counts

Of 127 question lines, 120 produce a judgment. Each has two *roots*,
one for each sign. Counting repeated uses, those 240 roots comprise
70 direct document grants, 22 rule conclusions, 20 hypothetical personal
premises, and 128 absence proofs. A single rule conclusion can depend on
several document leaves.

Why does the full replay report 150 answers in 50 scopes? It also
counts 23 judgments before commitments, two new clashes after
commitments, and five successful rule requests. [Case 05, line 16](../../sources/05-chalcedon/dialogue.txt#L16)
produces both a prior judgment and a clash. Two blocked rule attempts
and one report have no answer and fall outside the question count.

Two moves about Mary’s title, Mother of God, illustrate the difference
between a rule request and a question. At [Case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10),
C’s `by title` succeeds. From the mapping of union and birth in `431`,
answer 29 derives the title because Mary bore the Word in his humanity
and the Word is God.

At [Case 10, line 13](../../sources/10-premises/dialogue.txt#L13),
A and B ask about the title without any book. A grants the child’s
birth and denies the title. B identifies the child with the Word
and affirms his divinity. Only by pooling their hypothetical premises
before inference can we derive the title too. The verdict BOTH counts
as one answer to a question. Comparing their separate conclusions would miss the
argument for the title.

### Scope of the index

To follow one dialogue, use `--case` once with a number, slug, or
folder name. The selectors `7`, `07`, `wills`, and `07-wills` are
equivalent. Omit `--case` for all 13 cases or run separate commands
to compare Ephesus and the wills dialogue. Repeating `--case` reports
an error on stderr and exits with status 2 before building a report,
leaving stdout empty even with `--json`.

The crosswalk numbers answers in full replay order before filtering,
so even viewed alone the wills dialogue starts at answer 61. Turns
with identical document and local grants share scopes and lemmas
regardless of speaker or reading. Declarations appear together by
scope and can therefore fall out of answer order. Names are local
to the displayed scope.

An answer’s `agda_line` locates its status declaration in `Sessions.agda`.
For each selected document lemma, even within a rule proof, the exact
constructor name gives its one-based `constructor_line` in
`agda/Councils.agda`. Unused alternatives, personal grants, rules, and
absence proofs lack this field. After input changes,
[regenerating the two modules together](../../sources/README.md#add-a-case)
can change names and locations. Rerun the crosswalk for current references.

Rows cover questions, rule requests, reports, and commitments. For
each answer the text view shows both roots and expands only successful
derivations. To see how a proof rules out a derivation, use `--json`.
The [lemma dependencies](../certify/README.md) reachable from the roots
include the exclusions and blocked rules that establish absence.
Excluded constructors supply no passage evidence.

JSON also records supposition depth, active readings, and full
normalized grants. In the proof, `input-N` numbers sorted personal
assumptions from one. All trial premises are hypothetical.

The index covers the complete bundled replay without truncation.
It follows one emitted certificate per judgment. Forward closure
and backward certification use the same grants and acyclic rules
but may select different proofs. Even when a reader requests a
particular rule, the certificate can use another rule to establish
the same conclusion.

The crosswalk regenerates both modules in memory and rejects any byte
difference from the bundled files. It does not run [Agda](../../agda/README.md),
which checks proofs in the emitted contexts. Neither check certifies the
historical readings, the interpreter, or the translation of a transcript
into those contexts.

From the repository root, the first two commands replay all cases
and check consistency. The last two check the crosswalk and the
examples from Nicaea and Ephesus.

```sh
python3.12 -B -m casaubon run all --quiet
python3.12 -B -m casaubon check
python3.12 -B -m unittest tests.test_crosswalk tests.test_paper_crosswalk
python3.12 -B -m unittest tests.test_guide_crosswalk
```
