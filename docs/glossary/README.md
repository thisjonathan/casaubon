# From a passage to a typed question

At Alexandria in 362, one party spoke of **three hypostases** and
the other of “one hypostasis”. How could each accept the other’s
explanation? In the [local account of the *Tomus ad Antiochenos*](../../sources/02-hypostasis/README.md),
the bishops ask what each party counts. The speakers in §5 count
the Father, the Son, and the Holy Spirit as three distinct persons,
or personal subsistences. Those in §6 count the one divine essence
they share.

The Greek word *hypostasis* has two senses here. In a Casaubon
formula the label **`hypostases` always counts persons**. We write
`count(hypostases,three)` for the reply in §5.
But `count(hypostases,one)` would say *there is exactly one person*.
The speakers in §6 use “one hypostasis” to say
*there is exactly one essence*, which we write `count(essences,one)`. The
[reader’s glossary of theology](theology.md) explains both senses
of *hypostasis* and other terms such as *Theotokos* and *fusion*.

The [Alexandrian mapping](../../sources/02-hypostasis/case.json#L7-L11)
records both counts as **grants**, claims the editor attributes
directly to the passage. Can we also attribute both counts to
each party? Accepting another party’s explanation need not mean
adopting its count. For Alexandria (`362`) we have a local summary
and mapping but no Greek transcription in the catalog.

## Follow the evidence

What if both parties meant persons? Replacing `essences` with
`hypostases` in `count(essences,one)` changes what we count while
keeping the number fixed. Both formulas are well typed. In
`count(Axis,Number)`, the first place tells us what we count
(the **axis**) and the second gives the exact total.

The [guide to the type system](../language.md) explains what can
fill each place. The [offline glossary](#offline-reference) groups
the choices by type, or **sort**. Under **Sorts → Number**, the
link **count · 2** shows that `one`, `two`, and `three` fit the
second place in the predicate `count`. From there **1 · Axis**
leads to the choices for the first place, including `essences`
and `hypostases`.

At Alexandria the speakers explain what each number counts.
Tertullian says in a single sentence that the three are one.
Can we tell as readily what he counts?

We test both [dialogue readings of *hypostasis*](../../casaubon/dialogue.py#L33-L38)
against Alexandria (`362`) and Tertullian (`Tert25`) separately.
For each passage we ask what follows from its grants under the
rules. If only the claim follows, the answer is `SUPPORTED`. If
only its denial follows, the answer is `OPPOSED`. If neither
follows, the answer is `OPEN`.

| Phrase | Reading | Typed question | `362` | `Tert25` |
| --- | --- | --- | --- | --- |
| `one hypostasis` | `essence` | `count(essences,one)` | SUPPORTED | SUPPORTED |
| `one hypostasis` | `person` | `count(hypostases,one)` | OPPOSED | OPEN |
| `three hypostases` | `essence` | `count(essences,three)` | OPPOSED | OPPOSED |
| `three hypostases` | `person` | `count(hypostases,three)` | SUPPORTED | OPEN |

In the Alexandrian column the fourth row explains the second.
Three persons rule out one person but allow one essence because
the [exclusion rule](../../casaubon/corpus.py#L94-L101) applies only
to rival exact totals on the same axis. The signature
`count(Axis,Number)` alone imposes no such exclusion.

In the glossary, **count · 1** under **Axis** leads to the
examples. Under **Direct · 362**, the grants for one essence and
three persons both cite “Tomus ad Antiochenos §§5–6, senses agreed”.
Under **Derived · 362**, the `!` in `!count(hypostases,one)` marks
the denial. The entry links to the rule `hypostasesThreeExcludesOne`
and its premise `count(hypostases,three)`.

### What does Tertullian count?

Why is the answer about three persons `OPEN` when Tertullian
actually says *three*? From **Direct · Tert25**, [`tertullian-unity`](../../sources/catalog.json#L271-L284)
leads to *Adversus Praxean* 25.1, a gloss on John 10:30. The Latin
begins *qui tres unum sunt, non unus*. The English gloss supplies
“person” for *unus*. Should we supply *persons* for *tres* as well?

The [mapping](../../sources/02-hypostasis/case.json) takes *ad substantiae unitatem*
(unity of substance) as `count(essences,one)`, the sole grant.
The excerpt gives no technical name for what *tres* counts.
With only the count of essences, the rules yield neither a
personal count nor its denial.

Reading *tres* as three persons would make the answers about
one and three persons match Alexandria’s. The [Alexandrian study](../studies/02-hypostasis.md)
also tests a weaker reading. Even if *non unus* denies one person,
that denial alone leaves two and three undecided.

### Does agreement on two wills settle the count of one?

In the [wills dialogue](../../sources/07-wills/dialogue.txt),
two imaginary readers, A and B, accept the same clauses of
Constantinople III (`681`) affirming two natural wills in Christ.
Does that commit them both to rejecting “one will”?

A’s first question about “one will” is `AMBIGUOUS` because A has
yet to say what counts as a will. A then counts Christ’s natural
capacities to will, one human and one divine. The
[grant from the *Exposition* on natural volitions and action](../../sources/07-wills/case.json#L16-L21),
`count(naturalwills,two)`, rules out one natural will (`OPPOSED`).

B asks about the will of the person who exercises those capacities.
The editors take the council to affirm one acting subject. No rule
takes us from that grant to a count of personal wills, so B’s
question about `count(personalwills,one)` is `OPEN` at line 11.

What changes when B asks again at line 14? In the
[offline glossary](#offline-reference) under **count → Trial judgments**,
the two entries agree in **Phrase** (`B ? one will`) and **Reading**
(`will=personal`) but differ in **Documents**. B has added the Cairo
agreement (`2014`), whose [direct grant from §8](../../sources/07-wills/case.json#L34-L39)
makes the answer `SUPPORTED`. The English phrase “one will” belongs
to the hypothetical exchange. Neither mapping transcribes it.

### Can the same answer have different grounds?

On the editors’ reading, both Leo and Cyril support the claim
that the Word suffered in the flesh. Can we cite each of them
directly for that claim?

In Letter 28, V, opening paragraph (`Leo28`), Leo says of the Son
*crucifixus dicitur*, “is said to have been crucified” (`leo-cross`
in the [catalog](../../sources/catalog.json#L126-L155)). The [direct grant](../../sources/04-ephesus/case.json)
`crucified(word,human)` records two editorial choices. The first
place identifies the Son as the Word. The second draws on Leo’s
contrast with divinity to say he was crucified in his humanity.

The rule **cross** lets us infer suffering in the flesh from
crucifixion in the flesh. In `suffered(word,human)` the two places
still tell us who suffered and in what respect.

From Leo’s grant, **Predicate crucified** leads to **1 · Person**
and **2 · Nature**. Below them, **cross** leads to the rule whose
conclusion links to `suffered(word,human)`. Under **suffered**,
Leo’s derived claim sits beside a direct grant for `Cyril12`
(*Twelve Anathemas*, 12). In `cyril-cross` we can read the words
for suffering in the flesh, *παθόντα σαρκὶ*. We take the confession
Cyril requires as grounds for recording suffering directly.

For Leo the force of “is said” matters. On a [reading of Leo as reporting the words alone](../../sources/04-ephesus/README.md#god-suffered),
we would withhold the crucifixion premise, leaving suffering `OPEN`.
Taking suffering itself as a direct assertion would preserve the
answer and change the proof.

## Offline reference

From the repository root, use Python 3.10 or newer with the standard
library. The first command builds the entire searchable glossary
before writing UTF-8 HTML to standard output. The second runs the
glossary tests.

The shell opens `glossary.html` before Python starts, so a
failed run can empty an existing file. Choose a new filename to keep
an earlier copy.

```sh
python3.12 -B -m casaubon.glossary > glossary.html
python3.12 -B -m unittest tests.test_glossary
```

The page works without JavaScript or network access. Use Browser Find
for vocabulary or Greek and Latin phrases. Tab moves between links
and controls, Enter follows links, and Enter or Space toggles lists
such as the rules under **count**. Edition addresses are plain text.
Regenerate the page after changing the signature, mappings, transcripts,
catalog, or rules.

If the glossary fails to build, the diagnostic tells you how far
the command got. It checks arguments before loading cases, so
`--help` works even with a broken registry. Unsupported arguments
exit with status 2. Input checks then proceed in order.

1. The **case registry** checks for transcripts before reading any moves.
   If `sources/07-wills/dialogue.txt` is absent, the diagnostic names
   `07-wills/case.json` and says `missing dialogue.txt`.
2. Rendering checks the catalog before replay. Listing
   `suffered(word,human)` as a direct grant of `Leo28` fails even
   though **cross** proves it. The diagnostic identifies the entry.
3. Replay reports a misspelled reading by filename and line number.
   Invalid UTF-8 prevents line numbering, so the diagnostic gives
   the filename (for example, `07-wills/dialogue.txt`) and the
   decoder’s byte position.

The command reports the first input error (`ValueError` or `OSError`)
on standard error and exits with status 1 without HTML or a traceback.
This handling ends before the final write to standard output.

To obtain the same HTML as a Python string, use `render()`.
Importing `render` alone leaves the registry unloaded. If discovery
or rendering fails, the call propagates the original `ValueError`
or `OSError`, including `UnicodeDecodeError` for an undecodable
transcript.

```python
from casaubon.glossary import render
page = render()
```

To check B’s first question with the council alone, give B the
personal reading of *will*. The answer should be `OPEN`. Replacing
the last line with `B ? count(personalwills,one)` gives the same
formula and verdict. Only the phrase needs B’s choice of meaning.

```sh
python3.12 -B dialogue.py <<'EOF'
use 681
B read will personal
B ? one will
EOF
```

The glossary makes the same distinction in **Trial judgments**,
where it draws its rows from the registered transcripts. **Phrase**
omits comments and **Reading** gives the speaker’s choice at that
turn. An explicit formula carries no reading even if the speaker
chose one.

When a speaker uses a phrase to make a commitment, the glossary
first shows what followed from the premises available beforehand.
If the commitment produces a clash, a separate row shows it with
the updated premises. Ambiguous questions and reports produce no
judgment rows.

The first two commands reproduce the table one phrase at a time,
keeping witnesses separate. The next two show how Leo and Cyril
each support suffering in the flesh. The last two check what the
council alone says about one personal will and what Gregory’s
Letter 101 alone says about the healing of the intellect.

```sh
python3.12 -B -m casaubon.readings 'one hypostasis' 362 Tert25
python3.12 -B -m casaubon.readings 'three hypostases' 362 Tert25
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon source 681 'count(personalwills,one)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
```

## Scope

How much can we learn from the absence of an example? The page
lists every [declared sort, term, predicate, and ground rule](../../casaubon/corpus.py).
A document’s **closure** consists of its grants and everything the
rules yield from them. The glossary marks a term or predicate as
unused if it appears in no single-document closure. It flags sorts
without argument positions separately. The page enumerates no
further combinations of arguments or documents.

Each predicate entry tells us how many arguments it takes and
which sort belongs in each position. Positions start at one,
even when a sort repeats. The parser checks the standard spelling
of each affirmation or denial. For instance, `fusion` says that
divinity and humanity blend beyond distinction. It takes no
arguments (arity zero), so its denial is `!fusion`, without
parentheses.

For each document the glossary keeps one proof per sign, preferring
direct grants. That is why we see Cyril’s direct grant of suffering
even though his grant of crucifixion would also let us infer it.
Derived claims link back to their premises. A transcription link
requires an exact match on document and signed grant, and an
excerpt may illustrate only part of a mapping. Missing links add
no premises. External editions were not consulted.

**Trial judgments** replay the [dialogues](../dialogues/README.md),
including checks before commitment, clashes, and pooled questions.
Pooling lets speakers combine premises. The table above keeps the
witnesses separate. Speakers can also introduce assumptions of
their own.

For example, no document alone yields either an affirmation or a
denial of `healed(intellect)`. Why, then, does **healed** have trial
judgments? In the [Gregory trial](../../sources/12-gregory/dialogue.txt),
Reader accepts that healing requires Christ to have taken on a human
mind (`requires(intellect)`) and that the intellect is healed
(`healed(intellect)`). Reader then temporarily denies that Christ
took on a human mind (`!mind(word)`). Given the requirement, the
rule `healing` now yields `!healed(intellect)`. Reader still affirms
that the intellect is healed, so the answer is `BOTH`.

The other speaker, Author, relies on Gregory’s Letter 101
(`Gregory101`) alone. The fragment grants the requirement and
affirms that Christ took on a human mind. Meeting a requirement
for healing does not establish that the intellect is healed.
Neither healing nor its denial follows from that fragment under
these rules, so Author’s answer is `OPEN`.

Reader’s clash shows why a denial alone cannot establish that
the answer is `OPPOSED`. In the [Alexandrian exchange](../../sources/02-hypostasis/dialogue.txt#L13),
Lucian asks about “one hypostasis” in the sense of one person.
The [certificate](../../agda/Sessions.agda#L195-L214) derives the signed
denial from the count of three persons. To establish `OPPOSED` it
also gives a separate constructive proof that no derivation of the
affirmation exists in Lucian’s context.

Forward closure and backward proof search share premises and rules.
The glossary creates no certificates. [Agda](../../agda/README.md#what-the-check-establishes)
checks proofs against the emitted contexts. Our reason for reading
“one hypostasis” as one essence still comes from the speakers’
explanation in §6.
