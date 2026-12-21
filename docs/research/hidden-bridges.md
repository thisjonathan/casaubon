# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

In explaining why Mary may be called *Theotokos*, Cyril denies that
the Word’s divinity began with her. His argument for the title, as we
reconstruct it, needs three premises. If one witness supplied the human
birth, another the identity of the child and a third the divinity of
the Word, could we establish the title from all three when every pair
fell short?

No such triple occurs in the collection as we have read it. The same
finding holds for every affirmation and denial we can derive.
**The largest inclusion-minimal support has one document.**
Whenever a group proves a sign, some member of that very group proves
it alone. Yet when we distribute Cyril’s premises among three speakers,
we need all three. The [union theorem](theory.md#one-theorem-about-all-selections)
explains the difference by asking which premises travel together in
our readings of the documents.

## Three premises in one fragment

The difficulty in Cyril’s second letter to Nestorius, indexed under
`431`, lies in what the title might imply about the origin of divinity.
In the [local catalog,
closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109),
*τὴν ἀρχὴν τοῦ εἶναι* occurs in a negative clause which the editor renders
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.”
If the title meant that Mary gave divinity its beginning, this passage
would oppose it. The excerpt supplies the single denial
`!originates(mary,divine)`. Our evidence here is the
local record. Neither the [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
nor the [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was consulted separately.

Cyril’s positive argument turns on *whom* Mary bore. The [wider mapping,
Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
attributes a human birth to the child, `born(child,mary,human)`, and
identifies him with the Word, `sameperson(child,word)`. By the rule
`birth` we can now name the Word as the one born of Mary while still
describing the birth as human. That conclusion, `born(word,mary,human)`,
and the third premise, `god(word)`, together yield `theotokos(mary)`
by the rule `title`.

The quoted denial plays no part in this proof. In a hypothetical reading
that withholds only the identity of the child, we still have the denial
and we still know that the Word is divine. What we lack is a reason to
attribute this birth to him. The title stays OPEN, meaning that neither
sign follows from the selected evidence and rules. With the full mapping
it is SUPPORTED, and removing the sole document leaves it OPEN again.

One document, then, suffices for this proof. But what if the same
premises were divided among three other documents? The proof in
`431` would be of no use to a group that excluded Cyril’s letter.

## What would certify a guard or a failure?

The union theorem lets us answer that question for every group at
once. A document’s
closure consists of its direct grants and everything derivable from
them. Pooling brings the grants together *before* drawing conclusions.
With decidable finite supplier tables, the pooled closure always equals
the union of the individual closures if and only if every rule has a
**guard**, a premise whose every individual supplier also proves the
conclusion. For `title` we can ask whether every document that
establishes the Word’s human birth also establishes Mary’s title.
A document might do so by granting the title outright.

The inputs are the direct grants, the signed vocabulary and the **whole
proposed program** of finite ground Horn rules. Write $W(p)$ for the
documents proving sign $p$ individually in that program. We record
each document’s closure in a row. For a rule with premises
$p_1,\ldots,p_k$ and head $q$, there are two possible certificates.

* **Guard.** A body position $i$ and a checked row for every document.
  Every row containing $p_i$ must contain $q$. Even a premise with
  no suppliers qualifies. A sign outside the body cannot qualify.
* **Failure.** A key $d_i$ for each position and a checked row for each
  distinct key used. Row $d_i$ must contain $p_i$ and omit $q$. A key
  may recur. The pool enables the rule while no member supplies its head.

To see why guards suffice, consider the last rule in a pooled proof.
By induction on the proof, some member of the pool supplies the guarded
premise. By the guard, that same member proves the head. The induction
starts with direct grants, each of which already belongs to one member.
Conversely, if every position fails the inclusion test, the witnesses
to those failures supply the very distribution of premises we were
looking for.

**Why trust a row?** A failure depends as much on what a document
cannot prove as on what it can. A list of rule names accounts for the
entries beyond the grants. On replay each step must find all its
premises already present and add a fresh head, so induction on the
steps gives a derivation of every entry. To account for omissions, a
final scan checks that every rule whose premises are present also has
its head present. By induction on finite derivations, the grants and
this last check put every derivable sign in the row. Together the two
checks identify the least closure. A trace always exists because firing
enabled rules with fresh heads must terminate on a finite vocabulary,
at which point the scan succeeds.

These two inductions connect the rows to [Closure.Horn](../../agda/Closure.agda#L38-L87).
An inclusion of supplier sets gives `Included`. A counterexample gives
`Miss` because any proof of the missing head would put it in the row,
a contradiction. A signed denial alone cannot supply this constructive
refutation. Finite rows thus decide `Test` for each pair of signs, and
searching the body returns `found` or `absent`. In the latter case the
witnesses belong to `Outside`, the selection of all nonsuppliers of the
head, though the chosen witnesses alone suffice to fire the rule.
Guards for all rules give `Criterion`, hence additivity by `sufficient`.
Given the test, `necessary` proves the converse. Agda proves these
implications. The argument relating rows to proofs and the Python
checker lie outside that formal proof.

The two certificates differ in how much of the collection we must
account for. For $n$ documents, $a$ signed atoms, $m$ rules and $b$
body occurrences in total, a row needs at most $a$ rule references.
A positive certificate shares rows across all rules, using at most $na$ references and $m$
premise choices. A failure uses a rule identifier, $k$ keys and at most
$\min(n,k)a$ references. These are counts of indices with row boundaries
understood.

With indexed inputs and constant-time membership, replay and the scan
cost $O(a+m+b)$ per row, including initialization from distinct grants,
since each rule can fire at most once in a valid trace. Checking the
chosen guards then takes $O(nm)$ membership tests plus validation of
the choices. A failure adds $O(k)$ position checks. Recomputing the
rows saves transmitting them. Neither approach requires enumerating
subsets or expanding shared derivations into trees.

The bound of $k$ distinct keys is sharp. If the sole rule has a fresh,
ungranted head and each of its $k\ge 2$ distinct premises has a different
sole supplier, only a pool containing all $k$ can fire it. At $k=0$ the
empty list already certifies failure. An unconditional head follows in
the empty pool even when every document proves it individually. The
union of the empty family of closures contains nothing.

A cycle illustrates why both checks on a row matter. Outside the
registry, suppose $p\to q$, $q\to p$ and $q,!p\to r$. A grants $p$
and B grants $!p$. Since A derives $q$ while B cannot start the cycle,
their rows witness failure for $r$. Giving B the extra
entries $p,q,r$ would conceal that failure. The enlarged row is closed,
but replay cannot justify the first step around the cycle. A’s bare
grant passes replay but fails the scan. Adding $\varnothing\to q$ lets B
derive $r$ alone, yet the unconditional rule now witnesses failure
at the empty pool.

## Can a guarded addition break the result?

Even a rule with a guard can change who supplies a premise of an
older rule. For an extension by rules alone, write
$\Delta(p)=W'(p)\setminus W(p)$ for the new suppliers.
**An old guard $p$ for $q$ survives exactly when
$\Delta(p)\subseteq W'(q)$.** All old suppliers already proved the head
and keep their proofs. This leaves precisely the new suppliers to check.
Another position may still guard the rule if the chosen one fails.
When all singleton closures stay fixed, as in the
[experimental Spirit rule](theory.md#a-rule-invisible-on-every-individual-document),
only the added rules need checking.

For Mary’s title the crucial change would be a new way to establish
the Word’s human birth. In [Vincent, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301),
the [mapping for `Vincent14`](../../sources/05-chalcedon/case.json#L28-L38)
reads *uniendo se homini* as `union` and also grants `!changed` and
`!fusion`. The excerpt names no mother. On a narrow reading the
circumstances of birth remain unstated. There is a separate question
about divinity, since *Verbum Deus* makes a further grant of `god(word)`
plausible, though the mapping omits it. The [Latin Library edition](https://thelatinlibrary.com/vicentius.html)
was not consulted.

Suppose an editor took union to imply that the Word was born of Mary
as human. The hypothetical rule `incarnation` takes `union` to
`born(word,mary,human)`, retaining all 61 rules and every grant.
Its sole premise necessarily guards it. Yet `Vincent14` and the
[wills fragments](../../sources/07-wills/case.json#L4-L39) (`681`,
Exposition, following the five synods, and `2014`, §§4–5) newly supply
the Word’s human birth. Only `681` among these already supplies the title.
Vincent can therefore witness the failure of the old guard. For the
other premise of `title` we need a document that supplies `god(word)`
without establishing the title. We have one in
[`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L14)
([council link](https://www.papalencyclicals.net/councils/ecum01.htm),
unconsulted). The complete failure certificate gives the rule name,
keys in premise order and singleton traces.

~~~json
["title", ["Vincent14", "325"], {"Vincent14": ["incarnation"], "325": []}]
~~~

The first row adds only the birth to Vincent’s three grants, while the
second needs no step beyond the Nicene grants. Each leaves the title
OPEN. Their pool also leaves it OPEN under the registered rules. In
the trial, however, Vincent supplies the birth that Nicaea lacks and
Nicaea supplies the divinity missing from the mapping of Vincent.
Together they yield SUPPORTED. Only `title` loses its guard.

If the editor also granted Vincent `god(word)`, Vincent alone would
support the title in the trial and this pair would cease to witness
failure. Cyril’s `431` remains SUPPORTED by the earlier proof. His
negative clause warrants neither addition. The certificate tells us
what turns on each editorial choice, leaving the historical case for
either choice to be made from the passage.

## What the search covers

The trial pair matters even though we already have a proof in Cyril.
A set supports a sign minimally if it proves the sign and no proper
subset does. A document outside the pair cannot make either member
dispensable. For the same reason a search for a possible triple must
retain all minimal supports, including alternatives to the first proof
it finds.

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

Because the 61 ground rules are acyclic, we can settle the supports
for each premise before considering the conclusion. A direct grant
supplies a singleton support. Each choice of one support per premise
gives a further candidate for the conclusion, the union of the chosen
sets. Every such union proves the conclusion. Conversely, any proof
ends in a grant or a rule application, and by induction each premise
has a retained support among the documents used in its proof. Replacing
a support by a smaller one can only shrink the union. We can therefore
discard strict supersets at each stage once we have considered all the
alternatives.

The bound of $k$ above concerned a single rule with no guard.
To check the census independently we need a bound on the number of
documents a *whole proof* could require. A direct grant needs one
leaf. At a rule we add the bounds for its premises, taking the largest
bound among alternative routes to the same conclusion. Thus the two
leaves for `birth` and the one for `god(word)` allow three for
`theotokos(mary)`. Only `united` also reaches three.

One document may supply several leaves, but every document in a
minimal support must supply at least one. Otherwise we could remove
that document and keep the proof. It therefore suffices to check
the empty pool, 22 singletons, 231 pairs and 1,540 triples.

In every case the pooled closure equalled the union of the individual
closures. We also approached the question from the other end. For each
reachable sign we pooled **all** documents that failed to prove it
individually. None of these pools recovered the missing sign. Since
adding documents preserves a proof, any smaller pool that recovered
the sign would have made this last check fail too.

## What the singletons establish

The bound allows three documents, yet every minimal support uses just
one. How often does that document actually grant the sign? The table
counts each document–sign pair once, giving a direct grant precedence
when the same document also admits a proof by rule.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

The 63 supports in the second row depend on inference just as Cyril’s
support for the title does. They count alongside the 114 direct grants
because the question is whether the proof ever has to leave the
document. Several documents can establish the same sign, so the 177
supports account for 65 distinct signs. Of these, 46 occur as direct
grants somewhere and 19 arise only by inference. The remaining 807
signs never follow.

A single document may suffice for each sign even when the *verdict*
requires two. In the [Nicaea mapping](../../sources/01-nicaea/case.json), for example,
`Arius` affirms `priorabsence(word)` and `325` denies it. Only together
do they yield BOTH, the sole instance of that verdict in the full pool.
Removing either witness leaves the other’s sign, while removing both
leaves the question OPEN.

The two arguments with room for three witnesses show how the bound
comes down to one. Both fragments that grant the child’s human birth
(`431`, `451`) also grant identity and divinity. Both that directly
grant the Word’s human birth (`1994`, `553`) already grant the title.
Thus every supplier of the Word’s human birth establishes the title,
though for different reasons. Similarly, all three suppliers of
`!divided` (`451`, `553`, `2014`) supply `union` and `!fusion`,
completing the argument for `united` within each fragment.
The [general criterion for pooling](theory.md#one-theorem-about-all-selections)
explains why looking at the distribution of premises suffices, even
in a calculus that allows cycles.

## Split the argument instead

We can now keep the rules fixed and separate the premises that travel
together in `431`. In the [original case 10 transcript](../../sources/10-premises/dialogue.txt),
A supplies the child’s birth and B the Word’s divinity. Their pooled
answer is OPEN until B temporarily identifies the child with the Word.
That grant lets them attribute the birth described by A to the very
person B calls divine, and the title becomes SUPPORTED. A’s denial
then gives BOTH. Discharging the temporary commitments removes the
identity premise along with the denial, leaving the title OPEN again.

In this exchange we can withdraw the identity premise while B still
supplies divinity. Could the speaker who supplies identity be
indispensable in just that capacity? In the following hypothetical
variant a third speaker takes responsibility for identity alone.
Both sessions begin without documents, commitments or phrase readings.

```text
use none
A + born(child,mary,human)
B + god(word)
C + sameperson(child,word)
A&B&C ? theotokos(mary)
```

All three speakers together support the title, whereas each of the
seven proper subsets of their grants leaves it OPEN. Without A or C
we cannot attribute the human birth to the Word. With A and C but
without B we can make that attribution and still lack the divinity
premise for the title.

The three places we counted in Cyril’s proof can indeed require three
witnesses. What kept the count at one throughout the collection was
our decision to take each mapping whole, together with the particular
premises those mappings supply. Before inferring that the historical
authors reasoned independently, we would need to defend treating each
document as an indivisible unit of evidence.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_structure_criterion tests.test_research_hidden_bridges
```

The [certificate test](../../tests/test_structure_criterion.py) checks
22 registered rows with 63 rule applications and 61 guards. It reads
the printed JSON above and rejects copies missing the certificate or
its birth inference. It also rejects a missing guard, a circular
derivation and an incomplete row.

The [independent census](../../tests/test_research_hidden_bridges.py)
exhausts the bounds above without early stopping. For the deletion
trials it declares the voices with `A uses none`, `B uses none` and
`C uses none` before adding the retained grants, so the pooled question
remains legal even when a speaker contributes nothing. These are Python
checks. [Agda](../../agda/README.md) checks emitted contexts and supplies
no certificate for this census.
