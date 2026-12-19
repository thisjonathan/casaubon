# From a passage to a typed question

From the repository root, use Python 3.10 or newer. Choose a fresh filename
because shell redirection replaces an existing file.

```sh
python3.12 -B -m casaubon.glossary > glossary.html
python3.12 -B -m unittest tests.test_glossary
```

Open the UTF-8 file offline. It needs no JavaScript or network access.
Tab and Enter follow links. Enter or Space toggles a disclosure. Use the
browser’s Find command for a Greek or Latin phrase. Edition addresses are
plain text. Regenerate after changing the signature, mappings, transcripts,
catalog or rules. Python callers can get the same HTML as a string.

```python
from casaubon.glossary import render
page = render()
```

## Follow the evidence

1. Find **crucifixus dicitur** in the [catalog](../../sources/catalog.json)
   transcription `leo-cross` (Leo28, Letter 28, V, opening paragraph).
   Read the local gloss and editorial reading separately. Follow the grant
   `crucified(word,human)` to Leo28’s direct example in [case 04](../../sources/04-ephesus/case.json).
   Press Tab and Enter on **Predicate crucified**. At the predicate heading,
   Tab past **1 · Person** and **2 · Nature** to **cross** and press Enter.
   This rule uses that particular grant as a premise. Follow its conclusion
   `suffered(word,human)` to the predicate. The first argument is a Person,
   the second a Nature. Select either sort to see its terms and other uses.
2. Compare Leo28’s derived example with Cyril12’s direct grant at Twelve
   Anathemas, 12. Follow `cyril-cross` for the Greek. Both witnesses support
   the same question. Recording Leo’s wording as a report alone would
   withhold the crucifixion premise and leave suffering OPEN there.
   [The case guide](../../sources/04-ephesus/README.md#god-suffered) also
   considers treating suffering as direct. That would change the proof.
3. Under **count**, follow position 1 to **Axis** and position 2 to
   **Number**. In [case 07](../../sources/07-wills/case.json), 681 grants
   `count(naturalwills,two)` at “Exposition, natural volitions and action”.
   It yields `!count(naturalwills,one)`. The separate personal question
   `count(personalwills,one)` stays OPEN in 681 and has a direct grant in
   2014 §8. Open the rule lists to inspect exclusions on each axis.
4. **fusion** has arity zero. Copy `!fusion` without parentheses for the
   signed denial. Under **healed**, no document alone supplies either sign.
   The rule **healing** still has a conclusion. Open trial judgments and
   compare the [temporary supposition and Author’s question](../../sources/12-gregory/dialogue.txt)
   about `healed(intellect)`. A hypothetical commitment belongs to its
   speaker and context.

Check individual questions from the repository root.

```sh
python3.12 -B -m casaubon source Leo28 'suffered(word,human)'
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon source 681 'count(personalwills,one)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
```

## Scope

The page lists every [declared sort, term, predicate and ground rule](../../casaubon/corpus.py).
Positions start at one, including repeated sorts. The parser checks canonical
signed formulas. A term or predicate marked unused occurs in no single-document
closure. Sorts without argument positions are flagged separately. Rules may
mention a claim even when no document yields it. The page enumerates no
additional combinations of arguments or documents.

Each document closes independently, retaining one proof per sign with direct
grants first. Follow derived premises back to registry locators. Only exact
document and signed grant matches link to transcriptions. An excerpt can
illustrate part of a mapping. Missing links add no premises. External editions
are unverified. Trial judgments replay the [dialogues](../dialogues/README.md),
including checks before commitment, clashes and pooled questions. Pooling can
combine premises across speakers. Comparing document rows keeps them separate.

OPEN is relative to a fragment, vocabulary and rules. A signed denial differs
from a constructive proof that a derivation is impossible. The reference
creates no certificates. [Agda](../../agda/README.md) checks the judgments in
emitted contexts, leaving the transcription and interpretation to readers.
