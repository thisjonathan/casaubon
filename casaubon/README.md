# Casaubon in Python

[The type system](../docs/language.md) · [History](../docs/history.md) · [Research guides](../docs/README.md) · [Command reference](../docs/cli/README.md)

When two readers give different answers to the same question, it
helps to know whether they disagree about the evidence or about
what the question means. The phrase **“one will”** gives us a way
to separate the two possibilities.

For example, one reader may be counting natural faculties while another asks
how many wills belong to the person who acts. We can isolate the effect of this
choice by asking both readers to interpret the same text from the council of
681. Once we know how far the council’s words take us, we can keep the personal
reading and ask what a later text adds.

Here is how that comparison works in Python. The [language
package](language/__init__.py) gives the two readings distinct names. The
[interpreter](dialogue.py) uses those names to ask which claims a passage
supports. The example runs from the project root with Python 3.10 or later and
the standard library.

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

Both readings are well formed, but the council’s clauses count only natural
faculties. They rule out a count of one on that reading and leave the personal
count open. The Cairo agreement of 2014 supplies the personal count. The [study
of the wills](../docs/studies/07-wills.md) explains why the distinction
matters.

Sometimes the difficulty lies in deciding which statements we can
read together. In the [Genesis study](../docs/history/divine-plurals.md#what-did-the-visitors-hear),
Rabbi Samlai addresses his visitors and his students in turn. By
recording [the replies separately](plurals.py), we can [compare what
each explains](../tests/test_warrant_adequacy.py) with what we might
conclude from a summary of the whole conversation.

[Closure and observations](../docs/research/theory.md) gives the
mathematical account of these choices. It connects [the rules and
the premises they require](theory.py) with the question of [what a
count depends on](counting.py). The [reception experiment](reception.py)
uses the same method with its own rules to compare [four readings
of Cyril](../docs/history/command-and-touch.md). These experiments
leave the interpreter and the reference cases unchanged.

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
checking a transcript, reproducing generated files, and checking a proof.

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
