# Which premise has gone missing from Cyril’s argument?

[Investigations](README.md) · [Ephesus](../studies/04-ephesus.md) · [Executable check](../../tests/test_inquiry_grant_bundles.py)

In the closing explanation of *Theotokos* in his second letter to
Nestorius, Cyril denies that the Word’s divinity took its beginning
from Mary. The [indexed Greek excerpt and local gloss](../../sources/catalog.json#L95-L109)
at `cyril-birth` give the phrase τὴν ἀρχὴν τοῦ εἶναι this force.
Yet the [editor of the argument](../../sources/README.md#where-the-interpretation-enters)
records the denial and leaves the title itself to be proved. What
could a reader learn from that decision if the editor’s list of
premises were damaged?

Suppose exactly one premise is missing and the reader has only the
answers obtained **after** its loss. Recording the title directly
looks harmless. Before the loss, every question receives the same
answer either way. Yet if the editor grants the title, the dialogue
cannot tell us whether the missing premise affirmed the Word’s
divinity, the union or the count of one subject. Requiring a proof
of the title singles out the missing divinity premise.

## What did the reader keep?

The witness is `431` alone. The [case mapping](../../sources/04-ephesus/case.json#L4-L23)
draws on a wider reading of Cyril than the indexed clause, which
supplies only O below. The [case notes](../../sources/04-ephesus/README.md)
locate suffering in §2. The links to [Early Church Texts](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and the [Ephesus collection](https://www.papalencyclicals.net/councils/ecum03.htm)
identify the sources. Neither external edition was consulted.

| Passage | Direct grants in the registered reading |
| --- | --- |
| Union and birth | I `sameperson(child,word)`, G `god(word)`, B `born(child,mary,human)`, D `!born(word,mary,divine)`, O `!originates(mary,divine)`, U `union` |
| Suffering | S `suffered(child,human)`, F `!suffered(word,divine)` |
| One Son | C `count(subjects,one)` |

The distinction between D and O matters. Denying a birth in the
divine respect and denying that Mary gave divinity its beginning
answer different questions. The [rules](../../casaubon/corpus.py#L68-L77)
instead carry I and B to the Word’s **human** birth,
`born(word,mary,human)`. That birth with G establishes
`theotokos(mary)`. The same I with S establishes
`suffered(word,human)`. In the rival trial the editor also grants
the title outright and keeps it through all nine omissions. The
reader knows which convention applies. Neither trial borrows
premises from the reply or the later declaration.

Two records of the answers might survive. The **phrase record** covers
all sixteen readings of the seven [registered phrases](../../casaubon/dialogue.py#L53-L62).
The two nature phrases repeat three questions, leaving thirteen
distinct claims. Before any loss only “God suffered” receives a
settled answer, SUPPORTED in the flesh and OPPOSED in divinity.
Removing I or S makes the first answer OPEN, while removing F makes
the second OPEN. The other six omissions leave the entire record intact.

The **dialogue record** keeps the six judgments of speaker C in
[case 04](../../sources/04-ephesus/dialogue.txt). At baseline the
denial F, the Word’s human birth, the title and his human suffering
are supported. Divine origin from Mary and divine birth are opposed.
As in the [rule study](minimal-rule-set.md), we ask again about the
conclusions of successful rule applications even if the rule would
now be blocked. A report of missing premises would give away more
than the verdict. Ambiguity and a type error supply no verdict at all.

## How much does the title reveal?

Each letter below names the omitted grant. Letters grouped together
give identical answers throughout the indicated record. A fixed list
must distinguish all nine possibilities in conjunction with that
record. An adaptive reader sees the record first and can choose each
further question in light of previous answers. Both costs count only
extra questions, with the longest path charged for adaptation.

| Title | Record | Classes | Fixed minimum | Minimum lists (unordered) | Adaptive minimum |
| --- | --- | --- | ---: | ---: | ---: |
| Inferred | Phrases | BCDGOU / F / IS | 5 | 43 | 4 |
| Inferred | Dialogue | B / CU / D / F / G / I / O / S | 1 | 4 | 1 |
| Direct | Phrases | BCDGOU / F / IS | 5 | 13 | 5 |
| Direct | Dialogue | B / CGU / D / F / I / O / S | 2 | 7 | 2 |

Why does the dialogue nearly settle the question? When the Word’s
human birth disappears, losing I also costs the attribution of
suffering, whereas losing B spares it. Losing G alone costs the title
while preserving the birth. Once the title is guaranteed, this last
change disappears. The reader must then separate G, U and C. Only
questions about the Word’s divinity, union or the number of subjects
separate them, each isolating one omission. Any two of these three
topics suffice. With the title inferred, only U and C remain tied,
so `union` alone suffices, as does any of the three subject counts
because one excludes both two and three.

The identical phrase partitions conceal a different advantage.
Among I and S, asking about the Word’s human birth distinguishes
the omissions in one step under either convention. Among the six
unchanged records, however, the inferred title disappears for
**either B or G**. If it disappears, asking about the birth separates
those two. If it survives, three individual checks suffice among
C, D, O and U. Granting the title directly takes away the one
question that could isolate a pair within the six.

## Why the savings have a limit

The [selection criterion](../../agda/Manifestation.agda) of
`ContextRestriction.criterion` applies with omissions as origins
and questions as contexts. A selection preserves every answer exactly
when a tie on it forces agreement everywhere. Here each omitted grant
can itself be queried and has no replacement proof. Full answers
therefore identify the omission. The [study of minimal questions](minimal-questions.md)
varies the witness to recover a reading. Fixing the witness and
recovering a premise instead lets us say why a particular proof
can save a question.

For a sign present initially, its loss occurs exactly when the omitted
grant occurs in every proof. Indeed, any proof avoiding that grant
survives, and deletion cannot create a proof. In these trials each
atom initially has at most one sign, so the only possible change is
to OPEN, meaning neither sign follows in this fragment. A signed
denial is evidence in its own right. A constructive proof that a
derivation is impossible is a separate matter.

Consider a class of k ≥ 4 tied omissions. Suppose every omission can
be singled out by a question and the only other available split
isolates one particular pair. A fixed list needs **k − 1** questions. Without
the pair each test can eliminate just one candidate along the path
that avoids all singled-out cases. With the pair on the list, one
further test must separate its members and at least k − 3 must
separate the complement. Testing k − 1 singletons always suffices.
An adaptive reader can start with the pair and finish in
1 + max(1, k − 3) = **k − 2**. Even a reader told in advance that
one specified member of the pair is ruled out would face k − 1 cases
and only singleton tests. That gives the matching lower bound.
Without the pair even adaptation takes k − 1.

At `431` the only consequences beyond the nine grants are the three
inferences above and the two excluded subject counts. This exhausts
the possible splits. For the six, the birth tests B alone and the
title is the only possible pair test. Five fixed questions suffice
even across classes because the birth also divides I from S.
One such list asks about the Word’s human birth, G, D, O and U.

The difference between 13 and 43 lists tells us how often the
title can do double duty. Without the title a minimum list must
use the Word’s birth to separate I and S, since asking directly
about I or S would tell us nothing about the six. Four
of G, D, O, U and C must then be tested. There is one way to omit
C and twelve ways to include it, since each of four other omissions
can be left untested and any of three counts will do.

The inferred title itself separates I and S. On lists that include
it, the reader can distinguish B from G by asking about the Word’s
divinity or by asking about the human birth with either the child
or the Word as subject. Testing three of C, D, O and U admits
1 + 3 × 3 choices. This gives 30 additional lists. What the editor
gains by reconstructing the title is a way to question the grounds
of the argument even when the surviving answers concern suffering.
Neither convention alters Cyril’s denial about the origin of divinity.

## Offline check

The [test](../../tests/test_inquiry_grant_bundles.py) compares forward
closure with the intersection of necessary premises over alternative
proofs. It checks all 436 ground atoms, covering 872 signed questions
since reversing a question swaps its two evidence bits. Lists count
each atom once. After discarding constant and already recorded
questions, it exhausts each list size through the first successful
size and minimizes worst depth over all proper splits recursively.
The results concern truthful verdicts under one omission. They do
not cover whole passage losses or changing the rules. The
[Agda sessions](../../agda/Sessions.agda#L366-L438) check the original
emitted contexts. The omission trials and decision costs are Python
calculations.

```sh
python3.12 -B -m unittest tests.test_inquiry_grant_bundles
```
