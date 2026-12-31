# Does it matter when we settle the meaning of “one will”?

Christ’s human will follows his divine will. If the two agree, can
we speak of “one will”? In the [local account of Constantinople III](../../sources/07-wills/README.md),
the relation of following distinguishes the two. The
[Exposition](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) gives both the count of two
natural wills and their agreement.

In [dialogue 07](../../sources/07-wills/dialogue.txt) A and B deliberately
start from the same council clauses so we can hear what turns on
the meaning of “will”. At first A’s question about “one will” is
AMBIGUOUS. Once A counts the capacities belonging to Christ’s human
and divine natures, the answer is OPPOSED. An [exact count of
two](../../casaubon/corpus.py#L94-L100) rules out one of the same kind.

B asks whether Christ, the one person who acts, has one personal
will. If one acting subject implied one personal will, the council
would already have answered B. Under the [editorial mapping](../../sources/07-wills/case.json)
and rules used here, neither that count nor its denial follows from
these clauses. B’s answer is OPEN until B admits [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`). Then it is SUPPORTED because §8 attributes one personal
will to Christ while retaining both natural wills. I used the local
notes and mappings throughout. I did not consult the linked editions.

Can B set Cairo aside and still ask the question learned from it?
**Clearing the supplementary list leaves B’s reading intact.**
Ending a supposition can undo B’s choice of meaning too.

## What survives the withdrawal?

Suppose A listens as B tries both orders. Each hypothetical trial
starts afresh with `use 681` and `B uses none`, declaring B with
all the council premises, no supplementary books, no local claims
and no reading.

B adds Cairo (`B uses 2014`). If B chooses the personal sense
(`B read will personal`) first, A hears SUPPORTED for “one will”
until B clears Cairo (`B uses none`). If B clears Cairo first,
the phrase remains AMBIGUOUS until B chooses. Either way B ends
with a precise question that the council leaves OPEN.

Choosing a sense tells B what to ask without adding evidence.
Changing the supplementary list leaves the sense alone. At any
nesting depth B can therefore exchange these adjacent moves and
reach the same position. A question between them can still reveal
the order.

Now B begins with A’s reading (`B read will natural`) and takes
Cairo for the sake of argument. Opening a supposition (`push`)
saves the reading and source list before B adds Cairo. Closing it
(`pop`) restores both. If B switches to the personal sense just
**before** closing, the switch lapses with Cairo. B is back to
asking A’s question, `count(naturalwills,one)`, and gets OPPOSED.
If B switches just **after** closing, the new reading stands and
“one will” gets OPEN.

A can check what changed by asking B to spell out the claim.
Whereas `B ? one will` follows the current reading,
`B ? count(personalwills,one)` always asks about the person.
It gives OPEN both times. Exchanging a reading with a `pop` alone
**can never change this explicit answer** here, since both orders
restore the same sources.

## Can the same claim receive different answers?

This time A listens for when B accepts Cairo, inside the supposition
in the first trial and just before it in the second. B asks about
one personal will twice, first through the phrase and then explicitly.

```text
use 681
B uses none
push
B uses 2014
B read will personal
B ? one will
pop
B ? count(personalwills,one)
```

```text
use 681
B uses none
B uses 2014
push
B read will personal
B ? one will
pop
B ? count(personalwills,one)
```

A hears SUPPORTED at the first question in each trial. With the
same reading and sources in force, even the explicit question
would give identical replies inside the supposition. Yet in the
first trial `pop` restores the council alone, leaving the personal
count OPEN. In the second it restores Cairo too, so the count
remains SUPPORTED. Both trials lose the personal reading.
**Spelling out the claim recovers the question even when the
grounds for answering it have gone.**

Omitting the reading and the first question leaves `push`, adoption,
`pop` against adoption, `push`, `pop`, each followed by the explicit
question. The difference survives. It disappears if we also omit
the adoption or the matched opening and closing.

[ExtensionExchange.For](../laws/Conversation.md#can-the-final-verdict-tell-us-who-spoke-first)
shows why two permanent additions to the premises give the same
final verdict in either order. Here moving the adoption across
`push` changes whether it lasts. Agda’s [within](../../agda/Conversation.agda)
explains why a completed supposition contributes no new premises
outside it. What must A remember to predict all future answers
while B still has several suppositions open?

## How long can agreement last?

Of the eight moves we use from the [dialogue language](../dialogues/README.md#commands),
only `pop` requires an open supposition. It restores the most
recently saved pair of settings. Complete trials close every
opening, though A can compare answers along the way.

Together the questions tell A exactly where B stands. The explicit
answer reveals whether Cairo is present. The phrase gives AMBIGUOUS
for no reading, OPPOSED for A’s natural reading and either OPEN or
SUPPORTED for the personal reading.

Compare two trials with equally many suppositions open. Start with
B’s current settings and work back through the saved pairs, newest
first. If the first difference lies k levels down, the shortest way
to hear it takes **k pops and one question**. Each return uncovers
one pair. Before k returns, the same moves on both sides
can only expose equal settings, overwrite them alike or save equal
copies. No earlier question can distinguish the trials. If every
pair agrees, every legal continuation preserves agreement. We
count moves through the first differing answer and allow any
remaining suppositions to close afterwards.

The [offline check](../../tests/test_inquiry_question_order.py) explores
every reachable stack of settings through depth two until no new
stack appears. It groups stacks by current answers, then twice
subdivides each group according to what each legal move reveals.

We can count the stacks independently. Among n pairs, from oldest
to current, all unset readings must come first. Once B chooses,
a later choice can replace that reading but cannot erase it deeper
in the stack. With one resolved reading there are two choices,
with two there are four, and so on. Including the single way to
leave all readings unset gives $2^{n+1}-1$ possibilities. Cairo
can be present or absent at each level independently. B can make
each choice before saving it, so all $2^n(2^{n+1}-1)$ stacks occur.
The last three columns count unordered pairs of distinct stacks
by the fewest moves needed before the decisive question.

| Depth | States | 0 | 1 | 2 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | 15 | 0 | 0 |
| 1 | 28 | 316 | 62 | 0 |
| 2 | 120 | 5616 | 1272 | 252 |

At depth two, 1,272 pairs agree now but separate on the first
return. In another 252 even the first return leaves both answers
alike. A record of the [active scope](../dialogue/README.md) alone
would lose the distinction in both groups. In the second, even
keeping the most recent saved pair would fall short.

The argument works at any finite depth for these moves and relies
on these witnesses making both settings observable. It excludes
commitments, other books, proof origins and transcript history.
A can discover whether B still has Cairo to cite. The council’s
account of concord supplies no personal count in either order.

The test runs offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_question_order
```
