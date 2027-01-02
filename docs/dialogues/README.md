# The conciliar dialogues

In our reading of the *Exposition of faith* at the Third Council
of Constantinople, Christ’s human will follows his divine will.
Can we speak of “one will” when the two agree?

Two imaginary readers, A and B, put that question to the council.
By the end of the [dialogue about Christ’s will](../studies/07-wills.md), A has
grounds to deny “one will” and B has grounds to affirm it. Do they
disagree? We first compare what each counts with the same council
clauses in view. Then B repeats the question with the help of a
later witness, a modern agreement on Christology.

In a second dialogue the readers can prove together that Mary is
*Theotokos*, Mother of God. A then denies the title. To tell whether
A has contradicted B, we need to know how much of the argument B
could make alone.

[Runnable sessions](#a-first-session) · [Commands](#commands) ·
[Judgments](#what-the-results-mean) · [Documents](#choosing-the-documents) ·
[Proofs](#produce-and-verify-proofs)

## What does “one” count?

Two readers, A and B, begin with the
[*Exposition of faith* at Constantinople III](../../sources/07-wills/README.md)
(document code `681`). On our reading, Christ has a will by virtue
of his humanity and another by virtue of his divinity.
Our [editorial mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21)
records their agreement as `concord` and their number as
`count(naturalwills,two)`.

In the dialogue, “one will” is `AMBIGUOUS` until we say what we
are counting. A chooses the natural **reading** and asks whether
Christ has only one faculty of willing (`count(naturalwills,one)`).
By the [exact count rule](../../casaubon/corpus.py#L94-L101), two
natural wills exclude one. That gives A a denial (`OPPOSED`).

B asks whether Christ, the person who exercises both faculties,
has one personal will. Our reading of the
[passage following the five synods](../../sources/07-wills/case.json#L8-L15)
counts one acting subject (`count(subjects,one)`). If one subject
implied one personal will, B could cite the council too. The rules
keep the two counts separate. From these clauses B can neither
affirm nor deny one personal will. The answer to
`count(personalwills,one)` is `OPEN`.

B alone adds the Anglican–Oriental Orthodox Agreed Statement on
Christology, Cairo revision (`2014`). The mapping of
[§8, p. 5](../../sources/07-wills/case.json#L34-L39) grants one personal
will directly. B now gets `SUPPORTED`. Yet §8 also assigns a will
to each nature. A still has only the council, but B can cite
§8 for both the personal count and the two natural wills on
which A’s denial rests.

Cairo shows how the two answers can be consistent. It cannot tell
us whether the council itself drew B’s distinction. “One will” is
an English [dialogue phrase](../../casaubon/dialogue.py#L39-L57).
For both documents the local evidence consists of summaries and
mappings. The catalog supplies neither a transcription nor a translation.
No external edition was consulted.

## Who supplies the missing premise?

In the [dialogue on the Marian title](../studies/10-premises.md),
we take *Theotokos*, Mother of God, to tell us whom Mary bore.
Can either of our two readers show that the child was God?

In [case 10](../../sources/10-premises/README.md) neither reader
adopts a document. We divide between them three premises drawn
from our [reading of Cyril’s second letter to Nestorius](../../sources/04-ephesus/case.json#L8-L15)
(`431`, union and birth).

A affirms that Mary bore the child in his humanity. B affirms that
the Word, the Son of God, is divine. Even **pooling** their premises
for one question leaves a gap. Neither has yet said that the child
Mary bore was the Word.

For the sake of argument, B identifies the child with the Word.
The [rule `birth`](../../casaubon/corpus.py#L68-L69) then lets them
say that Mary bore the Word in his humanity (`born(word,mary,human)`).
With B’s premise about divinity, the [rule `title`](../../casaubon/corpus.py#L76-L77)
now gives `theotokos(mary)`. But B still needs A’s account of the
birth, and A needs both of B’s premises. Pooling transfers no
claims between them. Each reader alone still gets `OPEN`.

## A first session

In a dialogue session, Casaubon answers each question from the
evidence available to the speaker or speakers who ask it. Run
`python3 dialogue.py` from the [repository root](../../README.md)
with Python 3.10 or newer. Only proof verification requires Agda.
Start a fresh session for each example so that neither speaker
has any documents, readings, or commitments.

Enter the lines at the prompt or save them for `python3 dialogue.py my-dialogue.txt`.
Casaubon accepts formulas and a limited set of English phrases.
`#` begins a comment.

### Two readings of “one will”

Does the answer to “one will” change when we change the reading
or when we add a document? In this shortened
[case 07](../../sources/07-wills/dialogue.txt), `use 681` gives both
readers the same passages from Constantinople III. Each `?` marks
a question. The `read` command fixes the sense of *will* for the
reader named on that line.

A asks first without specifying what to count, then counts Christ’s
natural faculties of willing. B asks about the will of the person
who exercises them and keeps that reading when adding the Cairo
agreement (`B uses 2014`).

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

A’s first question is `AMBIGUOUS`. On the natural reading the
answer is `OPPOSED` because the council counts two natural wills.

Both answers to B display `count(personalwills,one)`. What changes
is the evidence. Where the first answer says `OPEN`, the second
says `SUPPORTED` and the arrow points to `2014`, §8.

The last line pools the readers’ evidence for one question (`A&B`).
The readers keep their own readings, so a joint question needs
an explicit formula. Here they ask about **two natural wills**.
The answer is `SUPPORTED`, and the proof cites only `681`. Either
document alone grants that count, but Casaubon displays just the
first proof it finds for each sign, affirmation or denial.

### A temporary identity premise

What would a proof that needs both readers look like? In this
abridgment of [case 10](../../sources/10-premises/dialogue.txt),
A and B ask four times whether Mary can be called *Theotokos*,
Mother of God. A says that Mary bore the child in his humanity.
B affirms that the Word, the Son of God, is divine. When B
identifies the child with the Word, they can prove the title
together. A then denies it.

Placing B’s identification and A’s denial between `push` and `pop`
makes them temporary. For each **commitment** (`+` to affirm, `-` to
deny), Casaubon displays the status of the signed claim **before**
adding it. A report (`~`) would merely mention it.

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
Why does the very next turn display `BEFORE COMMITMENT  OPEN`?
Casaubon checks A’s proposed denial against A’s own premises.
A has only the claim about the birth, which establishes neither
the title nor its denial. Once A commits to the denial, the next
joint answer shows it alongside the proof of the title (`BOTH`).
A has contradicted their joint conclusion. B alone still cannot
defend it.

At `pop` the readers recover the documents, readings, and commitments
they had at `push`. The claims about birth and divinity survive,
but B’s identification and A’s denial both lapse. The joint answer
returns to `OPEN`. Earlier judgments stay on record.

**What if B keeps the identification?** Move `B + sameperson(child,word)`
immediately before `push`. The first three answers stay the same,
but now `pop` removes only A’s denial. The last answer is `SUPPORTED`
because B keeps the premise needed for `birth`.

**What if both readers start with Constantinople III?** Put `use 681`
before the block as printed. The four answers become `SUPPORTED`, `SUPPORTED`,
`BOTH`, and `SUPPORTED`. This time the title survives even though B’s
identification lapses. The [first passage of the Exposition](../../sources/07-wills/case.json#L8-L15)
already grants both divinity and the title. Even A alone can prove
the title, so A’s denial creates a clash in A’s own account until `pop`
removes it.

### Reproduction and reference

The first two commands replay the complete sessions on Christ’s
will and Mary’s title. Case 04 compares Cyril’s second letter with
Nestorius’s reply. Case 11 asks which hypothetical objections
would contradict particular councils.

The fifth command lists the conclusions the two letters share.
The last three list the passages and their premises, the available
expressions, and the rules of inference.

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

The [source directory](../../sources/README.md) records the historical
examples and their interpretations. The [vocabulary and rules](../../casaubon/corpus.py)
specify which inferences are available to everyone.

## Commands

At the `python3 dialogue.py` prompt, `use` selects documents for
everyone and `uses` selects supplementary documents for one speaker.
The numbers in these commands are document codes. A and B name
speakers. P stands for a claim, such as the formula `theotokos(mary)`
for Mary’s title, Mother of God. The rule `title` gives one way
to prove that claim.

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
Here `word` names the Son, and the denial says that he did not
suffer in his divinity. The command `-` reverses the sign, so
`A - !fusion` commits A to the fusion of Christ’s two natures.
A failed or ambiguous reading adds no claim. A conflicting assertion
does add a commitment and displays any new clashes. Changing documents
leaves personal commitments intact.

### Rejected commands and displayed answers

What counts as introducing a speaker for a joint question? At a
fresh interactive prompt, let A mention the fusion of Christ’s
two natures without affirming it (`~`). Then try to introduce B
with an unknown source.

```text
A ~ fusion
B uses missing
A&B ? fusion
```

A’s report registers A without a commitment. The unknown source
leaves B undeclared, so Casaubon rejects the pooled question.
An unknown reading or rule on B’s first turn would do the same.

Now enter `B ? one will`. B has yet to say what to count. Even
the diagnostic `AMBIGUOUS` registers B.
Repeating `A&B ? fusion` yields `OPEN` in this empty context. A pooled
question needs declared speakers and an explicit, well-typed formula.

An `ILL-TYPED` answer to a single speaker or a `BLOCKED` answer
for a known rule also registers the speaker. Like `AMBIGUOUS`,
these diagnostics add no premise and record no judgment for proof
verification.

When Casaubon rejects a command such as `B uses missing`,
`Session.turn` raises `ValueError`. Only the line number advances.
Documents, speakers, readings, commitments, saved suppositions,
and judgment samples stay unchanged. The prompt
lets you continue. A transcript file stops at the first error and
reports its line.

## What the results mean

Two readers ask whether Christ has “one will.” Both consult
Constantinople III, but A counts natural faculties of willing
and B asks about the will of the person who exercises them.
Why does A get `OPPOSED` and B get `OPEN`? For each reading
Casaubon looks for two proofs, one of the claim in question
and one of its opposite.

| Judgment | Derivation of the query | Derivation of its opposite |
| --- | --- | --- |
| supported | yes | no |
| opposed | no | yes |
| open | no | no |
| both | yes | yes |

Neither reader can establish the claim on the chosen reading.
The difference lies in the last column. The council counts two
natural wills, which rules out one. It counts one acting subject,
but our rules draw no conclusion about the number of personal
wills from the number of subjects. B’s `OPEN` tells us only what
these passages and rules leave unsettled.

An ambiguous phrase or an argument of the wrong type prevents
Casaubon from identifying the claim to judge. A missing premise
blocks a particular rule. Another rule might still prove its
conclusion.

What can be missing even when the terms have the right type?
In the argument for calling Mary Mother of God, A says that
Mary bore the child in his humanity. Can we infer that she bore
the Word? Both `child` and `word` (the Son) are **person** terms.
The names alone do not establish that they refer to the same
person. B supplies that premise for the rule `birth`.
`sameperson(child,word)` allows the change of name in just two rules,
for birth and suffering. `sameessence` allows neither substitution.
There is no general equality solver.

Whether we say that Mary bore the child or that she bore the Word,
we are speaking of a human birth. In `born`, `suffered`, and
`crucified`, the nature specifies in what respect the claim holds.
In `mind(word)` that qualification is implicit. The claim concerns
the incarnate Word’s human mind.

In the dialogue about wills, A and B keep the number one but
change what they count. In `count(axis,n)` that choice determines
the axis, and `n` gives the number. `essences` and `hypostases`
concern the Trinity, `principles` the Spirit’s procession,
and `subjects`, `natures`, `naturalwills`, `personalwills`, and
`operations` the incarnation. An exact count excludes every other
count on its axis. With values from one to three, denying one value
need not tell us which of the others holds.

Even a phrase containing *one* need not give a count. On a
deliberately weak reading, *one incarnate nature* describes how
Christ’s humanity and divinity are united. The claim `united`
follows from union together with denials of fusion and division.

In the dispute about images, what follows from permission to
venerate an image of Christ? Given that `icon` represents Christ,
we can infer that the honour goes to Christ. The predicate
`honourreaches` names the recipient without implying that anyone
performed a ritual.

### Choosing the documents

Which passages can a reader cite? Each document code selects a
fragment and the premises we draw from it. Later documents inherit
nothing automatically from earlier ones. The rules of inference
also express editorial interpretations. If neither a claim nor its
denial follows, the question stays open. Casaubon imports no
answer from the first study’s closed tables of origins, which
list every origin each hypothetical account allows.

The seven council codes are 325, 381, 431, 451, 553, 681, and 787.
The last two stand for Constantinople III (680–681) and Nicaea II.
For the exchange about Mary’s title, Mother of God, 431 selects
Cyril of Alexandria’s second letter to Nestorius, received at
Ephesus, and `Nestorius` selects Nestorius’s reply. The absence
of a two-person thesis from our record of the reply cannot
settle whether Nestorius held that view.

`Arius` selects portions of his letter to Eusebius. Codes 362 and
382 select other fourth-century synodal witnesses, 1439 a clause of
Florence, and 1994 and 2014 modern agreements. `Gregory101` selects
Gregory of Nazianzus on the human mind, the passion, and the Marian title.

If we want to cite both Cyril and Nestorius for the same claim,
each letter must support it on its own. The command `--common`
derives the consequences of each source separately, then keeps
the individual affirmations and denials common to all. Pooling
combines premises first. In [case 10](../../sources/10-premises/README.md)
and the hand-written module [Conversation.agda](../../agda/Conversation.agda),
that lets two readers establish Mary’s title. One supplies the
account of the birth and the other identifies the child as the
divine Word. Neither can defend the title alone.

Two accounts can also share a pattern even when different people
fill the same roles. We fix a common vocabulary of names and
relations, called a signature. A pattern specifies a finite list
of positive facts and equalities. Can we assign values to the roles
in each account so that the whole list holds? Each such assignment
is a **witness**. For two finite accounts, we can record the shared
patterns in their [relational product and core](../patterns/README.md).
The product pairs values from the two accounts. Its core is a
smallest part to which we can map the whole product while fixing
that part and preserving names and relations. The product and its
core each have a witness exactly when both accounts do. The map
to the core can, however, merge distinct assignments.

What if we want to recover the particular witnesses we chose?
Each witness gives a map from the pattern into one account that
preserves names and relations. We call such a map a homomorphism.
To obtain a map into the product, we pair the two witnesses’ values
at each point of the pattern. Names in the product stand for the
corresponding pairs, and relations hold when they hold in both
coordinates. So the paired map is a homomorphism. Projecting onto
each coordinate recovers the corresponding witness. No other map
can have those projections, since they determine both coordinates
of every pair.

## Identify a missing premise

Does each letter in the exchange between Cyril of Alexandria
and Nestorius give us grounds to call Mary *Theotokos*, Mother
of God? On our reading, both writers affirm the divinity of the
Word, the Son of God. The rule `title` also requires that Mary
bore the Word in his humanity. We can ask about the title in
Cyril’s second letter (`431`) and in Nestorius’s reply separately.

```sh
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
```

On our reading, Cyril says that Mary bore the child in his
humanity and identifies the child with the Word. His reader can
use `birth` to attribute that birth to the Word and then apply
`title`. The reader of Nestorius (N) lacks `born(word,mary,human)`.
The second query reports `OPEN` and names that missing premise of
`title`.

**Hypothetical trial in a fresh session**

N checks which premises the reply supplies for `birth` and `title`,
then grants the Word’s human birth temporarily to see whether
that one addition suffices.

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

Here `birth` is blocked. The mapping of the reply supplies neither
the account of the child’s birth nor the identification of the child
with the Word. Granting the Word’s human birth directly suffices
for `title`, though it need not be the only route to a proof. At
`pop` N keeps `Nestorius` and loses the assumption. The title is
`OPEN` again. The gap in this argument gives us no grounds for
attributing a denial to Nestorius.

## Produce and verify proofs

In case 07, the reader B asks whether Christ has one personal
will. With only the selected passages from Constantinople III,
B gets `OPEN`. How can we check that neither an affirmation nor
a denial follows before B adds the Cairo agreement?

From the repository root, the first command writes proof certificates
for the full wills dialogue, including B’s answer. The second asks
Agda to check them.

```sh
python3 -m casaubon run 07 --emit agda/MyTrial.agda
(cd agda && agda --no-libraries MyTrial.agda)
```

Use a fresh module name beginning with an uppercase letter. The
emitter refuses to overwrite a file. For a custom transcript,
substitute `python3 dialogue.py my-dialogue.txt --emit agda/MyTrial.agda`
for the first command. To capture live input, use
`python3 dialogue.py --emit agda/MyTrial.agda` and finish with Ctrl-D.

Answer numbers follow the order of judgments in the transcript.
The comment above each answer gives its transcript location.
The documents and local commitments available for a judgment
form its context. The file groups answer declarations by context
so that proofs can share lemmas. Each context has its own type
of grants.

Certificates cover questions, judgments before commitments, new
clashes, and successful rule applications. Reports, changes of
reading, blocked attempts, and utterances that Casaubon cannot
resolve into claims produce no signed judgment.

The interpreter works forward from premises to conclusions (forward
closure). Certificate search works backward from the question.
Both searches use the same grants and rules, so a mistake in
reading the council could survive both.

[Agda checks each verdict against its emitted context](../../agda/README.md#what-the-check-establishes).
For B’s `OPEN` answer the certificate proves that neither the claim
nor its denial is derivable from the council fragment under these
rules. This constructive negation differs from a speaker’s denial,
which adds a signed premise. Historical interpretation and the translation
of turns into contexts remain outside the check.

The [Agda guide](../../agda/README.md) explains the check for `OPEN`.
For changes to a checked-in case, follow the
[regeneration instructions](../../sources/README.md).
