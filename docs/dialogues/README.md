# The conciliar dialogues

Christ’s human will follows his divine will. If the two agree,
can we say that Christ has “one will”?

In the [wills dialogue](../studies/07-wills.md), two imaginary
readers put those words to Constantinople III. A asks whether
Christ has only one faculty of willing. B asks whether Christ,
the one person who acts, has one personal will. The council’s
count of two settles A’s question. Can B cite the same passage
for an answer?

To see what B owes to a second witness, we follow the argument
first with the council alone and then with the Cairo agreement
of 2014 alongside it. In a second dialogue, about Mary’s title,
the readers themselves supply the premises. We can then ask what
each contributes to an argument neither can make alone.

[Runnable sessions](#a-first-session) · [Commands](#commands) ·
[Judgments](#what-the-results-mean) · [Documents](#choosing-the-documents) ·
[Proofs](#produce-and-verify-proofs)

## What does “one” count?

A and B begin with the same clauses of Constantinople III (`681`).
In the [local account](../../sources/07-wills/README.md) of the
*Exposition of faith*, agreement presupposes two wills, one for
Christ’s human nature and one for his divine nature.
The [editorial mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21)
records both `concord` and `count(naturalwills,two)`.

When A first asks about “one will”, Casaubon replies `AMBIGUOUS`.
We still need to know what A wants to count. A chooses the natural
**reading**. From then on, Casaubon understands A’s “one will”
as `count(naturalwills,one)`.
By the [exact count rule](../../casaubon/corpus.py#L94-L101), two
natural wills exclude one. That gives A a denial (`OPPOSED`).

Could the council already support B’s personal reading? The
[passage following the five synods](../../sources/07-wills/case.json#L8-L15)
counts one acting subject (`count(subjects,one)`). If one subject
implied one personal will, that would settle B’s question. The rules
keep the counts separate, so neither `count(personalwills,one)` nor
its denial follows from these clauses. B gets `OPEN`.

B alone adds the Anglican–Oriental Orthodox Agreed Statement on
Christology, Cairo revision (`2014`). The mapping of
[§8, p. 5](../../sources/07-wills/case.json#L34-L39) grants one personal
will directly. B now gets `SUPPORTED`. A still has only the council.

“One will” is an English [dialogue phrase](../../casaubon/dialogue.py#L39-L57).
For both documents the local evidence consists of summaries and
mappings. The catalog supplies neither a transcription nor a translation.
No external edition was consulted.

## Who supplies the missing premise?

In the [dialogue on the Marian title](../studies/10-premises.md),
A and B try to defend Mary’s title *Theotokos*, Mother of God,
without adopting any document. [Case 10](../../sources/10-premises/README.md)
divides an argument from the [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15)
(`431`, union and birth) between them.

A affirms that Mary bore the child in his humanity. B affirms that
the Word, the Son of God, is divine. Even **pooling** their premises
for one question leaves a gap. Who was the child Mary bore?

For the sake of argument, B identifies the child with the Word.
The [rule `birth`](../../casaubon/corpus.py#L68-L69) then lets them
say that Mary bore the Word in his humanity (`born(word,mary,human)`).
With B’s premise about divinity, the [rule `title`](../../casaubon/corpus.py#L76-L77)
now gives `theotokos(mary)`. Each reader alone still gets `OPEN`
because pooling transfers no claims between them.

When A denies the title, the pooled proof survives alongside the
denial (`BOTH`). Ending the supposition removes both B’s identification
and A’s denial. The original claims about birth and divinity survive,
so the pooled title returns to `OPEN`. Earlier judgments stay on record.

## A first session

Start in the [repository root](../../README.md) with Python 3.10 or
newer. Only proof verification requires Agda. For each dialogue,
start `python3 dialogue.py` with no documents, readings, or commitments.
Enter the lines at the prompt or save them for `python3 dialogue.py my-dialogue.txt`.
The language is restricted. `#` begins a comment.

### Two readings of “one will”

In this shortened [case 07](../../sources/07-wills/dialogue.txt),
`use 681` gives both readers the council. The `read` lines tell
us what each reader counts. B asks the same question (`?`) twice, once
with the council alone and once after adding Cairo (`B uses 2014`).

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

Both of B’s answers display `count(personalwills,one)`. The first
says `OPEN`. Under `SUPPORTED` in the second, the arrow points to
`2014`, §8. That citation tells us why B can now affirm one personal
will even though the reading has stayed the same.

The last line pools the readers’ evidence for one question (`A&B`).
The readers keep their own readings, so a joint question needs
an explicit formula. Here they ask about **two natural wills**.
The answer is `SUPPORTED`, and the proof cites only `681`. Either
document alone grants that count, but Casaubon displays just the
first proof it finds for each sign. How would we recognize an
argument that needs both readers?

### A temporary identity premise

In this shorter [case 10](../../sources/10-premises/dialogue.txt),
A affirms that Mary bore the child in his humanity, and B affirms
that the Word is divine. They ask four times whether their combined
premises justify calling Mary *Theotokos*. For the two middle
questions, B identifies the child with the Word. Before the third,
A also denies the title.

Each **commitment** (`+` to affirm, `-` to deny) displays the status
of the signed claim **before** adding it. A report (`~`) would merely
mention it. `push` saves the speakers’ documents, readings, and
commitments. `pop` restores them.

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

In the second joint answer (`SUPPORTED`), the two lines under
`birth` cite B’s identification and A’s account of the birth.
Neither reader alone has both premises. That explains why the
very next turn can display `BEFORE COMMITMENT  OPEN`. Casaubon
checks A’s proposed denial against A’s own premises, which
establish neither the title nor its denial. Once A commits to
the denial, the next joint answer shows it alongside the proof
of the title (`BOTH`).

**What if B keeps the identification?** Move `B + sameperson(child,word)`
immediately before `push`. The first three answers stay the same,
but now `pop` removes only A’s denial. The last answer is `SUPPORTED`
because B keeps the premise needed for `birth`.

**What if both readers start with the council?** Put `use 681` before
the block as printed. The four answers become `SUPPORTED`, `SUPPORTED`,
`BOTH`, and `SUPPORTED`. This time the title survives even though B’s
identification lapses. The [first passage of the Exposition](../../sources/07-wills/case.json#L8-L15)
already grants both divinity and the title. Even A alone can prove
the title, so A’s denial creates a clash in A’s own account until `pop`
removes it.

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

Begin speaker names with a letter and use only letters and digits.
Document codes are case sensitive. `--language` lists the permitted
English phrases.

A leading `!` marks a **denial**, as in `!suffered(word,divine)`.
Since `-` reverses the sign, `A - !fusion` commits A to fusion.
A failed or ambiguous reading adds no claim. A conflicting assertion
does add a commitment and displays any new clashes. Changing documents
leaves personal commitments intact.

### Rejected commands and displayed answers

Try introducing B with an unknown source at a fresh interactive prompt.

```text
A ~ fusion
B uses missing
A&B ? fusion
```

A’s report registers A without a commitment. The unknown source
leaves B undeclared, so Casaubon rejects the pooled question.
An unknown reading or rule on B’s first turn would do the same.

Now enter `B ? one will`. Even the diagnostic `AMBIGUOUS` registers B.
Repeating `A&B ? fusion` yields `OPEN` in this empty context. A pooled
question needs declared speakers and an explicit, well-typed formula.

A single speaker’s `ILL-TYPED` answer or a known rule’s `BLOCKED`
answer also registers the speaker. None of these three diagnostics
adds a premise or judgment sample. When `Session.turn` raises
`ValueError`, only the line number advances. Documents, speakers,
readings, commitments, saved suppositions and samples stay unchanged.
The prompt lets you continue. A transcript file stops at the first
error and reports its line.

## What the results mean

| Judgment | Derivation of the query | Derivation of its opposite |
| --- | --- | --- |
| supported | yes | no |
| opposed | no | yes |
| open | no | no |
| both | yes | yes |

The last column separates A’s `OPPOSED` from B’s initial `OPEN`.
The council fragment and rules yield a denial only for A’s question.
The interactive engine keeps one derivation per sign.

Ambiguous phrases, incorrect argument types and missing rule premises
give diagnostics before judgment. Another rule might still prove a
blocked rule’s conclusion.

In the birth argument, `child` names the one Mary bore and `word`
names the Son. Two **person** terms can name the same person.
`sameperson(child,word)` allows the change of name in just two rules,
for birth and suffering. `sameessence` allows neither substitution.
There is no general equality solver. In `born`, `suffered` and
`crucified` the nature specifies in what respect the claim holds.
`mind(word)` refers to the incarnate Word’s human mind.

For `count(axis,n)`, the axis says what we count. `essences` and
`hypostases` concern the Trinity, `principles` the Spirit’s procession,
and `subjects`, `natures`, `naturalwills`, `personalwills` and
`operations` the incarnation. An exact count excludes every other
count on its axis. With values from one to three, denying one value
need not tell us which of the others holds.

`united` gives a deliberately weak reading of the one-nature
expression. It follows from union together with denials of fusion
and division. `icon` names a representative image of Christ.
`honourreaches` says where veneration is directed without claiming
that anyone performed a ritual.

### Choosing the documents

Each code selects a separate fragment. Later documents inherit
nothing automatically from earlier ones. The rules express editorial
interpretations, and an open documentary question never silently
uses a closed table from the first study.

The seven council codes are 325, 381, 431, 451, 553, 681 and 787.
The last two stand for Constantinople III (680–681) and Nicaea II.
For the exchange about Mary, 431 selects Cyril’s received second
letter and `Nestorius` selects his reply. The reply’s silence here
about a two-person thesis cannot settle its historical attribution.

`Arius` selects portions of his letter to Eusebius. Codes 362 and
382 select other fourth-century synodal witnesses, 1439 a clause of
Florence, and 1994 and 2014 modern agreements. `Gregory101` selects
Gregory of Nazianzus on the human mind, the passion and the Marian title.

`--common` derives the consequences of each source separately, then
keeps the individual affirmations and denials common to all. Pooling
combines premises first. In [case 10](../../sources/10-premises/README.md)
and the hand-written module [Conversation.agda](../../agda/Conversation.agda),
that lets the readers prove a title neither can defend alone.

The [relational product and core](../patterns/README.md) ask which
finite lists of conditions can be met together in every input.
For a fixed signature the core preserves the existence of witnesses
to these conjunctions but can merge distinct assignments. The product
keeps each pair distinct. Two homomorphisms from a pattern, one into
each input, determine a unique map into the product that projects
back to both. It pairs their values point by point.

## Identify a missing premise

How far can a reader of each letter get with the argument for Mary’s title?

```sh
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
```

Cyril’s reader can apply `birth` and then `title`. The reader of
Nestorius (N) has the Word’s divinity but lacks `born(word,mary,human)`.
The second query reports `OPEN` and names that missing premise of `title`.

**Hypothetical trial in a fresh session**

A missing premise can itself be a conclusion. N checks whether `birth`
supplies it, then tries granting it directly.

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

Here `birth` is blocked. Granting the Word’s human birth suffices
for `title`, though it need not be the only route to a proof. At
`pop` N keeps `Nestorius` and loses the assumption. The title is
`OPEN` again.

## Produce and verify proofs

These commands produce and check proof certificates for the full
wills dialogue, including B’s `OPEN` answer.

```sh
python3 -m casaubon run 07 --emit agda/MyTrial.agda
(cd agda && agda --no-libraries MyTrial.agda)
```

Use a fresh module name beginning with an uppercase letter. The emitter refuses to overwrite a file. For a custom transcript, substitute `python3 dialogue.py my-dialogue.txt --emit agda/MyTrial.agda`. To capture live input, use `python3 dialogue.py --emit agda/MyTrial.agda` and finish with Ctrl-D.

The comment above each answer gives its transcript location. Answers
keep their original order even when certificates share lemmas.
Each distinct context has its own type of grants. Certificates cover
questions, judgments before commitments, new clashes and successful
rule applications. Reports, lexical commands, blocked attempts and
failed elaborations produce no signed judgment.

The interpreter works forward from premises to conclusions (forward
closure). Certificate search works backward from the question using
the same grants and rules.
[Agda checks each verdict against its emitted context](../../agda/README.md#what-the-check-establishes).
For `OPEN` the certificate proves that neither sign is derivable.
This constructive negation differs from a speaker’s denial, which
adds a signed premise. Historical interpretation and the translation
of turns into contexts remain outside the check.

The [Agda guide](../../agda/README.md) explains the check for `OPEN`.
For changes to a checked-in case, follow the
[regeneration instructions](../../sources/README.md).
