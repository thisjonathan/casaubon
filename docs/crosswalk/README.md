# From a passage to a session answer

**If Mary’s child suffered, can we say that God suffered?** In the
[Ephesus dialogue](../../sources/04-ephesus/dialogue.txt), the reader C asks
`C ? God suffered` twice. Once C specifies **in the flesh**, the answer
is yes. A second reader, N, puts the same words to a different letter
and gets a denial. Do the letters disagree?

The crosswalk connects each answer to its proof. We can follow the
two proofs back to the letters to see whether N denies what C affirms.
At [Nicaea](#two-claims-in-one-clause) we follow the argument in the
other direction, from the Greek for “made” to the answer that depends
on how we understand that word. The [wills dialogue](#which-other-books-grant-the-same-claim)
shows how to tell which document a proof cites when two supply the
same premise.

## Whose suffering does the line describe?

At [line 14](../../sources/04-ephesus/dialogue.txt#L14) the question is
AMBIGUOUS. Both [readings](../../casaubon/dialogue.py#L48-L51) name the
Word, God’s Son, as the sufferer. They differ over whether he suffered
in his humanity or in his divinity. Once C [chooses flesh](../../sources/04-ephesus/dialogue.txt#L15),
the same words at [line 16](../../sources/04-ephesus/dialogue.txt#L16)
ask about his humanity, `suffered(word,human)`.

C accepts [one document](../../sources/04-ephesus/dialogue.txt#L2),
Cyril’s second letter to Nestorius. Under the key `431` the editor
records the premises, or *grants*, that come with accepting this letter.
One grant from [§2 on suffering](../../sources/04-ephesus/case.json#L16-L19)
names Mary’s child, `suffered(child,human)`. What licenses the change
from `child` in the premise to `word` in C’s answer?

The [proof of the affirmation](../../agda/Sessions.agda#L427-L431)
pairs the child’s suffering (`proof-14`) with
[the identity already used for the birth](../../agda/Sessions.agda#L378-L385)
(`proof-3`). The editor reads Cyril’s account of union and birth as
identifying the child with the Word, `sameperson(child,word)`. Both
premises come from the editor’s reading of the wider letter. The only
catalog excerpt from it, `cyril-birth`, denies that the Word’s divinity
took its beginning from Mary. It supplies neither premise.

Given that identity, the rule `passion` in `proof-15` attributes the
child’s suffering to the Word while keeping the qualification
“in the flesh”. This establishes the affirmation in C’s answer,
[Scope-9.answer-32](../../agda/Sessions.agda#L437). The verdict is
**SUPPORTED** because [the other half of the answer](../../agda/Sessions.agda#L433-L438),
`absent-16`, also shows that C cannot derive a denial from these grants.

What, then, does N deny? In the reply attributed to Nestorius, the
catalog places [nestorius-passion](../../sources/catalog.json#L110-L124)
after the citations on Christ suffering in the flesh. Yet the local
gloss warns against thinking **the divinity of the Son** susceptible
to bodily suffering (πάθους σωματικοῦ δεκτικήν). The warning concerns
a capacity. The editor takes the warning to mean that the Son’s
divinity could not undergo bodily suffering and so concludes that
the Son did not suffer in his divinity.
The [mapping of the reply](../../sources/04-ephesus/case.json#L25-L34)
records that judgment as `!suffered(word,divine)`, where `!` marks a denial.

Since N [chose divinity](../../sources/04-ephesus/dialogue.txt#L17),
the question at [line 18](../../sources/04-ephesus/dialogue.txt#L18)
is `suffered(word,divine)`. In
[Scope-10.answer-33](../../agda/Sessions.agda#L489), `proof-1` draws
[that direct denial](../../agda/Sessions.agda#L444-L448) from the reply
and `absent-2` rules out a proof of the affirmation from N’s grants.
That pair gives N the verdict **OPPOSED**.

C accepts the same denial, as the [earlier exchange](../../sources/04-ephesus/dialogue.txt#L4-L5)
shows. To contradict C’s affirmation we would have to extend the
warning to suffering in Christ’s humanity. On the editor’s narrower
reading, that question remains OPEN for N because neither sign follows
from this fragment of the reply.

## Could the same claim rest on different premises?

If we keep C’s question and change only the letter, we can reach
`suffered(word,human)` by a different argument. The first row shows
why Cyril’s second letter needs the identity of the child with the
Word. In the second, Leo’s letter to Flavian supplies a single premise
about crucifixion.

| Document | Direct premises used | Rule |
| --- | --- | --- |
| [Cyril, second letter](../../sources/04-ephesus/case.json#L8-L19) (`431`) | `sameperson(child,word)` and `suffered(child,human)` | `passion` |
| [Leo, Letter 28, V](../../sources/04-ephesus/case.json#L61-L69) (`Leo28`) | `crucified(word,human)` | `cross` |

Leo already names the Son. In [leo-cross](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* says, in the catalog’s gloss, that the
Son of God “is said to have been crucified”. The Latin excerpt alone
leaves the nature unspecified. The [source notes](../../sources/04-ephesus/README.md#god-suffered)
take “in His weak human nature” from the following contrast and read
*dicitur* as warrant for attributing the crucifixion to the Son.
If *dicitur* merely reported another speaker’s words, withholding
that sole grant would leave the question OPEN in this fragment.

With the grant in place, [`cross`](../../casaubon/corpus.py#L70-L73)
infers suffering from crucifixion. The [Agda proof for Leo](../../agda/KnowledgeOrder.agda#L1030-L1050)
uses `rule-cross` with his letter alone. Leo supplies no premise to C.
Even Cyril’s [twelfth anathema](../../sources/catalog.json#L125-L140)
belongs to a separate reading, `Cyril12`. Crediting the second letter
with its direct affirmation of the Word’s human suffering would hide
the work done by the passage about birth.

A document can figure in a proof without being indispensable. In the [Agda analysis of the two premises](../../agda/GrantSupports.agda#L205-L220),
one proof takes the identity from [Chalcedon’s final confession](../../sources/05-chalcedon/case.json#L11-L15)
(`451`) and the suffering from `431`. Without `451` the conclusion still
follows because `431` supplies both premises. If we allow only
[the two premises as separate assumptions](../../agda/GrantSupports.agda#L225-L254),
withdrawing either leaves no proof.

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

A search for ὁμοούσιον finds the clause because of its last expression,
which the editors read as shared essence, `sameessence(word,father)`.
The grounds for denying that the Son was created lie earlier in the
clause. The contrast with γεννηθέντα, “begotten”, excludes being
“made”. To get from **οὐ ποιηθέντα** to `!created(word)` we have to
take making here to mean creating. The editor records that denial
under [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13).
The Latin rendering [nicaea-latin](../../sources/catalog.json#L48-L63),
credited to [Early Church Texts](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm),
has *non factum*.

As the [Nicaea study](../studies/01-nicaea.md#compare-the-two-languages-of-the-profession)
explains, the links cover only part of the profession. Although the
Greek begins with γεννηθέντα (“Begotten”), neither record links the further grant
`begotten(word,father)` in §1.

### Why the certificate needs two proofs

The invented reader Defender accepts [`325` alone](../../sources/01-nicaea/dialogue.txt#L4)
and asks `Defender ? created(word)` on [line 10](../../sources/01-nicaea/dialogue.txt#L10).
In the [typed vocabulary](../../casaubon/corpus.py#L12-L24), `created` takes
a Person and `word` names the Son. The question asks whether the Son
was created. Even with grounds for denial, Defender might also have
grounds for saying yes.

The crosswalk prints [Scope-2.answer-6](../../agda/Sessions.agda#L75)
as `absent-5 , proof-6`. On the right we can see where the editor’s
reading of “made” enters the proof. [`from-325-2`](../../agda/Councils.agda#L90)
makes the denial in Profession §1 available to anyone accepting `325`.
[`proof-6`](../../agda/Sessions.agda#L71-L72) applies it to `read-325`,
Defender’s acceptance of the creed. Both `nicaea-son` and `nicaea-latin`
appear under this one step because both records link `325` to the same
denial, `!created(word)`.

On the left, [`absent-5`](../../agda/Sessions.agda#L68-L69) shows that
any proof of the affirmation would yield a value of the empty type
`⊥`, which has no values. The only possible way to affirm creation
here would be to assume it personally. The notation `given ()`
rules that out because [Scope-2](../../agda/Sessions.agda#L43-L45)
admits only the book. Absence alone would supply no denial. Together
the two proofs establish **OPPOSED**.

Agda checks that pair in the supplied context. How far the Greek
contrast extends remains a question for the reader. One might
distinguish “begotten” from “made” yet hesitate to include everything
counted as creation. In a [hypothetical trial](#hypothetical-trial-without-the-identification)
the four remaining grants of `325` yield neither sign of `created(word)`.
Restoring just the denial changes OPEN to OPPOSED. This isolates the
effect of the reading without attributing the hesitation to the council.

## Which other books grant the same claim?

At Nicaea two excerpts point to one document. In the
[dialogue on the wills](../../sources/07-wills/dialogue.txt), two documents
can supply the same premise.

A and B begin with Constantinople III (`681`). Until A specifies what
to count, “one will” is AMBIGUOUS. The [Exposition on natural volitions and action](../../sources/07-wills/case.json#L16-L21)
counts two natural wills, excluding one, so A’s natural reading gives
OPPOSED. B counts personal wills. That question is OPEN because the
selected clauses establish neither sign, as the [two absence proofs](../../agda/Sessions.agda#L884-L885)
show (`unsettled` in Agda). Answers 61 and 66 share `Scope-15` because
the readers accept exactly the same evidence.

When B adds the [Cairo agreement of 2014, §8](../../sources/07-wills/README.md),
its direct grant of one personal will makes answer 67 SUPPORTED.
For **two natural wills**, compare A’s question at
[line 6](../../sources/07-wills/dialogue.txt#L6) with B’s at
[line 15](../../sources/07-wills/dialogue.txt#L15). Both ask
`count(naturalwills,two)`. Only `681` is available for answer-62.
For [answer-68](../../agda/Sessions.agda#L925), `2014` sorts first,
yet the proof uses [`from-681-7 read-681`](../../agda/Sessions.agda#L910-L911).

Although [the council’s entry](../../agda/Councils.agda#L258)
and [Cairo’s](../../agda/Councils.agda#L276) have the same conclusion,
only the council’s entry accepts `read-681`. The text view therefore points
to `agda/Councils.agda:258` for “Exposition, natural volitions and action”
and lists [2014, §8, natural faculties and personal will](../../sources/07-wills/case.json)
as an **Unused alternative**. Cairo was essential to B’s personal
count one turn earlier.

Each starting premise drawn from a document is a *leaf* of the proof.
Its alternatives list names the other active books directly granting
that exact claim with the same sign, in document key order. Each entry
gives the document, locator and local mapping path without adding lemmas,
roots or answers. An empty list leaves other derivations possible since
the lookup excludes inferred support, personal premises and inactive books.

## Reproduction and command reference

Run these read-only examples offline from the repository root with
Python 3.10 or newer and the standard library. The crosswalk shows C’s
and N’s turns in context without fetching editions. The two `source`
commands isolate the arguments in the table.

```sh
python3.12 -B -m casaubon.crosswalk --case 04
python3.12 -B -m casaubon source 431 'suffered(word,human)'
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
```

Starting with no books, readings or commitments, lines 2–3 and
14–18 of the [original exchange](../../sources/04-ephesus/dialogue.txt)
suffice in a fresh `python3.12 -B dialogue.py` session.

```text
C uses 431
N uses Nestorius
C ? God suffered
C read suffering flesh
C ? God suffered
N read suffering divinity
N ? God suffered
```

The replies remain AMBIGUOUS, SUPPORTED and OPPOSED. The answer
numbers belong to the full replay. The catalog search below finds
`nicaea-son` even without accents.

```sh
python3.12 -B -m casaubon catalog 'ομοουσιον'
python3.12 -B -m casaubon.crosswalk --case 01
python3.12 -B -m casaubon.crosswalk --case wills --json
python3.12 -B -m casaubon.crosswalk
```

### Hypothetical trial without the identification

Start `python3.12 -B dialogue.py` with no books, commitments or readings.
Enter three grants from the profession and one from the [closing anathemas](../../sources/01-nicaea/case.json#L14-L16)
as personal assumptions before testing the effect of the fifth.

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

The Python API finds excerpts by matching both the document key and
the exact signed grant. Here we look for uses of `nicaea-son`.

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
Even when a leaf has no linked excerpt, its registry locator identifies
the mapping. The catalog holds excerpt locators, transcriptions, glosses
and reading notes.

### Wills comparison and replay totals

The [original case 07](../../sources/07-wills/dialogue.txt) and this
reduction start from the same empty session. The reduction retains
lines 2–5, 10–11 and 13–14.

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

In a fresh `python3.12 -B dialogue.py` session both versions give
AMBIGUOUS, OPPOSED, OPEN and SUPPORTED for “one will”.
The selector below returns the same rows and totals as `build("07")`.
The Python example prints the selected leaf, declaration and alternatives
for both questions about two natural wills in the full exchange.
Both point to line 258. Only the later answer lists a second book.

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

An OPEN question has a certificate. These seven `?` moves have an
empty `answers` list because the interpreter could not form a single
well-typed question. Its `diagnostic` gives the alternatives or failed
argument check. Each case starts with no documents, readings or commitments.
Line numbers include comments.

| Case and line | Reason |
| --- | --- |
| 02:3 | AMBIGUOUS · hypostasis as essence or person |
| 04:13 | ILL-TYPED · divine is a Nature where born requires a Person |
| 04:14 | AMBIGUOUS · suffering in flesh or divinity |
| 06:3 | AMBIGUOUS · nature as union, fusion or number |
| 07:3 | AMBIGUOUS · natural or personal will |
| 08:7 and 08:8 | ILL-TYPED · icon is an Image where both predicates require a Person |

C’s first question at 04:14 becomes answerable once C chooses a
reading. No choice between flesh and divinity can repair 08:8,
where an image occupies the place of a person.

### Reconcile the counts

Of 127 question lines, 120 produce a judgment. Each has two *roots*,
one for each sign. Counting repeated uses, those 240 roots comprise
70 direct document grants, 22 rule conclusions, 20 hypothetical personal
premises and 128 absence proofs. A single rule conclusion can depend on
several document leaves.

The replay reaches 150 answers in 50 scopes by including 23 judgments
before commitments, two new clashes after commitments and five successful
rule requests. [Case 05, line 16](../../sources/05-chalcedon/dialogue.txt#L16)
produces both a prior judgment and a clash. Two blocked rule attempts
and one report have no answer and fall outside the question count.

At [Case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10), C’s
`by title` succeeds. Answer 29 derives Mary’s title, Mother of God,
through the birth using the union and birth mapping in `431`.
[Case 10, line 13](../../sources/10-premises/dialogue.txt#L13) reaches
BOTH without any book. A denies the title, yet pooling A’s and B’s
hypothetical premises before inference yields the title too.
Comparing their separate conclusions would miss that argument.

### Scope of the index

Use `--case` once with a number, slug or folder name. The selectors
`7`, `07`, `wills` and `07-wills` are equivalent. Omit it for all 13 cases
or run separate commands to compare Ephesus and the wills dialogue.
Repeating `--case` reports an error on stderr and exits with status 2
before building a report, leaving stdout empty even with `--json`.

The crosswalk numbers answers in full replay order before filtering,
so even viewed alone the wills dialogue starts at answer 61. Turns
with identical document and local grants share scopes and lemmas
regardless of speaker or reading. Names are local to the displayed
scope, and declarations can appear out of answer order.

An answer’s `agda_line` locates its status declaration in `Sessions.agda`.
For each selected document lemma, even within a rule proof, the exact
constructor name gives its one-based `constructor_line` in
`agda/Councils.agda`. Unused alternatives, personal grants, rules and
absence proofs lack this field. After input changes,
[regenerating the two modules together](../../sources/README.md#add-a-case)
can change names and locations. Rerun the crosswalk for current references.

Rows cover questions, rule requests, reports and commitments. The text
view shows both roots and expands only successful derivations. JSON adds
supposition depth, active readings, full normalized grants and reachable
[lemma dependencies](../certify/README.md), including exclusions and
blocked rules for absence. Excluded constructors supply no passage evidence.
`input-N` numbers sorted personal assumptions from one. All trial premises
are hypothetical.

The index covers the complete bundled replay without truncation, following
one emitted certificate per judgment. Forward closure and backward
certification use the same grants and acyclic rules but may select
different proofs. Even a requested rule can differ from the one chosen
for its conclusion. The list of unused grants searches only for direct
matches.

The crosswalk regenerates both modules in memory and rejects any byte
difference from the bundled files. It does not run [Agda](../../agda/README.md),
which checks proofs in the emitted contexts. Neither check certifies the
historical readings, the interpreter or the translation of a transcript
into those contexts.

The full replay and consistency checks run from the same directory.

```sh
python3.12 -B -m casaubon run all --quiet
python3.12 -B -m casaubon check
python3.12 -B -m unittest tests.test_crosswalk tests.test_paper_crosswalk
python3.12 -B -m unittest tests.test_guide_crosswalk
```
