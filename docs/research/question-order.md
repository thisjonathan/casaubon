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

When B sets Cairo aside and repeats “one will”, is B still asking
about the person? **Clearing the supplementary list leaves B’s reading intact.**
But if B accepted Cairo only for the sake of argument, ending the
supposition can undo the choice of meaning too. By asking B to put
the personal question in full, A can tell whether a different reply
reflects a change of evidence. We can then ask how much of the
earlier conversation A needs to remember to predict the reply.

## What survives the withdrawal?

Suppose A listens as B tries settling the meaning of “one will”
before withdrawing Cairo and then tries the reverse order. Each
hypothetical trial starts afresh with `use 681` and `B uses none`.
B has all the council premises, no supplementary books, no local
claims, and no reading.

B adds Cairo (`B uses 2014`) in both trials. In the first, B chooses
the personal sense (`B read will personal`) while §8 is still available.
A hears SUPPORTED for “one will”. When B clears Cairo (`B uses none`),
the same words still ask about the person, but the council alone
leaves the answer OPEN.

In the second trial B clears Cairo before choosing a sense. This
time A hears AMBIGUOUS. B has yet to say whether to count the
faculties or to ask about the person. Once B chooses the personal
sense, A hears OPEN again.

Choosing a sense tells B what to ask without adding evidence.
Changing the supplementary list leaves the sense alone. At any
nesting depth B can therefore exchange these adjacent moves and
reach the same position. A question between them can still reveal
the order.

Now B begins with A’s reading (`B read will natural`) and takes
Cairo for the sake of argument. In both trials B opens a supposition
(`push`) before adding Cairo. When B closes it (`pop`), the dialogue
restores **both the sources and the reading** B had at the opening.
That includes the decision to count natural wills.

If B switches to the personal sense just **before** closing, the
switch lapses with Cairo. A hears OPPOSED because B’s “one will”
once again asks whether Christ has a single natural faculty,
`count(naturalwills,one)`. If B switches just **after** closing,
the new reading stands and A hears OPEN. The council is the sole
witness both times. The two replies answer different questions.

A can check this by asking B to spell out the personal claim in
both trials. Whereas `B ? one will` follows the current reading,
`B ? count(personalwills,one)` always asks about the person.
Even when B has reverted to A’s natural reading, B can ask the
personal question in full and get OPEN. Exchanging a reading
with a `pop` alone **can never change this explicit answer** here.
Both orders restore the same sources, and choosing a meaning
supplies no premise.

## Can the same claim receive different answers?

What would it take for A to hear different replies even when B
spells out the claim? This time we keep the choice of meaning
inside the supposition and vary when B accepts Cairo. In the first
trial B has only the council when the supposition begins. In the
second B can already cite §8. In each trial B asks about one
personal will twice, first through the phrase and then explicitly.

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

A hears SUPPORTED at the first question in each trial. Even if B
spelled out the claim at that point, A could hear no difference.
B can cite §8 in both trials. What A needs to know is whether B
could cite it **when the supposition began**.

In both trials `pop` leaves B with no reading, so repeating
“one will” would give AMBIGUOUS. The explicit question brings
out the difference. In the first trial B is back to the council
alone and gets OPEN. In the second B retains Cairo and gets SUPPORTED.
**Spelling out the claim recovers the question even when the
grounds for answering it have gone.**

The difference survives even if we omit the reading and the first
question. All that matters now is whether B adopts Cairo between
`push` and `pop` or before `push`. B asks the explicit question
after `pop` in either case. Without the adoption both trials give
OPEN. Without the matched opening and closing both give SUPPORTED.

[ExtensionExchange.For](../laws/Conversation.md#can-the-final-verdict-tell-us-who-spoke-first)
shows why two permanent additions to the premises give the same
final verdict in either order. Here moving the adoption across
`push` changes whether it lasts. Agda’s [within](../../agda/Conversation.agda)
explains why a completed supposition contributes no new premises
outside it. What must A remember to predict all future answers
while B still has several suppositions open?

## How long can agreement last?

Of the eight moves we use after the initial setup in the
[dialogue language](../dialogues/README.md#commands),
only `pop` requires an open supposition. It restores the most
recently saved pair of settings. Complete trials close every
opening, though A can compare answers along the way.

The two trials show how A can recover both parts of B’s current
position. The explicit question reveals whether B has Cairo because
§8 is the only available source of the personal count. If we
inferred one personal will from the council’s one acting subject,
A would hear SUPPORTED with or without Cairo and lose that clue.
Under the rules used here, A can also tell which reading B has
chosen. The phrase gives AMBIGUOUS for no reading, OPPOSED for A’s
natural reading, and either OPEN or SUPPORTED for the personal
reading. Even with Cairo, the natural answer stays OPPOSED because
both witnesses count two natural wills.

Once B had chosen the personal reading in both trials, A had to
wait for one return to hear the difference. Suppose now that two trials
have equally many suppositions open. We compare B’s current reading
and sources, then the saved pairs, newest first. If the first
difference lies k levels down, the shortest way to hear it takes
**k pops and one question**. After k returns, A can tell whether
the sources differ by listening to the explicit answer. If only
the readings differ, the replies to “one will” reveal the difference.

Why can A do no better? Each return uncovers just one pair.
Before k returns, the same moves on both sides can only expose
equal settings, overwrite them alike, or save equal copies.
No earlier question can distinguish the trials. If every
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
commitments, other books, proof origins, and transcript history.
A can discover whether B still has Cairo to cite. The council’s
account of concord supplies no personal count in either order.

The test runs offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_question_order
```
