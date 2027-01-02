# Can Christ have both one will and two?

[Source index](../README.md) · [Source mapping](case.json) · [Transcript](dialogue.txt)

The *Exposition of faith* at [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm) distinguishes two natural wills and two natural principles of activity just after its summary of the five previous synods. The council says that Christ’s human will follows his divine will. The two wills remain distinct even where they agree.

How many wills would we attribute to the person who acts? The [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision (2014), §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5) gives each nature its own will and energy while attributing one personal will to the single acting subject. We can now ask two questions where the selected council clauses answer only one.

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

The question `one will` starts out **AMBIGUOUS**. A asks about a natural will and gets **OPPOSED** because the council counts two. B asks about a personal will and gets **OPEN**. When B adds the 2014 text, the answer becomes **SUPPORTED**. Treating the modern distinction as part of the council’s own vocabulary would conceal which text supplied the answer.

## Try removing one witness

Which answer depends on the 2014 Cairo statement? At the end of a copy of the transcript, we can remove that statement from B’s evidence while keeping the definition of Constantinople III.

```text
B uses none
B ? one will
B ? count(naturalwills,two)
```

B loses the supplementary document and keeps the shared one. The personal count returns to **OPEN** while the natural count remains **SUPPORTED**.
