# Casaubon in Python

[The type system](../docs/language.md) · [History](../docs/history.md) · [Research guides](../docs/README.md) · [Command reference](../docs/cli/README.md)

The [Genesis study](../docs/history/divine-plurals.md#what-did-the-visitors-hear)
offers a short example of how a historical question becomes a test.
[The two replies](plurals.py) distinguish Samlai’s visitors from
his students. [The experiment](../tests/test_warrant_adequacy.py)
first asks what each reply explains, then combines them and asks
what a summary of the conversation would conceal.

[Closure and observations](../docs/research/theory.md) connects the
[rule audit, residual supports and editorial compatibility](theory.py)
with [relative counts](counting.py). These experiments use the current
case mappings without changing the interpreter. The [reception
experiment](reception.py) uses the same support calculation with local
rules to compare [four readings of Cyril](../docs/history/command-and-touch.md).

The shortest route through the code follows one question. **What does
“one will” count?** The [language package](language/__init__.py) exposes
the names, types and possible readings. The [interpreter](dialogue.py)
asks which of those claims a speaker can support.

```python
from casaubon.language import parse_claim, parse_phrase
from casaubon.dialogue import close, status

phrase = parse_phrase("one will")
natural = phrase.readings["natural"]
personal = phrase.readings["personal"]
assert natural == parse_claim("count(naturalwills,one)")
assert personal == parse_claim("count(personalwills,one)")
assert [term.sort for term in natural.atom.args] == ["Axis", "Number"]

council = close(["681"])
assert status(council, str(natural)) == "opposed"
assert status(council, str(personal)) == "open"
assert status(close(["2014"]), str(personal)) == "supported"
```

Both readings pass the same type check. Only the first asks about the
faculties that the council counts. The [study of the wills](../docs/studies/07-wills.md)
explains the historical stakes. The code above runs from the project root
with Python 3.10 or later and the standard library.

## Where a change belongs

| Question | Starting point | Related modules |
| --- | --- | --- |
| What can a claim say? | [Vocabulary and rules](corpus.py) | [Typed terms and errors](terms.py) · [Phrase readings](language/phrases.py) · [Rule validation](rulecheck.py) |
| What evidence is available? | [Case and document registry](registry.py) | [Passages](catalog.py) · [Text matching](matching.py) · [John](library.py) · [Patristic texts](patristics.py) |
| How does a speaker get an answer? | [Session, elaboration and closure](dialogue.py) | [Changing a reading](language/comparison.py) · [Reading tables](readings.py) · [Transcript checks](lint.py) · [Turns](timeline.py) · [Transcript differences](dialogue_diff.py) |
| What would change the answer? | [Separate closures](compare.py) | [Supporting sets](supports.py) · [Conflicts](conflicts.py) · [Additions](completions.py) · [Withdrawals](retractions.py) · [Rule sensitivity](sensitivity.py) · [Alternative mappings and witness selection](observations.py) |
| Where does the proof come from? | [Backward search and certificates](certify.py) | [Alternative proofs](provenance.py) · [Passage to certificate](crosswalk.py) · [Agda generation](make_cases.py) |
| What structure do models share? | [Finite products and cores](explore.py) | [Checking maps](witness.py) · [Pattern atlas](pattern_atlas.py) |

The type declarations and inference rules in `corpus.py` are shared by the
forward interpreter and the certificate generator. The generator has its
own parser. The [verification guide](../docs/verification.md) distinguishes
checking a transcript, reproducing generated files and checking a proof.

## Interfaces to the same material

| Task | Modules |
| --- | --- |
| Find a command | [Command inventory](commands.py) · [Dispatcher](__main__.py) |
| Read the texts | [Reading desk](reader.py) · [Glossary](glossary.py) · [Source index](index.py) · [Collection](collection.py) |
| Examine an argument | [Replay](replay_html.py) · [Argument map](argument_map.py) · [Proof atlas](atlas.py) |
| Compare editions and mappings | [Bibliography](bibliography.py) · [Collation](collation.py) · [Coverage](coverage.py) · [Edition differences](edition_diff.py) |
| Exchange records | [Staging](staging.py) · [SQLite](catalog_sqlite.py) · [TEI](tei.py) |

The [source files](../sources/README.md) hold the passages and the
editorial grants. A new reading of a passage may require a change there
while leaving the types and rules intact.
