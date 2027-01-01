# From a passage to a typed question

At Alexandria in 362, one party spoke of **three hypostases** and
the other of “one hypostasis”. How could each accept the other’s
explanation? In the [local account of the *Tomus ad Antiochenos*](../../sources/02-hypostasis/README.md),
the bishops ask what each party counts. The speakers in §5 count
the Father, Son and Holy Spirit as three distinct persons, or
personal subsistences. Those in §6 count the one divine essence
they share.

For the two senses of the Greek word *hypostasis*, see the
[reader’s glossary of theology](theology.md), which also explains
*Theotokos* and *fusion*. In a Casaubon formula the label
**`hypostases` always counts persons**. So `count(hypostases,one)`
would say *there is exactly one person*. The speakers in §6 use
“one hypostasis” to say *there is exactly one essence*, which
we write `count(essences,one)`.

The [Alexandrian mapping](../../sources/02-hypostasis/case.json#L7-L11)
records this claim and `count(hypostases,three)` as separate **grants**,
claims the editor attributes directly to the passage. Whether each
party also adopted the other’s count is less clear. For `362` we have
a local summary and mapping but no Greek transcription in the catalog.

## Follow the evidence

The [guide to the type system](../language.md) explains what can
fill each place in a formula. In `count(Axis,Number)`, the first
place tells us what we count (the **axis**) and the second gives
the total. The [offline glossary](#offline-reference) lists the
possible entries under their types, or **sorts**. Under **Sorts → Number**,
the link **count · 2** shows where `one`, `two` and `three` fit
in the predicate `count`. Follow **1 · Axis** to see the choices
for the first place.

What if both parties meant persons? Since `essences` and
`hypostases` both pass the type check for the first place, we can
try that reading simply by replacing `essences` with `hypostases`
and keeping `one`. The [dialogue readings](../../casaubon/dialogue.py#L33-L38)
let us test both senses of each phrase against Alexandria (`362`)
and Tertullian (`Tert25`) separately.

| Phrase | Reading | Typed question | `362` | `Tert25` |
| --- | --- | --- | --- | --- |
| `one hypostasis` | `essence` | `count(essences,one)` | SUPPORTED | SUPPORTED |
| `one hypostasis` | `person` | `count(hypostases,one)` | OPPOSED | OPEN |
| `three hypostases` | `essence` | `count(essences,three)` | OPPOSED | OPPOSED |
| `three hypostases` | `person` | `count(hypostases,three)` | SUPPORTED | OPEN |

Follow **count · 1** back to the examples to see why the first two
answers differ at Alexandria. Under **Direct · 362**, the grants
for one essence and three persons both cite
“Tomus ad Antiochenos §§5–6, senses agreed”. One essence is given
directly, while the denial of one person follows from three.

Under **Derived · 362**, the `!` marks that denial in
`!count(hypostases,one)`. The entry links to
`hypostasesThreeExcludesOne` and its premise `count(hypostases,three)`.
The [exclusion rule](../../casaubon/corpus.py#L94-L101) rules out rival
totals only on the same axis. The signature `count(Axis,Number)`
alone says nothing about which totals exclude each other.

### What does Tertullian count?

Tertullian actually says *three*. Why, then, is the last answer
`OPEN`? From **Direct · Tert25**, [`tertullian-unity`](../../sources/catalog.json#L271-L284)
leads to *Adversus Praxean* 25.1, a gloss on John 10:30. The Latin
begins *qui tres unum sunt, non unus*. The English gloss supplies
“person” for *unus*. Should we supply *persons* for *tres* as well?

The [mapping](../../sources/02-hypostasis/case.json) takes *ad substantiae unitatem*
(unity of substance) as `count(essences,one)`, the sole grant.
Without a technical label for *tres*, neither a personal count nor
its denial follows from this passage under the rules. Reading *tres*
as three persons would make both personal answers match Alexandria’s.
The [Alexandrian study](../studies/02-hypostasis.md) also tests a
weaker reading. Even if *non unus* denies one person, it leaves
two and three undecided.

### Does agreement on two wills settle the count of one?

In the [wills dialogue](../../sources/07-wills/dialogue.txt), A and B
start with the same clauses of Constantinople III (`681`). Until A
chooses what to count, “one will” is `AMBIGUOUS`. A counts Christ’s
natural capacities to will, human and divine. Since the
[mapping of the Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21)
grants `count(naturalwills,two)`, one natural will is `OPPOSED`.

B counts the will of the person who acts. Although the council
mapping grants one acting subject, no rule turns that into a count
of personal wills. In the [offline glossary](#offline-reference),
**count → Trial judgments** shows `B ? one will` with `will=personal`
at lines 11 and 14. What changes is B’s evidence. At line 11
`count(personalwills,one)` is `OPEN`. By line 14 B has added the
Cairo agreement (`2014`), whose [direct grant from §8](../../sources/07-wills/case.json#L34-L39)
makes it `SUPPORTED`. The English phrase belongs to the hypothetical
exchange. Neither mapping supplies a transcription of those words.

### Can the same answer have different grounds?

In Letter 28, V, opening paragraph (`Leo28`), Leo says of the Son
*crucifixus dicitur*, “is said to have been crucified” (`leo-cross`
in the [catalog](../../sources/catalog.json#L126-L155)). The [direct grant](../../sources/04-ephesus/case.json)
`crucified(word,human)` records two editorial choices. The first
place identifies the Son as the Word. The second draws on Leo’s
contrast with divinity to say he was crucified in his humanity.

Follow **Predicate crucified** from that grant. Below **1 · Person**
and **2 · Nature**, **cross** leads to the rule whose conclusion links
to `suffered(word,human)`. Crucifixion entails suffering, and the two
places still tell us who suffered and in what respect. Under **suffered**,
Leo’s derived claim sits beside a direct grant for `Cyril12`
(*Twelve Anathemas*, 12). In `cyril-cross` we can read the words
for suffering in the flesh, *παθόντα σαρκὶ*.

For Leo the force of “is said” matters. On a [reading of Leo as reporting the words alone](../../sources/04-ephesus/README.md#god-suffered),
we would withhold the crucifixion premise, leaving suffering `OPEN`.
Taking suffering itself as a direct assertion would preserve the
answer and change the proof.

## Offline reference

From the repository root, use Python 3.10 or newer with the standard
library. The first command builds the whole page before writing UTF-8
HTML to standard output. The shell opens `glossary.html` first, so a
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
catalog or rules.

The command checks arguments before loading cases, so `--help` works
even with a broken registry. Unsupported arguments exit with status 2.
Input checks then proceed in order.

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

Importing `render` alone leaves the registry unloaded. Calling
`render()` returns the same HTML as a Python string or propagates
the original `ValueError` or `OSError` from discovery or rendering,
including `UnicodeDecodeError` for an undecodable transcript.

```python
from casaubon.glossary import render
page = render()
```

This short replay isolates B’s first question. Replacing the last line
with `B ? count(personalwills,one)` gives the same formula and verdict.
Only the phrase needs B’s choice of meaning.

```sh
python3.12 -B dialogue.py <<'EOF'
use 681
B read will personal
B ? one will
EOF
```

The glossary draws its rows from the registered transcripts. **Phrase**
shows the command without comments and **Reading** gives the speaker’s
choice at that turn.
An explicit formula carries no reading even if the speaker chose one.
For a phrase commitment the glossary shows the premises available
beforehand, then any clash in a separate row with updated premises.
Ambiguous questions and reports produce no judgment rows.

The first two commands reproduce the table one phrase at a time,
keeping witnesses separate. The rest trace individual questions.

```sh
python3.12 -B -m casaubon.readings 'one hypostasis' 362 Tert25
python3.12 -B -m casaubon.readings 'three hypostases' 362 Tert25
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon source 681 'count(personalwills,one)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
```

## Scope

The page lists every [declared sort, term, predicate and ground rule](../../casaubon/corpus.py).
Positions start at one, even when a sort repeats. The parser checks
the standard spelling of each affirmation or denial. For instance,
`fusion` says that divinity and humanity blend beyond distinction.
It takes no arguments (arity zero), so its denial is `!fusion`,
without parentheses.

A document’s **closure** consists of its grants and everything the
rules yield from them. An unused term or predicate appears in no
single-document closure. Sorts without argument positions are flagged
separately. Each document retains one proof per sign, preferring
direct grants. Derived claims link back to their premises. A transcription
link requires an exact match on document and signed grant, and an
excerpt may illustrate only part of a mapping. Missing links add no
premises. External editions were not consulted. The page enumerates
no further combinations of arguments or documents.

**Trial judgments** replay the [dialogues](../dialogues/README.md),
including checks before commitment, clashes and pooled questions.
Pooling lets speakers combine premises. The table above keeps the
witnesses separate.

Why does **healed** have trial judgments when no document alone yields
either sign? In the [Gregory trial](../../sources/12-gregory/dialogue.txt),
Reader accepts that healing requires Christ to have taken on a human
mind (`requires(intellect)`) and that the intellect is healed
(`healed(intellect)`). Temporarily denying that Christ took on a
human mind (`!mind(word)`) lets the rule `healing` yield
`!healed(intellect)`. Reader now has `BOTH`. Those assumptions belong
to Reader’s trial. For Author with `Gregory101`, the question remains
`OPEN` because neither sign follows from that fragment under these
rules.

In the [Alexandrian exchange](../../sources/02-hypostasis/dialogue.txt#L13),
Lucian’s personal reading of “one hypostasis” gives `OPPOSED`.
The [certificate](../../agda/Sessions.agda#L195-L214) derives the signed
denial from the count of three. Since a denial can coexist with an
affirmation, `OPPOSED` also requires a separate constructive proof
that no derivation of the affirmation exists in Lucian’s context.

Forward closure and backward proof search share premises and rules.
The glossary creates no certificates. [Agda](../../agda/README.md#what-the-check-establishes)
checks proofs against the emitted contexts. Our reason for reading
“one hypostasis” as one essence still comes from the speakers’
explanation in §6.
