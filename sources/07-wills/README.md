# Can Christ have both one will and two?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

At [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm), read the *Exposition of faith* immediately after its summary of the five previous synods. The council distinguishes two natural wills and two natural principles of activity. The human will follows the divine. Their agreement preserves their distinction.

Now read the [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision (2014), §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5). Each nature has its own will and energy. The single acting subject has one personal will. The second source introduces a distinction that the selected council clauses leave open.

| Reading | Formula | Evidence |
| --- | --- | --- |
| One natural will (monothelitism) | `count(naturalwills,one)` | Opposed by the count of two in 681 |
| One natural activity (monoenergism) | `count(operations,one)` | Opposed by a separate count in 681 |
| Agreement of the wills | `concord` and `!opposition` | Both premises in 681 |
| One personal will | `count(personalwills,one)` | Supported by 2014 §8 |

The [exchange with Macarius of Antioch](../../docs/research/first-reading.md#would-the-same-solution-work-for-christs-will)
puts a historical objection beside the modern distinction. It uses
the reply in session VIII as a separate trial. The registered
dialogue below draws on the council’s definition and the Cairo
statement.

## Run

From this directory run `python3 ../../dialogue.py dialogue.txt`. From the repository root run `python3 -m casaubon run 07`.

Watch the same question, `one will`. It starts **AMBIGUOUS**. A chooses the natural reading and gets **OPPOSED**. B chooses the personal reading and gets **OPEN**. Once B adds the 2014 text, B gets **SUPPORTED**. Importing the modern vocabulary into the council itself would obscure the change of evidence.

## Try removing one witness

Append these lines to a copy of the transcript.

```text
B uses none
B ? one will
B ? count(naturalwills,two)
```

B loses the supplementary document and keeps the shared one. The personal count returns to **OPEN** while the natural count remains **SUPPORTED**.
