# Does it matter when we settle the meaning of “one will”?

If the human will follows the divine, could agreement itself warrant
speaking of one will? In the [local account of Constantinople III](../../sources/07-wills/README.md),
the very relation of following distinguishes two natural wills. The
[Exposition](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`, natural volitions and action) supplies their concord and their
number. To infer one personal will from the unity of the acting subject
would settle a further question that the [editorial mapping](../../sources/07-wills/case.json)
leaves open. [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`) supplies that count directly while retaining both natural wills.
I use the local notes and mappings throughout. The linked editions were
not consulted.

Suppose a reader learns to ask the personal question from Cairo and
then sets Cairo aside. Does the answer depend on whether the reader
had already settled the sense of “will”? **Choosing a sense and clearing
a source list give the same final answer in either order.** But closing
a supposition can undo the choice of sense as well as withdraw the
source. Even complete agreement on the questions available now can
conceal a future difference about the very same proposition.

## What survives the withdrawal?

In [dialogue 07](../../sources/07-wills/dialogue.txt) A and B deliberately
share `681`. Before A chooses a sense, “one will” is AMBIGUOUS.
Counting natural faculties gives A OPPOSED because an [exact count of
two](../../casaubon/corpus.py#L94-L100) excludes one on that axis.
Counting by person gives B OPEN because neither sign follows
in this fragment. Only when B adds Cairo does B obtain SUPPORTED.
Reading a personal count back into the council would remove precisely
this last transition.

For the hypothetical trials below, `use 681` and `B uses none` start a
fresh session with all the council grants, B declared, no supplementary
books, no local claims and no reading. The [dialogue language](../dialogues/README.md#commands)
here has eight moves. B can choose `B read will natural` or
`B read will personal`, adopt Cairo with `B uses 2014` or clear the
supplement with `B uses none`. Each choice replaces just its own
setting. The two questions are `B ? one will` and the fixed personal
question `B ? count(personalwills,one)`. A `push` saves both settings
and a `pop` restores the last saved pair. A pop requires a saved pair.
Complete trials close every opening, though we can compare prefixes
before they do.

After B adopts Cairo, choosing the personal sense first lets B hear
SUPPORTED midway. Clearing Cairo first leaves the phrase AMBIGUOUS
midway. Either way the final personal question is OPEN. A reading
selects a proposition without adding it to the premises, so the two
updates act on independent coordinates. At any nesting depth the same
argument applies to adjacent updates of these two kinds. An intervening
question records the difference without changing either setting.

Now suppose B starts with the natural reading, opens a supposition and
adopts Cairo inside it. Choosing the personal reading just before
`pop` leaves “one will” OPPOSED afterwards, whereas choosing it just
afterwards leaves the phrase OPEN. In the first order B has reverted
to `count(naturalwills,one)`. The explicit personal question is OPEN
in both orders. The reading and the discharge fail to commute as
changes of state, but the apparent reversal concerns different claims.
In fact, exchanging a reading with a discharge alone **can never change
the fixed personal answer** here. Either order restores exactly the
saved book list, and the explicit question bypasses the reading.

## Can the same claim receive different answers?

In these two trials B asks the same personal question twice, first
through the phrase and then explicitly.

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

Both first answers are SUPPORTED, with identical active settings.
The first trial ends OPEN because B accepted Cairo only provisionally.
The second ends SUPPORTED because the saved list already contained
Cairo. Knowing every current answer therefore fails to predict the
answer after discharge. The decisive exchange moves the adoption
across the opening of the supposition. Deleting the reading and the first question
leaves `push`, adoption, `pop` against adoption, `push`, `pop`, each
followed by the explicit question. Without the adoption or without
the matched delimiters the difference disappears.

[ExtensionExchange.For](../laws/Conversation.md#can-the-final-verdict-tell-us-who-spoke-first)
transports verdicts across two permanent grant additions. Our exchange
crosses a scope boundary, so it falls outside that theorem. Agda's
[within](../../agda/Conversation.agda) already explains why a complete
block exports no grants. The extra question is how much of an unfinished
conversation a reader must retain to predict **all future answers**.

## How long can agreement last?

At equal depth, compare the active pair of settings, then the saved
pairs from newest to oldest. If the first difference lies k levels
down, the shortest distinguishing continuation takes **k pops and one
question**. Indeed, the explicit personal answer detects Cairo, and the
phrase distinguishes an unset reading, a natural reading and a personal
reading by AMBIGUOUS, OPPOSED and either OPEN or SUPPORTED respectively.
Thus one of the questions detects any exposed difference. Until k pops
have occurred, identical updates can only overwrite equal settings or
save equal copies. No earlier question can separate the trials. If all
pairs agree, each legal move preserves agreement by the same argument.
This counts moves through the first different answer, allowing any
remaining scopes to close afterwards.

The [offline check](../../tests/test_inquiry_question_order.py) explores
every reachable stack through depth two until no new stack remains.
It groups states by current answers and refines the groups twice by
the answers reachable after each legal move. Independently, in a stack
of n pairs from oldest to active, unset readings form an initial segment.
Once resolved, a reading can change but cannot become unset deeper in
the stack. Every such sequence is attainable by choosing each setting
before saving it, with Cairo independently present or absent. This gives
$2^n(2^{n+1}-1)$ stacks. The last three columns count unordered pairs
of distinct stacks by the minimum number of moves before the decisive
question.

| Depth | States | 0 | 1 | 2 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | 15 | 0 | 0 |
| 1 | 28 | 316 | 62 | 0 |
| 2 | 120 | 5616 | 1272 | 252 |

At depth two, 1,272 pairs agree now but separate on the first return.
In another 252 even that return leaves both answers alike. A record of
the [active scope](../dialogue/README.md) therefore loses information
that a later question can recover. The argument works at arbitrary
finite depth for these moves. It relies on the particular witnesses
making both settings observable and excludes commitments, other books,
proof origins and transcript history. The council's silence about the
personal count remains fixed throughout.

The test runs offline from the repository root.

```sh
python3.12 -B -m unittest tests.test_inquiry_question_order
```
