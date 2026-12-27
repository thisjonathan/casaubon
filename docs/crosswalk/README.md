# From a passage to a session answer

**On what grounds can we say that God suffered?** In the
[Ephesus dialogue](../../sources/04-ephesus/dialogue.txt), C asks
`C ? God suffered` twice. The first time the question goes unanswered.
The second time C can prove the claim, although no new evidence has
come to light. By specifying **in the flesh**, C makes the question
precise enough to answer. The proof itself depends on an identification
drawn from a passage about birth.

## Whose suffering does the line describe?

At [line 14](../../sources/04-ephesus/dialogue.txt#L14) the phrase is
AMBIGUOUS. Both [readings](../../casaubon/dialogue.py#L48-L51) name the
Word as subject. They differ over the nature in which he suffered.
When C [chooses flesh](../../sources/04-ephesus/dialogue.txt#L15),
the very same words at [line 16](../../sources/04-ephesus/dialogue.txt#L16)
ask whether the Word suffered in his humanity, `suffered(word,human)`.
The crosswalk connects that turn, including the speaker’s reading
and grants, to [Scope-9.answer-32](../../agda/Sessions.agda#L437) in the
collected proofs. The answer is **SUPPORTED**.

C has accepted [one document](../../sources/04-ephesus/dialogue.txt#L2),
the reading of Cyril’s second letter under the key `431`. Yet the
[proof of the affirmation](../../agda/Sessions.agda#L427-L431) needs
two premises. The mapping of [§2 on suffering](../../sources/04-ephesus/case.json#L16-L19)
names Mary’s child as the sufferer. To attribute the child’s suffering
to the Word, the proof reaches back to
[the identity already used for the birth](../../agda/Sessions.agda#L378-L385).
In `proof-15` the rule `passion` joins that identification (`proof-3`)
to the child’s suffering (`proof-14`). The name changes while the
human respect stays fixed. The [other half of the answer](../../agda/Sessions.agda#L433-L438),
`absent-16`, rules out a derivation of the opposite sign in C’s context.

N’s **OPPOSED** at [line 18](../../sources/04-ephesus/dialogue.txt#L18)
might seem to contradict C. But N [chose divinity](../../sources/04-ephesus/dialogue.txt#L17).
In the reply attributed to Nestorius, the phrase πάθους σωματικοῦ δεκτικήν
concerns susceptibility to bodily suffering in the local gloss.
The catalog places [nestorius-passion](../../sources/catalog.json#L110-L124)
after the citations on Christ suffering in the flesh. The [mapping of the reply](../../sources/04-ephesus/case.json#L25-L34) restricts
the denial to the Son’s divinity. Hence [Scope-10.answer-33](../../agda/Sessions.agda#L489)
uses [a direct denial](../../agda/Sessions.agda#L444-L448) of
`suffered(word,divine)`. C accepts that denial too, as the
[earlier exchange](../../sources/04-ephesus/dialogue.txt#L4-L5) shows.
Only by extending the denial to the human respect would we get
an objection to C’s claim from this phrase. On the narrower reading,
the reply leaves the human question OPEN.

## Could the same claim rest on different premises?

Leo’s letter to Flavian offers a closer comparison. Here the question
stays fixed at `suffered(word,human)`. Both readings support it.

| Document | Direct premises used | Rule |
| --- | --- | --- |
| [Cyril, second letter](../../sources/04-ephesus/case.json#L8-L19) (`431`) | `sameperson(child,word)` and `suffered(child,human)` | `passion` |
| [Leo, Letter 28, V](../../sources/04-ephesus/case.json#L61-L69) (`Leo28`) | `crucified(word,human)` | `cross` |

Where the mapping of Cyril begins with the child, Leo’s letter
already names the Son. In [leo-cross](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* says, in the catalog’s gloss, that the
Son of God “is said to have been crucified”. The Latin excerpt alone
leaves the respect unspecified. The [source notes](../../sources/04-ephesus/README.md#god-suffered)
take it from the following contrast and treat *dicitur* as warrant
for attributing the crucifixion to the Son. On that reading,
[`cross`](../../casaubon/corpus.py#L70-L73) takes us from crucifixion
to suffering. If *dicitur* merely reported another speaker’s words,
withholding the sole grant would leave the question OPEN in this fragment.

Leo enters here as a separate witness. The
[Agda proof for Leo](../../agda/KnowledgeOrder.agda#L1030-L1050)
uses `rule-cross` in a context containing only his letter. It supplies
no premise to C’s line. Even within Cyril’s writings the distinction
matters. The [twelfth anathema](../../sources/catalog.json#L125-L140)
grants the Word’s human suffering directly under `Cyril12`.
C’s proof from the second letter would disappear from view if we
silently credited it with that grant.

The [Agda analysis of the two premises](../../agda/GrantSupports.agda#L205-L220)
explains what we can learn from tracing a particular proof. Both
branches of C’s argument lead to one book. Another proof takes the
identity from [Chalcedon’s final confession](../../sources/05-chalcedon/case.json#L11-L15)
(`451`) and the suffering from `431`. It uses
two books even though `431` suffices alone. If instead we allow only
[the two premises as separate assumptions](../../agda/GrantSupports.agda#L225-L254),
each is indispensable. A trace tells us what this proof used. Establishing
what every proof needs depends on which grants can be withdrawn.

The [Ephesus study](../studies/04-ephesus.md#does-the-same-subject-carry-over-to-the-passion)
follows the identification back to Mary’s title. Two other exchanges
isolate the choices that matter here. At [Nicaea](#two-claims-in-one-clause)
the reading of “made” determines a direct denial. In the
[wills dialogue](#which-other-books-grant-the-same-claim) two documents
can supply the very same premise.

## Two claims in one clause

**What does οὐ ποιηθέντα deny?** The [catalog](../../sources/catalog.json)
records the Greek of Nicaea I, Creed (325), under [nicaea-son](../../sources/catalog.json#L32-L47),
“Profession, clause on the Son”.

> γεννηθέντα οὐ ποιηθέντα, ὁμοούσιον τῷ πατρὶ

The local English gloss reads “Begotten, not made, of the same substance
as the Father.” The catalog credits Fourth Century Christianity,
[Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/).
The edition links record attribution only. No external edition was consulted.

A search for ὁμοούσιον finds the clause by its last expression. The
editors read that expression as shared essence, `sameessence(word,father)`.
The ground for denying creation lies a few words earlier. In the contrast
with γεννηθέντα, **οὐ ποιηθέντα** excludes making. Identifying making
with creation gives [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13)
the direct signed premise `!created(word)`. The Latin rendering
[nicaea-latin](../../sources/catalog.json#L48-L63), credited to
[Early Church Texts](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm),
has *non factum*. Both records link to the same denial under one document key.

The [Nicaea study](../studies/01-nicaea.md#compare-the-two-languages-of-the-profession)
also distinguishes what the two short records illustrate from what the
wider profession grants. Neither record links `begotten(word,father)`,
though it too belongs to §1.

### Why the certificate needs two proofs

The invented reader Defender accepts [`325` alone](../../sources/01-nicaea/dialogue.txt#L4)
and asks `Defender ? created(word)` on [line 10](../../sources/01-nicaea/dialogue.txt#L10).
In the [typed vocabulary](../../casaubon/corpus.py#L12-L24), `created` takes
a Person and `word` names the Son. The question asks for the affirmation.
[Scope-2.answer-6](../../agda/Sessions.agda#L75) gives **OPPOSED**.

* On the left, [`absent-5`](../../agda/Sessions.agda#L68-L69) maps any
  derivation of the affirmation to the empty type `⊥`. Its sole case,
  `given ()`, would require a local grant. [Scope-2](../../agda/Sessions.agda#L43-L45)
  admits only the book.
* On the right, [`proof-6`](../../agda/Sessions.agda#L71-L72) applies
  [`from-325-2`](../../agda/Councils.agda#L90) to `read-325`. This derives
  the signed denial directly.

An absence proof leaves open whether the opposite sign follows.
A signed denial leaves open whether both signs follow. Together the
two proofs establish the verdict for these grants. Agda checks
the pair in the emitted context. It cannot decide how far the Greek
contrast extends.

The gloss says “made”. A reader might accept the contrast with
“begotten” yet hesitate to extend it to everything counted as creation.
In a [hypothetical trial](#hypothetical-trial-without-the-identification),
the four remaining grants of `325` yield neither sign of `created(word)`.
Restoring just the denial changes OPEN to OPPOSED. The trial tests the
consequences of that narrower reading without attributing it to the council.

## Which other books grant the same claim?

In the [dialogue on the wills](../../sources/07-wills/dialogue.txt),
A and B begin with Constantinople III. Until A specifies what to count,
“one will” is AMBIGUOUS. On A’s natural reading the answer is OPPOSED
because the [Exposition on natural volitions and action](../../sources/07-wills/case.json#L16-L21)
grants two natural wills, excluding one on that axis. B counts personal
wills instead. The two answers, 61 and 66, share `Scope-15` because
both readers accept only `681`.

B’s OPEN has [two absence proofs](../../agda/Sessions.agda#L884-L885)
(`unsettled` in Agda). Neither sign follows in that fragment. When B
adds the [Cairo agreement of 2014, §8](../../sources/07-wills/README.md),
answer 67 becomes SUPPORTED because §8 grants one personal will directly. Attributing that count to the council would erase the
difference the agreement makes.

For **two natural wills**, Cairo supplies another ground for an answer
already available. At [line 6](../../sources/07-wills/dialogue.txt#L6) and
[line 15](../../sources/07-wills/dialogue.txt#L15) the question stays fixed
while the available books change.

Both questions ask `count(naturalwills,two)`. At line 6 only 681 is active,
so answer-62 has no unused alternative. At line 15 the books sort with 2014 first,
but [answer-68](../../agda/Sessions.agda#L925) uses
[`from-681-7 read-681`](../../agda/Sessions.agda#L910-L911)
from “Exposition, natural volitions and action”. The two declarations
in [the council’s entry](../../agda/Councils.agda#L258) and
[Cairo’s](../../agda/Councils.agda#L276) have the same conclusion.
Only the first takes the grant `read-681` that the proof supplies.
The text view therefore points to `agda/Councils.agda:258` and labels
[2014, §8, natural faculties and personal will](../../sources/07-wills/case.json)
as an **Unused alternative** for this leaf. The same book supplies the
selected proof of the personal count one turn earlier.

Each document leaf lists the other active books that directly grant the
exact signed literal, in document key order. Each entry gives the document,
locator and local mapping path. These entries add no lemmas, roots or answers.
The list excludes personal premises, inferred support and inactive books.
An empty list leaves open whether another derivation exists.

## Reproduction and command reference

These read-only examples run offline from the repository root with
Python 3.10 or newer and the standard library. The crosswalk never fetches
editions. The first command shows C’s two turns and N’s question
among the other moves. The next two isolate the proofs in the table.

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

In a fresh `python3.12 -B dialogue.py` session, the following moves
supply the grants as personal assumptions. No books, commitments or
readings are active initially. The first four moves reproduce three
grants from the profession and one from the [closing anathemas](../../sources/01-nicaea/case.json#L14-L16).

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

The Python API matches a document and an exact signed grant to the
catalog records linked to that pair.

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
A document leaf can have an empty excerpt list. Its registry locator still
identifies the mapping. Excerpt locators, transcriptions, glosses and reading
notes remain in the catalog.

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
The case selector below gives the same rows and totals as `build("07")`.
The Python example prints the selected leaf, its declaration and its
unused alternatives. Both answers point to line 258 even though only
the later one has a second book available.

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

An OPEN question has a certificate. An ambiguous phrase has yet to
identify a single question. Each case begins with no documents, readings
or commitments. The crosswalk keeps physical line numbers including
comments. These seven `?` moves have an empty `answers` list. The
interpreter's `diagnostic` gives the alternatives or failed argument check.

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

* Of 127 question lines, 120 produce a judgment. Their 240 signed roots
  include 70 direct document grants, 22 rule conclusions, 20 hypothetical
  personal premises and 128 absence proofs. Counts include repeated uses.
  A derived root can depend on several direct leaves.
* Another 23 judgments before commitments, two new clashes after commitments
  and five successful rule requests bring the total to 150 answers in 50 scopes.
  [Case 05, line 16](../../sources/05-chalcedon/dialogue.txt#L16) produces
  both a prior judgment and a clash. Two blocked rule attempts and one
  report have no answer and fall outside the question count.
* [Case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10) is a
  successful `by title` request. Answer 29 derives the title through birth
  using 431's union and birth mapping. [Case 10, line 13](../../sources/10-premises/dialogue.txt#L13)
  pools speakers' hypothetical premises and gives BOTH without any book.
  Pooling brings grants together before closure. Comparing separate closures
  would lose the distributed argument.

### Scope of the index

A single `--case` selects a dialogue by number, slug or folder name.
For example, `7`, `07`, `wills` and `07-wills` all select the same exchange.
Omitting `--case` includes all 13 cases. To compare Ephesus and the wills
dialogue side by side, run the command once for each case. Repeating
`--case` in one command gives an error on stderr and exits with status 2
before building a report, leaving stdout empty even with `--json`.

The crosswalk numbers answers in sample order across the full replay
before filtering, so the wills dialogue still begins with answer 61
when viewed alone. Equal document and local grant sets intentionally share scopes and
lemmas across turns, even when readings or speakers differ. Names are local
to the displayed scope. Physical declaration order can differ from
answer order.

An answer’s `agda_line` locates its status declaration in `Sessions.agda`.
Each selected document lemma also has a one-based `constructor_line` in
`agda/Councils.agda`. The crosswalk looks up the exact constructor name
used in the proof, so the location also works for premises of a rule.
Unused alternatives, personal grants, rules and absence proofs have no
such field. Both locations belong to the current generated files.
After input changes, [regenerating the two modules together](../../sources/README.md#add-a-case)
can move declarations or change names. A fresh crosswalk supplies the
updated locations.

Rows cover questions, rule requests, reports and commitments. JSON adds
supposition depth, active readings, full normalized grants and reachable
[lemma dependencies](../certify/README.md), including exclusions and
blocked rules for absence. The text view shows both roots and expands only
successful derivations. Excluded constructors supply no passage evidence.
`input-N` indexes sorted personal assumptions from one. All trial premises
are hypothetical. A requested rule can differ from the proof chosen for
its conclusion.

The bound is the complete bundled replay with one emitted certificate per
judgment, without truncation. The lookup of unused direct grants does
not search for alternative derivations. The crosswalk checks both
generated modules in memory against the bundled bytes
and refuses stale output. Forward closure and backward certification share
the grants and acyclic rules. They can choose different proofs. The index
follows the emitted one. [Agda](../../agda/README.md) checks emitted contexts.
The index does not run Agda or certify historical readings, the interpreter
or the transcript-to-context mapping.

The full replay and consistency checks run from the same directory.

```sh
python3.12 -B -m casaubon run all --quiet
python3.12 -B -m casaubon check
python3.12 -B -m unittest tests.test_crosswalk tests.test_paper_crosswalk
python3.12 -B -m unittest tests.test_guide_crosswalk
```
