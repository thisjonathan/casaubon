# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

The [union theorem](theory.md#one-theorem-about-all-selections)
reduces a question about every selection of documents to one question
per rule. Is there a premise whose every individual supplier also proves
the head? Such a premise is a **guard**. With decidable finite supplier
tables, pooling adds no sign beyond the individual closures if and only
if every rule has a guard.

**The largest inclusion-minimal support has one document.** This is an
instance of the theorem for the registered collection. What evidence
would let a reader check it again after an editor added a rule?
Even a guarded addition can deprive an older rule of its only guard.
Mary’s title illustrates how.

## Three premises in one fragment

The passage indexed under `431`, Cyril’s second letter to Nestorius,
concerns a possible misunderstanding of the title. In the [local catalog,
closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109),
*τὴν ἀρχὴν τοῦ εἶναι* occurs in a negative clause which the editor renders
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.” The excerpt supplies the single denial
`!originates(mary,divine)`. If the title meant that Mary gave divinity
its beginning, this passage would oppose it. Our evidence here is the
local record. Neither the [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
nor the [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was consulted separately.

Cyril’s positive argument turns on *whom* Mary bore. The [wider mapping,
Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
attributes a human birth to the child, `born(child,mary,human)`, and
identifies him with the Word, `sameperson(child,word)`. The rule
`birth` can therefore attribute that birth to the Word himself.
Together with `god(word)`, the resulting `born(word,mary,human)` gives
the rule `title` the two premises it needs to derive `theotokos(mary)`.

The quoted denial plays no part in this proof.
Withhold identity alone in a hypothetical reading and the title stays
OPEN. With the full mapping it is SUPPORTED. Delete the sole document
from this support and it becomes OPEN again.

## What would certify a guard or a failure?

The inputs are the direct grants, the signed vocabulary and the **whole
proposed program** of finite ground Horn rules. Write $W(p)$ for the
documents proving sign $p$ individually in that program. A row records
one document’s closure. For a rule with premises $p_1,\ldots,p_k$ and
head $q$, there are two possible certificates.

* **Guard.** A body position $i$ and a checked row for every document.
  Every row containing $p_i$ must contain $q$. Even a premise with
  no suppliers qualifies. A sign outside the body cannot qualify.
* **Failure.** A key $d_i$ for each position and a checked row for each
  distinct key used. Row $d_i$ must contain $p_i$ and omit $q$. A key
  may recur. The pool enables the rule while no member supplies its head.

**Why trust a row?** Starting from the grants, a reader replays a list
of rule names. Each step must find all its premises already present and
add a fresh head. A final scan checks that every rule with all premises
present has its head present. Induction on steps gives a derivation of
every entry. Conversely, induction on finite derivations puts every
derivable sign in the row, by the initial grants and the final scan.
Thus the row is exactly the least closure. Such a trace always exists.
Firing enabled rules with fresh heads must terminate on a finite
vocabulary, and at termination the scan succeeds.

In [Closure.Horn](../../agda/Closure.agda#L38-L87) these two inductions
justify reading row inclusion as `Included` and a counterexample as
`Miss`. In particular, a proof of the missing head would put it in
the row, a contradiction. This supplies the constructive refutation
in `Miss`. A signed denial alone cannot do that. Finite rows decide
`Test` for each pair of signs. Body search returns `found` or `absent`.
In the latter case the witnesses belong to `Outside`, the selection
of all nonsuppliers of the head. Only the chosen witnesses are needed
to fire the rule. Guards for all rules give `Criterion`, hence additivity
by `sufficient`. Given the test, `necessary` proves the converse.
Agda proves these implications. The representation argument here and
the Python checker sit outside that formal proof.

For $n$ documents, $a$ signed atoms, $m$ rules and $b$ body occurrences
in total, a row needs at most $a$ rule references. A positive certificate
shares rows across all rules, using at most $na$ references and $m$
premise choices. A failure uses a rule identifier, $k$ keys and at most
$\min(n,k)a$ references. These are counts of indices with row boundaries
understood. With indexed inputs and constant-time membership, replay
and the scan cost $O(a+m+b)$ per row including initialization from
distinct grants. Each rule can fire at most once in a valid trace.
Checking the chosen guards then takes $O(nm)$ membership tests plus
validation of the choices. A failure adds $O(k)$ position checks.
Recomputing rows removes the need to transmit them. Neither approach
requires enumerating subsets or expanding shared derivations into trees.

The bound of $k$ distinct keys is sharp. If the sole rule has a fresh,
ungranted head and each of its $k\ge 2$ distinct premises has a different
sole supplier, only a pool containing all $k$ can fire it. At $k=0$ the
empty list already certifies failure. An unconditional head follows in
the empty pool even when every document proves it individually. The
union of the empty family of closures contains nothing.

For a cyclic example outside the registry, suppose $p\to q$, $q\to p$
and $q,!p\to r$. A grants $p$ and B grants $!p$. A derives $q$, while
B cannot start the cycle. Their rows witness failure for $r$. Enlarging
B’s row by $p,q,r$ gives a closed row that fails replay. A’s bare grant
passes replay but fails the scan. Adding $\varnothing\to q$ lets B
derive $r$ alone, yet the unconditional rule now witnesses failure
at the empty pool.

## Can a guarded addition break the result?

For an extension by rules alone, write $\Delta(p)=W'(p)\setminus W(p)$
for the new suppliers. **An old guard $p$ for $q$ survives exactly when
$\Delta(p)\subseteq W'(q)$.** All old suppliers already proved the head
and keep their proofs. This leaves precisely the new suppliers to check.
Another position may still guard the rule if the chosen one fails.
When all singleton closures stay fixed, as in the
[experimental Spirit rule](theory.md#a-rule-invisible-on-every-individual-document),
only the added rules need checking.

In [Vincent, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301),
the [mapping for `Vincent14`](../../sources/05-chalcedon/case.json#L28-L38)
reads *uniendo se homini* as `union`. It also grants `!changed` and
`!fusion`. The excerpt names no mother. Its *Verbum Deus* makes a
further grant of `god(word)` plausible, though the mapping omits it.
The [Latin Library edition](https://thelatinlibrary.com/vicentius.html)
was not consulted.

Suppose an editor took union to imply that the Word was born of Mary
as human. The narrower reading leaves the circumstances of birth
unstated. The hypothetical rule `incarnation` takes `union` to
`born(word,mary,human)`, retaining all 61 rules and every grant.
Its sole premise necessarily guards it. Yet `Vincent14` and the
[wills fragments](../../sources/07-wills/case.json#L4-L39) (`681`,
Exposition, following the five synods, and `2014`, §§4–5) newly supply
the Word’s human birth. Only `681` among these already supplies the title.
The other premise of `title`, `god(word)`, has its own counterexample
in [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L14)
([council link](https://www.papalencyclicals.net/councils/ecum01.htm),
unconsulted). The complete failure certificate gives the rule name,
keys in premise order and singleton traces.

~~~json
["title", ["Vincent14", "325"], {"Vincent14": ["incarnation"], "325": []}]
~~~

The first row adds only the birth to Vincent’s three grants. The second
needs no step beyond the Nicene grants. Each leaves the title OPEN.
Their pool stays OPEN in the registered program and becomes SUPPORTED
in the trial. Only `title` loses its guard. If the editor also granted
Vincent `god(word)`, Vincent alone would support the title in the trial
and this pair would cease to witness failure. Cyril’s `431` remains
SUPPORTED by the earlier proof. The negative clause in Cyril warrants
neither addition. The certificate concerns what follows under each
editorial choice. It cannot establish which choice the passage warrants.

## What the search covers

[Witnesses](witnesses.md) compares readings within documents.
[Silent pairs](silent-pairs.md) asks whether substituting
one fragment for another changes a verdict. Here the question concerns
the size of a set of documents needed for a proof. We extend the
[support search](../../casaubon/supports.py) from a single query and a
bounded pool to both signs of all 436 ground atoms in the
[typed signature](../../casaubon/corpus.py). Each of the 22
[document keys](../../sources/README.md) contributes its entire mapping
or nothing. We close the union of those grants without introducing
speaker commitments or choices of reading.

A set supports a sign minimally if it proves the sign and no proper
subset does. A proof from one document outside a given triple would
therefore tell us nothing about whether the triple was minimal. This
is why the search retains all minimal supports, including alternatives
to the first proof it finds.

The 61 ground rules are acyclic, so we can compute supports for their
premises before considering a conclusion. Each direct grant supplies
a singleton support. For a rule to contribute a further support we
choose one support for each premise and take their union, discarding
strict supersets after considering all the alternatives. Every set
constructed this way proves the conclusion. Conversely, any proof
ends in a grant or a rule application, and by induction each premise
has a retained support among the documents used in its proof. Replacing
those supports by smaller ones can only shrink their union. This
justifies discarding supersets at every stage.

An independent check puts an upper bound on the number of documents
that could be essential to a proof. A direct grant needs one leaf.
At each rule we sum the bounds for the premises and take the largest
bound among the alternative routes to its conclusion. Only `united`
and `theotokos(mary)` reach three leaves. Since a minimal support
cannot contain a document unused by its proof, it suffices to check
the empty pool, 22 singletons, 231 pairs and 1,540 triples.

In every case the pooled closure equalled the union of the individual
closures. We also took each reachable sign in turn and pooled **all**
documents that failed to prove it individually. None of these pools
recovered the missing sign, which by monotonicity rules out every
smaller pool drawn from the same documents.

## What the singletons establish

The table counts each document–sign pair once, giving a direct grant
precedence when the same document also admits a proof by rule.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

The 177 supports account for 65 distinct signs, of which 46 occur as
direct grants somewhere and 19 arise only by inference. The remaining
807 signs never follow. In a language that distinguishes an explicit
denial from the absence of a proof, the count of signs matters. A single
document may suffice for each sign even when the *verdict* requires two.
In the [Nicaea mapping](../../sources/01-nicaea/case.json), for example,
`Arius` affirms `priorabsence(word)` and `325` denies it. Only together
do they yield BOTH, the sole instance of that verdict in the full pool.
Removing either witness leaves the other’s sign, while removing both
leaves the question OPEN.

Why do the two arguments with room for three witnesses never require
them? Both fragments that grant the child’s human birth (`431`, `451`)
also grant identity and divinity, and both that directly grant the Word’s
human birth (`1994`, `553`) already grant the title. Similarly, all three
suppliers of `!divided` (`451`, `553`, `2014`) supply `union` and
`!fusion`, completing the argument for `united` within each fragment.
The [general criterion for pooling](theory.md#one-theorem-about-all-selections)
explains why looking at the distribution of premises suffices, even
in a calculus that allows cycles.

## Split the argument instead

In the [original case 10 transcript](../../sources/10-premises/dialogue.txt),
A supplies the child’s birth and B the Word’s divinity. The pooled
answer changes from OPEN to SUPPORTED when B temporarily grants
identity, then to BOTH after A’s denial and back to OPEN when the
temporary commitments are discharged. To isolate the contribution of
the third premise, the following hypothetical variant assigns identity
to a third speaker. Both sessions begin without documents, commitments
or phrase readings.

```text
use none
A + born(child,mary,human)
B + god(word)
C + sameperson(child,word)
A&B&C ? theotokos(mary)
```

All three speakers together support the title, whereas each of the
seven proper subsets of their grants leaves it OPEN. The deletion trials
declare the voices with `A uses none`, `B uses none` and `C uses none`
before adding the retained grants, so that the pooled question remains
legal even when a speaker contributes nothing.

The same rules that yielded only singleton supports for the documents
thus admit an argument that requires three speakers. Before inferring
that the historical authors reasoned independently, we would need to
defend the editorial decision to treat each document as an indivisible
unit of evidence.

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
The [independent census](../../tests/test_research_hidden_bridges.py) exhausts the
bounds above without early stopping. These are Python checks. [Agda](../../agda/README.md)
checks emitted contexts and supplies no certificate for this census.
