# Does it matter when we settle the meaning of “one will”?

Christ’s human will follows his divine will. If the two agree, can
we speak of “one will”? On the [local account of Constantinople III](../../sources/07-wills/README.md),
to say that one will follows the other is already to distinguish
them. The council’s [Exposition](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) affirms both that Christ has
two natural wills and that they agree.

In [dialogue 07](../../sources/07-wills/dialogue.txt) we give two readers,
A and B, the same council clauses so we can hear what turns on
the meaning of “will”. At first A’s question about “one will” is
AMBIGUOUS because A has yet to say what to count. A then asks
whether Christ has a single natural capacity to will. On our
reading the council counts one capacity belonging to his human
nature and another to his divine nature. The answer is OPPOSED
because an [exact count of two](../../casaubon/corpus.py#L94-L100)
rules out one of the same kind.

Yet one person exercises both capacities. B asks whether Christ
has one personal will. If one acting subject implied one personal
will, the council would already have answered B. Under the
[editorial mapping](../../sources/07-wills/case.json) and rules used here,
neither that count nor its denial follows from these clauses.
B’s question is OPEN.

B keeps the personal reading and admits a second witness, the
Cairo agreement (`2014`). On the local reading of
[Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5),
Christ has one personal will as well as two natural wills. B now
gets SUPPORTED. B can affirm one personal will and still agree
with A in denying that Christ has only one natural will. I used
the local notes and mappings throughout. I did not consult the
linked editions.

Suppose B now sets Cairo aside and repeats “one will”. A expects
to hear OPEN again. How could A hear OPPOSED instead? We need
to know whether B is still asking about the person. By comparing
two ways of withdrawing Cairo, we can see when A needs to ask B
to put the personal question in full. Even when the replies agree,
A may need to remember an earlier choice to predict the next one.

## What survives the withdrawal?

The simplest way for B to withdraw Cairo is to remove it from
the list of supplementary books. Does it matter whether B chooses
the personal sense before or after removing the book?

Each hypothetical trial starts afresh with `use 681` and `B uses none`.
The readers share all the council premises. B has no supplementary
books, no local claims, and no reading.

B adds Cairo (`B uses 2014`) in both trials. In the first, B chooses
the personal sense (`B read will personal`) while §8 is still available.
A hears SUPPORTED for “one will”. When B removes Cairo (`B uses none`),
the same words still ask about the person, but the council alone
leaves the answer OPEN.

In the second trial B removes Cairo first. When B asks about
“one will” at this point, A hears AMBIGUOUS. B has yet to say
whether to count the faculties or to ask about the person. Once
B chooses the personal sense and repeats the question, A hears
OPEN again.

Only the intervening reply tells A which move came first.
Choosing a sense fixes the question without adding evidence.
**Clearing the supplementary list leaves B’s reading intact.**
B can therefore exchange these adjacent moves and reach the
same position, however many suppositions are open.

But suppose B accepts Cairo only for the sake of argument. B can
then withdraw it by returning to the point where the supposition
began. What else will B recover? In two fresh trials B starts
by counting natural wills as A did (`B read will natural`). This
gives A a way to recognize a return to the earlier question.
In both trials B opens a supposition (`push`) before adding Cairo.
When B closes it (`pop`), the dialogue restores
**both the sources and the reading** B had at the opening.

If B switches to the personal sense just **before** closing, the
switch lapses with Cairo. A hears OPPOSED because B’s “one will”
once again asks whether Christ has a single natural faculty,
`count(naturalwills,one)`. If B switches just **after** closing,
the new reading stands and A hears OPEN. The council is the sole
witness both times. The two replies answer different questions.

A can check this by asking B to spell out the personal claim in
both trials. Whereas `B ? one will` follows the current reading,
`B ? count(personalwills,one)` always asks about the person.
The explicit question gets OPEN in both trials, even when B
has reverted to A’s natural reading. Moving the choice of meaning
across `pop` **can never change this explicit answer** here.
Both orders restore the same sources, and choosing a meaning
supplies no premise.

## Can the same claim receive different answers?

For A to hear different replies to the explicit question, B must
come back to different evidence. Since the dialogue restores the
sources B had **when the supposition began**, we now vary when B
accepts Cairo. In the first trial B adds Cairo inside the
supposition. In the second B can already cite §8 at the opening.

B starts each trial without a reading and chooses the personal
sense inside the supposition. B asks about one personal will twice,
first through the phrase while the supposition is open and then
explicitly after it closes.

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

A hears SUPPORTED at the first question in each trial. B can
cite §8 in both, so even if B spelled out the claim at that
point, A could hear no difference.

In both trials `pop` leaves B with no reading, so repeating
“one will” would give AMBIGUOUS. The explicit question brings
out the difference. In the first trial B is back to the council
alone and gets OPEN. In the second B retains Cairo and gets SUPPORTED.
**Spelling out the claim recovers the question even when the
grounds for answering it have gone.**

We can isolate the effect of timing by omitting the choice of
reading and the first question. B still gets OPEN after `pop` if
B adopted Cairo between `push` and `pop`, and SUPPORTED if B
adopted it before `push`. If we also omit the adoption, both
trials give OPEN. If we keep the adoption but omit the matched
opening and closing, both give SUPPORTED.

Why does the order matter here? For two permanent additions to
the premises, [ExtensionExchange.For](../laws/Conversation.md#can-the-final-verdict-tell-us-who-spoke-first)
shows that either order gives the same final verdict. Here
moving the adoption across `push` changes whether it lasts.
In Agda, [within](../../agda/Conversation.agda) gives a completed
supposition the same premises at the end as at the beginning.
Only in the second trial did those premises already include Cairo.

## How long can agreement last?

In the two full dialogues above, A could have told the trials
apart at the opening by asking B to spell out the personal claim.
By the time B chose the personal reading in both trials, B
could cite §8 in both. Neither question could then tell A which
trial would leave B with Cairo. A had to wait for one return
to hear the difference.

If B has several suppositions open, which earlier choices must
A remember to predict every later reply?

Two facts describe B’s current position in these trials. One is
which reading, if any, B has chosen. The other is whether B
can cite Cairo. Each opening saves this pair of settings, and
each return restores the most recently saved pair.
Together the saved pairs and the current pair form a stack.

We allow just eight moves in the [dialogue language](../dialogues/README.md#commands)
after the initial setup. B can choose either reading, add or
remove Cairo, open or close a supposition, or ask either of the
two questions. Only `pop` requires an open supposition. Complete
trials close every opening, though A can compare answers along
the way.

How much can A recover just by listening to B’s answers now?
The explicit question reveals whether B has Cairo because
§8 is the only available source of the personal count. If we
inferred one personal will from the council’s one acting subject,
A would hear SUPPORTED with or without Cairo and lose that clue.
Under the rules used here, A can also tell which reading B has
chosen. The phrase gives AMBIGUOUS for no reading, OPPOSED for A’s
natural reading, and either OPEN or SUPPORTED for the personal
reading. Even with Cairo, the natural answer stays OPPOSED because
both witnesses count two natural wills.

Whenever two current pairs differ, at least one of the two questions
will reveal the difference. A can use those same questions after
each return to compare the choices B saved. How soon can A tell
apart two trials with equally many suppositions open?

We compare the current pairs first, then the saved pairs, newest
first. If the first difference lies $k$ levels down, counting
the current pair as level zero, the shortest way to hear it takes
**$k$ pops and one question**. After $k$ returns, the explicit
question distinguishes the trials if the sources differ. If only
the readings differ, the replies to “one will” reveal the difference.

Why can A do no better? Each return uncovers just one pair, so
fewer than $k$ returns can expose only pairs that agree. Choosing
the same reading or the same sources in both trials leaves those
pairs equal. Opening another supposition saves equal copies, and
asking a question changes neither pair. No earlier question can
distinguish the trials. If every pair agrees, every legal
continuation common to both trials preserves agreement. We count
moves through the first differing answer and allow any remaining
suppositions to close afterwards.

The [offline check](../../tests/test_inquiry_question_order.py) explores
every reachable stack of settings through depth two until no new
stack appears. It groups stacks by their answers to the two
questions, then twice subdivides each group according to which
group each legal move leads to. The two rounds pick out differences
that take one or two moves to expose before asking a question.

We can count the stacks independently. A stack of $n$ pairs has
one pair for each open supposition and one for B’s current
position. From oldest to current, all unset readings must come
first. Once B chooses a sense, B can replace it but can return
to having no reading only by closing a supposition. That return
also removes a pair from the stack.

With one resolved reading there are two choices, natural or
personal. With two there are four, since B can keep the first
reading or switch to the other. In general, if B has settled
the last $j$ readings and left the rest unset, there are $2^j$
choices. Summing from $j=0$ to $j=n$ gives $2^{n+1}-1$
possibilities. Cairo can be present or absent at each level
independently. B can make each saved choice before opening the
next supposition and then choose the current settings, so all
$2^n(2^{n+1}-1)$ stacks occur.

Depth counts open suppositions, and the States column gives the
number of stacks at that depth. The last three columns count unordered
pairs of distinct stacks by the fewest moves needed before the
decisive question.

| Depth | States | 0 | 1 | 2 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | 15 | 0 | 0 |
| 1 | 28 | 316 | 62 | 0 |
| 2 | 120 | 5616 | 1272 | 252 |

At depth two, 1,272 pairs of stacks give the same answers now
but differ after one return. In another 252 even the first return
leaves both answers alike. A record of the [active scope](../dialogue/README.md)
alone would lose the distinction in both groups. In the second
group even keeping the most recent saved pair would fall short.
Only the second return reveals what B saved at the first opening.

At any finite depth A needs to remember each saved pair to
predict all future replies. The argument depends on these moves
and on these witnesses making both settings observable. It excludes
commitments, other books, proof origins, and transcript history.

What lets A recognize Cairo’s contribution is the very point
that left B’s first question open. The council’s account of
concord supplies no personal count in either order.

The test runs offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_question_order
```
