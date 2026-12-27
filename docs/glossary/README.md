# From a passage to a typed question

The [reader’s glossary of theology](theology.md) explains terms such
as *hypostasis*, *Theotokos* and *fusion* in everyday language.
This guide follows those terms into Casaubon’s formal vocabulary.

At Alexandria in 362, one party spoke of **three hypostases**, the other
of **one hypostasis**. In the [local account of the *Tomus ad Antiochenos*](../../sources/02-hypostasis/README.md),
the speakers in §5 count personal subsistences. Those in §6 count the
essence they share. What would happen if both parties meant persons?

The number in “one hypostasis” would stay the same. The first argument
of `count` would change. In the [Alexandrian mapping](../../sources/02-hypostasis/case.json#L7-L11)
(`362`), **one essence and three personal subsistences are separate
grants**. Three personal subsistences rule out one on that same axis.

## Follow the evidence

In the [offline glossary](#offline-reference), **Sorts → Number** lists
`one`, `two` and `three`. Its **count · 2** link leads to the predicate
signature `count(Axis,Number)`. The link **1 · Axis** shows what
can fill the first place, including `essences` and `hypostases`.
**count · 1** leads back to the signed examples. Under **Direct · 362**
both counts have the same locator, “Tomus ad Antiochenos §§5–6, senses agreed”.

Which axis does *hypostasis* name? Both pass the [type check](../language.md).
The [dialogue readings](../../casaubon/dialogue.py#L33-L38) give the
phrase a definite meaning before either witness is asked.

| Phrase | Reading | Typed question | `362` | `Tert25` |
| --- | --- | --- | --- | --- |
| `one hypostasis` | `essence` | `count(essences,one)` | SUPPORTED | SUPPORTED |
| `one hypostasis` | `person` | `count(hypostases,one)` | OPPOSED | OPEN |
| `three hypostases` | `essence` | `count(essences,three)` | OPPOSED | OPPOSED |
| `three hypostases` | `person` | `count(hypostases,three)` | SUPPORTED | OPEN |

The **Derived · 362** entry for `!count(hypostases,one)` links to
`hypostasesThreeExcludesOne` and back to its premise
`count(hypostases,three)`. The [exclusion rule](../../casaubon/corpus.py#L94-L101)
keeps the axis fixed. The signature alone says nothing about which
numbers exclude each other.

### What does Tertullian count?

The glossary link from **Direct · Tert25** to
[`tertullian-unity`](../../sources/catalog.json#L271-L284) leads to
*Adversus Praxean* 25.1, a gloss on John 10:30. The Latin begins
*qui tres unum sunt, non unus*. The English gloss supplies “person”
for *unus*. The [mapping](../../sources/02-hypostasis/case.json) takes
*ad substantiae unitatem* as `count(essences,one)`, the sole grant.
It leaves *tres* without a technical label. The evidence for `362`
is a local summary and mapping. There is no Greek transcription for
that key in the catalog.

Taking *tres* to count personal subsistences would make the two
personal answers match Alexandria’s. The [Alexandrian study](../studies/02-hypostasis.md)
tests that proposal against a weaker one. Denying one person still
leaves two and three undecided.

### Does agreement on two wills settle the count of one?

In the [wills dialogue](../../sources/07-wills/dialogue.txt), A and B
both ask about “one will” on the strength of Constantinople III (`681`).
The [mapping of the Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21)
grants `count(naturalwills,two)`. That count rules out one natural will,
so A’s question meets with opposition. B counts the will of the acting
subject. Even though the council mapping grants one subject, no rule
turns that grant into a count of personal wills.

In the [offline glossary](#offline-reference), **count → Trial judgments**
shows `B ? one will` with `will=personal` at both lines 11 and 14.
What changes between them is the evidence for `count(personalwills,one)`.
The question stays `OPEN` under `681` alone. When B adds Cairo (`2014`),
the [direct grant from §8](../../sources/07-wills/case.json#L34-L39)
makes it `SUPPORTED`. The English phrase belongs to the hypothetical
exchange. Neither mapping supplies a transcription of those words.

### Can the same answer have different grounds?

In the [catalog](../../sources/catalog.json#L126-L155), *crucifixus dicitur*
occurs in `leo-cross` (`Leo28`, Letter 28, V, opening paragraph). The
gloss says “is said to have been crucified”. The editor identifies the
Son with the Word and takes the human respect from Leo’s contrast.
The [direct grant](../../sources/04-ephesus/case.json) is
`crucified(word,human)`.

In the glossary, that grant links to **Predicate crucified**. After
**1 · Person** and **2 · Nature**, **cross** leads to the rule whose
conclusion links to `suffered(word,human)`. The same two sorts occur
in the same order. Under **suffered**, Leo’s derived example sits
alongside a direct grant for `Cyril12` (*Twelve Anathemas*, 12).
The link `cyril-cross` gives the Greek, including *παθόντα σαρκὶ*.

On a [reading of Leo as reporting the words alone](../../sources/04-ephesus/README.md#god-suffered),
withholding the crucifixion premise would leave suffering `OPEN`.
Taking suffering itself as a direct assertion would preserve the
answer and change the proof.

## Offline reference

These examples run from the repository root with Python 3.10 or newer
and the standard library. The first command builds the entire page
before writing UTF-8 HTML to standard output.

```sh
python3.12 -B -m casaubon.glossary > glossary.html
python3.12 -B -m unittest tests.test_glossary
```

The command checks arguments before loading any cases, so `--help`
works even with a broken registry. Unsupported arguments exit with
status 2. At startup the **case registry** checks that each case has
a transcript. If `sources/07-wills/dialogue.txt` is missing, the
diagnostic names `07-wills/case.json` to identify the case and says
`missing dialogue.txt`. No moves have been read at this point.

During rendering, the glossary checks the catalog before replaying
the transcripts. A catalog entry that lists `suffered(word,human)` as a
direct grant of `Leo28` fails even though the rule **cross** proves it.
The diagnostic identifies the catalog entry. Once the mapping is
correct, a misspelled reading in a dialogue will surface with its
filename and line number. If the transcript contains invalid UTF-8,
the command names the file (for example, `07-wills/dialogue.txt`) and
reports the decoder’s byte position. Decoding precedes line numbering.

At either stage the command reports the first input error
(`ValueError` or `OSError`) on standard error and exits with status 1
without writing HTML or printing a traceback. This handling ends
before the command writes the completed page to standard output.

The shell opens `glossary.html` for redirection before Python starts,
so even a failed run can empty an existing file. To keep an earlier
copy, redirect to a new filename.

The page works without JavaScript or network access. Browser Find
searches the vocabulary and Greek or Latin phrases. Tab moves between
links and controls, Enter follows a link, and Enter or Space toggles
a disclosure such as the rule lists under **count**. Edition addresses
are plain text. Changes to the signature, mappings, transcripts, catalog
or rules appear on regeneration. Importing `render` alone does not
load the registry. Python callers get the same HTML as a string.
If discovery or rendering fails, `render()` propagates the original
`ValueError` or `OSError`, including the original `UnicodeDecodeError`
for a transcript that fails to decode.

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
shows the command without comments and **Reading** gives the sense in
force for that speaker at that turn. An explicit formula carries no
reading even when the speaker has chosen one. A phrase commitment shows
the premises available before the commitment. Any resulting clash has
its own row with the updated premises. Ambiguous questions and reports
produce no judgment rows.

The first two commands below reproduce the table one phrase at a time.
Each witness supplies its own premises. The remaining commands trace
individual questions.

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
Positions start at one, even for repeated sorts. The parser checks
canonical signed formulas. For a predicate of arity zero such as
`fusion`, the signed denial is `!fusion`, without parentheses.
An unused term or predicate occurs in no single-document closure.
Sorts without argument positions are flagged separately.

Each document retains one proof per sign, with direct grants first.
Derived premises link back to their grounds. Only an exact match on
document and signed grant links to a transcription. An excerpt can
illustrate just part of a mapping. Missing links add no premises.
External editions were not consulted. The page enumerates no further
combinations of arguments or documents.

**Trial judgments** replay the [dialogues](../dialogues/README.md),
including checks before commitment, clashes and pooled questions.
Pooling can combine premises across speakers. The table above keeps
witnesses separate. Under **healed**, no document alone yields either
sign. The rule `healing` still has a conclusion. In the
[Gregory trial](../../sources/12-gregory/dialogue.txt), Reader already
accepts `requires(intellect)` and `healed(intellect)`. Temporarily adding
`!mind(word)` yields `!healed(intellect)`, giving `BOTH`. Author’s question
with `Gregory101` remains `OPEN`. Hypothetical commitments belong to
their speakers and contexts.

`OPEN` means neither sign follows in the selected fragment with this
vocabulary and these rules. In the [Alexandrian exchange](../../sources/02-hypostasis/dialogue.txt#L13),
Lucian’s personal reading gives `OPPOSED`. The [certificate](../../agda/Sessions.agda#L195-L214)
separates the signed denial from a constructive proof that no derivation
of the affirmation exists. Forward closure and backward proof search
share inputs. The glossary creates no certificates.
[Agda](../../agda/README.md#what-the-check-establishes) checks the emitted
contexts. The historical reading remains a question for the reader.
