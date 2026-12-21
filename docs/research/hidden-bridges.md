# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

How can Cyril call Mary *Theotokos* while denying that the Word’s
divinity began with her? The denial alone cannot explain the title.
Our reconstruction of the positive argument draws three premises
from the editorial mapping of Cyril’s second letter to Nestorius.
Suppose one witness supplied the child’s human birth, another his
identity with the Word and a third the Word’s divinity.
Could the three together establish what every pair misses?

No such triple occurs in the collection as we have read it. The
result extends to every affirmation and denial we can derive.
**The largest inclusion-minimal support has one document.**
Whenever a group proves a sign, some member of that very group proves
it alone. Yet if we divide the work of Cyril’s argument among three
speakers, each becomes indispensable. The [union theorem](theory.md#one-theorem-about-all-selections)
explains why the answer depends on which premises travel together.

## Three premises in one fragment

If the title implied that Mary gave divinity its beginning, Cyril’s
own words would count against it. In the [local catalog,
closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109)
for `431`, the phrase *τὴν ἀρχὴν τοῦ εἶναι* occurs in a negative
clause which the editor renders
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.”
The excerpt supplies just one denial, `!originates(mary,divine)`.
Our evidence here is the local record. Neither the [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
nor the [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was consulted separately.

The positive argument turns on *whom* Mary bore. The [wider mapping,
Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
attributes a human birth to the child, `born(child,mary,human)`, and
identifies him with the Word, `sameperson(child,word)`. The rule
`birth` lets us change the name of the person born without changing
the respect in which he was born. We can now attribute that human
birth to the Word, `born(word,mary,human)`. That birth and the third
premise, `god(word)`, yield `theotokos(mary)` by the rule `title`.

The quoted denial plays no part in this proof. Suppose we withheld
only the identity of the child from the mapping. We could still affirm
the Word’s divinity and deny that it began with Mary, but we would
have no reason to attribute this birth to the Word. The title would
remain OPEN, meaning that neither sign follows from the selected
evidence and rules. With the full mapping the title is SUPPORTED.
Removing the sole document leaves it OPEN again.

The proof in `431` establishes the title for any group that includes
Cyril’s letter. It tells us little about a group that leaves the
letter out. Might three other documents divide the premises among
them?

## What would certify a guard or a failure?

A document’s closure consists of the premises we grant it directly
and everything that follows from them. Pooling brings the grants
together *before* we draw conclusions. If we close each document
separately and then take the union, will we get the same result?

With decidable finite supplier tables, the union theorem says that
the pooled closure equals the union of the individual closures for
every group if and only if each rule has a **guard**, a premise
whose every individual supplier also proves the conclusion. For
`title`, we can test the first premise by asking whether every
document that establishes the Word’s human birth also establishes
Mary’s title. A document might do so by granting the title outright.

Which documents supply a sign depends on the **whole proposed program**
of finite ground Horn rules. Given the direct grants and the signed
vocabulary, we record each document’s closure under that program in a
row. Then $W(p)$ consists of the documents whose rows contain the sign
$p$. For a rule with premises $p_1,\ldots,p_k$ and head $q$, there are
two possible certificates.

* **Guard.** A body position $i$ and a checked row for every document.
  Every row containing $p_i$ must contain $q$. Even a premise with
  no suppliers qualifies. A sign outside the body cannot qualify.
* **Failure.** A key $d_i$ for each position and a checked row for each
  distinct key used. Row $d_i$ must contain $p_i$ and omit $q$. A key
  may recur. The pool enables the rule while no member supplies its head.

To see why guards suffice, consider a pooled proof. If it consists
of a direct grant, that grant already belongs to one member of the
pool. If the proof ends instead in a rule, the induction hypothesis
gives us a member that proves the guarded premise. The guard ensures
that this same member proves the head, however the pool supplied the other premises.
Conversely, when every position fails the inclusion test, the witnesses
to those failures give us exactly the distribution we sought. Together
they prove a conclusion that eludes each of them.

**Why trust a row?** A failure depends as much on what a document
cannot prove as on what it can. Starting with the grants, we replay
a list of rule names. Each step must find all its premises already
present and add a fresh head. Induction on the steps then gives a
derivation of every entry. A final scan of the program checks for omissions.
Whenever all the premises of a rule appear in the row,
its head must appear too. Since the row contains the grants, induction
on finite derivations now puts every derivable sign in the row.

Together these checks identify the least closure. A trace always
exists because each firing that adds a fresh head uses up one of the
finitely many signs still available. When no such firing remains,
the scan succeeds.

The two inductions explain how the rows bear on [Closure.Horn](../../agda/Closure.agda#L38-L87).
An inclusion of supplier sets gives `Included`. A row containing the
premise but missing the head gives `Miss`, since any proof of the head
would put it in the row, a contradiction. A signed denial alone cannot
supply this constructive refutation.

Finite rows thus decide `Test` for each pair of signs. Searching the
rule body returns either `found`, with a guard, or `absent`, with a
witness for each failed inclusion. All those witnesses belong to
`Outside`, the selection of all nonsuppliers of the head, though the
chosen witnesses alone suffice to fire the rule. In Agda, guards for
all rules give `Criterion`, from which `sufficient` proves additivity.
Given the test, `necessary` proves the converse. The argument relating
rows to proofs and the Python checker lie outside that formal proof.

The two certificates differ in how much evidence they require.
With $n$ documents, $a$ signed atoms, $m$ rules and $b$ body
occurrences in total, each row needs at most $a$ rule references.
A positive certificate shares the rows across all rules, so at most
$na$ references and $m$ premise choices suffice. A failure needs only the rows of the witnesses.
Its certificate uses a rule identifier, $k$ keys and at most
$\min(n,k)a$ references. These are counts of indices with row boundaries
understood.

With indexed inputs and constant-time membership, replay and the scan
cost $O(a+m+b)$ per row, including initialization from distinct grants,
since each rule can fire at most once in a valid trace. Checking the
chosen guards then takes $O(nm)$ membership tests plus validation of
the choices. A failure adds $O(k)$ position checks. We can also
recompute the rows to save transmitting them. Neither approach requires
enumerating subsets or expanding shared derivations into trees.

The bound of $k$ distinct keys is sharp. Suppose the sole rule has a
fresh, ungranted head and each of its $k\ge 2$ distinct premises has a
different sole supplier. Only a pool containing all $k$ can fire it.
At $k=0$ the empty list already certifies failure. Even if every
document proves the unconditional head individually, the head follows
in the empty pool while the union of the empty family of closures
contains nothing.

A cycle shows how either check on a row can mislead us without the
other. Outside the registry, suppose $p\to q$, $q\to p$ and $q,!p\to r$.
A grants $p$ and B grants $!p$. A can derive $q$, but B cannot start
the cycle, so only together can they prove $r$. Adding $p,q,r$ to B’s
row would conceal that failure. The enlarged row passes the scan,
yet replay cannot justify the first step around the cycle. A’s bare
grant has the opposite defect. It passes replay but fails the scan.
Adding $\varnothing\to q$ lets B derive $r$ alone, though now the
unconditional rule witnesses failure at the empty pool.

## Can a guarded addition break the result?

A new rule can have a guard of its own and still change who supplies
a premise of an older rule. For an extension by rules alone, write
$\Delta(p)=W'(p)\setminus W(p)$ for the new suppliers.
**An old guard $p$ for $q$ survives exactly when
$\Delta(p)\subseteq W'(q)$.** Since all the old suppliers keep their
proofs of the head, only the new suppliers can break the inclusion.
Even then another position may guard the rule. When all singleton
closures stay fixed, as in the
[experimental Spirit rule](theory.md#a-rule-invisible-on-every-individual-document),
only the added rules need checking.

For Mary’s title, the guard at risk is the Word’s human birth. Could a
document supply that premise simply by affirming union? In
[Vincent, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301),
the [mapping for `Vincent14`](../../sources/05-chalcedon/case.json#L28-L38)
reads *uniendo se homini* as `union` and also grants `!changed` and
`!fusion`. Since the excerpt names no mother, a narrow reading leaves
the circumstances of birth unstated. The question of divinity arises
separately. The words *Verbum Deus* make a further grant of `god(word)`
plausible, though the mapping omits it. The [Latin Library edition](https://thelatinlibrary.com/vicentius.html)
was not consulted.

Suppose an editor took union to imply that the Word was born of Mary
as human. The hypothetical rule `incarnation` takes `union` to
`born(word,mary,human)`, retaining all 61 rules and every grant.
Its sole premise necessarily guards it. Under this extension,
`Vincent14` and the [wills fragments](../../sources/07-wills/case.json#L4-L39)
(`681`, Exposition, following the five synods, and `2014`, §§4–5)
newly supply the Word’s human birth. Of these, only `681` already
supplies the title.

Vincent therefore witnesses the failure of the old guard. To show
that the other premise of `title` cannot take its place, we need a
document that supplies `god(word)` without establishing the title.
We have one in [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L14)
([council link](https://www.papalencyclicals.net/councils/ecum01.htm),
unconsulted). The complete failure certificate gives the rule name,
the keys in premise order and the singleton traces.

~~~json
["title", ["Vincent14", "325"], {"Vincent14": ["incarnation"], "325": []}]
~~~

The first trace adds only the birth to Vincent’s three grants.
The second is empty because the Nicene grants already give us all
that follows from them. Each document leaves the title OPEN, as does
their pool under the registered rules. In the trial, however, Vincent
supplies the birth that Nicaea lacks and Nicaea supplies the divinity
missing from the mapping of Vincent. The pooled verdict becomes
SUPPORTED. Only `title` loses its guard.

If the editor also granted Vincent `god(word)`, Vincent alone would
support the title in the trial and this pair would cease to witness
failure. The earlier proof in `431` still gives SUPPORTED for the
title. Cyril’s negative clause warrants neither addition. The
certificate shows what turns on each editorial choice, leaving the
historical case for either choice to be made from the passage.

## What the search covers

Why count the trial pair when Cyril already gives us the title?
A set supports a sign minimally if it proves the sign and no proper
subset does. A proof outside the pair can make neither member
dispensable. By the same reasoning, a search for a triple must keep
every minimal support, however many other proofs of the sign we
already have.

[Witnesses](witnesses.md) compares readings within documents and
[Silent pairs](silent-pairs.md) asks whether substituting one fragment
for another changes a verdict. Here we return to the registered rules
to ask how many documents a proof can require. We extend the
[support search](../../casaubon/supports.py) from a single query and a
bounded pool to both signs of all 436 ground atoms in the
[typed signature](../../casaubon/corpus.py). Each of the 22
[document keys](../../sources/README.md) contributes its entire mapping
or nothing. We close the union of those grants without introducing
speaker commitments or choices of reading.

The 61 ground rules are acyclic, so we can settle the supports for
each premise before considering the conclusion. A direct grant gives
us a singleton support. For a rule, each choice of one support per
premise gives us a candidate for the conclusion, namely the union of
the chosen sets. Every such union proves the conclusion.

To see why this accounts for every minimal support, consider the
last step of any proof. Either we have a direct grant or we have
applied a rule. In the latter case, by induction, the documents used
to prove each premise contain a retained support for it. Replacing
each set of documents by such a support can only shrink the union.
Once we have considered all the alternatives for a sign, we can
therefore discard strict supersets without losing a minimal support
later in the argument.

The earlier bound of $k$ limits the number of distinct witnesses
needed to expose a single unguarded rule. To check the census
independently we need a bound on the documents required by a
*whole proof*. The rule for Mary’s title has only two premises,
yet one of them, the Word’s human birth, may itself require both
the child’s birth and his identity with the Word.

We can count the direct grants at the leaves of the proof. A direct
grant needs one leaf, and at a rule we add the bounds for its
premises. Where several routes lead to the same conclusion, we take
the largest bound. The two leaves for `birth` and the one for
`god(word)` thus allow three for `theotokos(mary)`. Only `united`
also reaches three.

One document may supply several leaves, as Cyril’s letter does.
But every document in a minimal support must supply at least one
leaf of the proof, since otherwise we could remove it and still have
the proof. The count of leaves therefore sets an upper bound on the
size of a minimal support. It suffices to check the empty pool, 22
singletons, 231 pairs and 1,540 triples.

In every case the pooled closure equalled the union of the individual
closures. We also checked the largest pool that could witness a
failure for each reachable sign. We pooled **all** the documents
that failed to prove it individually. None of these pools
recovered the missing sign. Had any smaller pool of those documents
proved it, adding the rest would have preserved the proof.

## What the singletons establish

Although the bound allows three documents, every minimal support
uses just one. How often does that document grant the sign directly?
The table counts each document–sign pair once, giving a direct grant
precedence when the same document also admits a proof by rule.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

Cyril’s proof of the title belongs in the second row. Like the other
supports there, it requires inference, but the proof never leaves
the document. That is why all 63 inferred supports count alongside
the 114 direct grants. Since several documents can establish the
same sign, the 177 supports account for 65 distinct signs. Of these,
46 occur as direct grants somewhere and 19 arise only by inference.
The remaining 807 signs never follow.

A single document may suffice for each sign even when the *verdict*
requires two. In the [Nicaea mapping](../../sources/01-nicaea/case.json),
`Arius` affirms `priorabsence(word)` and `325` denies it. Only together
do they yield BOTH, the sole instance of that verdict in the full pool.
Removing either witness leaves the other’s sign, while removing both
leaves the question OPEN.

Why do even the two arguments with room for three witnesses need only
one? The fragments that grant the child’s human birth (`431`, `451`)
also grant identity and divinity, so each can follow the argument we
traced in Cyril. The two that grant the Word’s human birth directly
(`1994`, `553`) already grant the title. Every supplier of the Word’s
human birth thus establishes the title, though by different routes.

In the other argument, all three suppliers of `!divided` (`451`,
`553`, `2014`) also supply `union` and `!fusion`, completing the
proof of `united` within each fragment. These two cases illustrate why
the [general criterion for pooling](theory.md#one-theorem-about-all-selections)
turns on the distribution of premises. The criterion holds even in a
calculus that allows cycles.

## Split the argument instead

We can separate the premises that travel together in `431` without
changing a single rule. In the
[original case 10 transcript](../../sources/10-premises/dialogue.txt),
A supplies the child’s birth and B the Word’s divinity. Their pooled
answer is OPEN until B temporarily identifies the child with the Word.
The speakers can now attribute the birth described by A to the very
person B calls divine, and the title becomes SUPPORTED. When A denies
the title, the pool yields BOTH. Discharging the supposition removes
the identity premise along with the denial, leaving the title OPEN
again.

Here B does double duty. We can withdraw the identity premise while
B still supplies divinity, but could a speaker be indispensable solely
for identifying the child? In the following hypothetical variant a
third speaker undertakes just that part of the argument. Both sessions
begin without documents, commitments or phrase readings.

```text
use none
A + born(child,mary,human)
B + god(word)
C + sameperson(child,word)
A&B&C ? theotokos(mary)
```

Together the three speakers support the title. Each of the seven
proper subsets of their grants leaves it OPEN. Without A or C we
cannot attribute the human birth to the Word. With A and C we can
make that attribution, but without B we still lack the divinity
premise for the title.

The proof of Mary’s title can indeed require three witnesses.
Each speaker supplies one leaf of the proof that the mapping of
Cyril’s letter supplies in full. Across the collection, the fact
that one document always suffices for a derivable sign depends both
on which premises we assigned to each fragment and on our decision
to take each mapping whole. Before inferring that the historical
authors reasoned independently, we would need to defend treating
each document as an indivisible unit of evidence.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_structure_criterion tests.test_research_hidden_bridges
```

The [certificate test](../../tests/test_structure_criterion.py) checks
22 registered rows with 63 rule applications and 61 guards. It reads
the printed JSON above and rejects copies that omit the certificate
or its birth inference. It also rejects a missing guard, a circular
derivation and an incomplete row.

The [independent census](../../tests/test_research_hidden_bridges.py)
exhausts the bounds above without early stopping. To keep the pooled
question legal even when a speaker contributes nothing, the deletion
trials declare the voices with `A uses none`, `B uses none` and
`C uses none` before adding the retained grants. These are Python
checks. [Agda](../../agda/README.md) checks emitted contexts and supplies
no certificate for this census.
