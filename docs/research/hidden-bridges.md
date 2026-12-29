# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

Cyril of Alexandria calls Mary *Theotokos*, Mother of God, yet
denies that the divinity of the Word, God’s Son, began with her.
If the title tells us where divinity came from, the denial seems
to undo it. Read the title instead as identifying the person Mary
bore, and the difficulty shifts. What connects the human birth of
a child to the claim that the Word is God?

Suppose one witness tells us that Mary bore a child and another
that the Word is God. Even together they leave a gap. A third
witness who identifies the child with the Word would give us
reason to call Mary Mother of God. In our reading, Cyril’s second
letter to Nestorius supplies all three premises. Might other
documents divide the work among them?

Across the 22 selected documents we found no such triple.
We found no indispensable pair either. For every affirmation or
denial a group establishes, some member of that very group already
establishes it alone. A set of documents that proves a claim is
a *support* for it. The support is minimal if removing any member
leaves the rest unable to prove the claim.
**The largest inclusion-minimal support has one document.**

The [union theorem](theory.md#one-theorem-about-all-selections)
explains why it matters which premises travel together. It also
shows how a reader who checked every document in isolation could
miss a decisive change. Allow one further inference about the Holy
Spirit and two documents become indispensable to a proof, although
every document still gives exactly the same answers on its own.

## Three premises in one fragment

How much of the argument can we recover from Cyril’s denial?
In the [local catalog,
closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109)
for the fragment labelled `431`, the phrase *τὴν ἀρχὴν τοῦ εἶναι*
occurs in a negative clause which the editor renders
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.”
The editor records just one premise from this excerpt,
`!originates(mary,divine)`. The exclamation mark indicates an
explicit denial. Our evidence here is the local record. Neither the
[indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
nor the [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was consulted separately.

For the positive argument we need the editor’s account of the
wider passage. We call this assignment of premises to a fragment
its *mapping*, and each premise it supplies directly a *grant*.
The [wider mapping,
Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
attributes a human birth to the child, `born(child,mary,human)`, and
identifies him with the Word, `sameperson(child,word)`. Under the
editor’s rule `birth`, we can therefore say that the Word was born
of Mary as a human being, `born(word,mary,human)`. Changing the name
of the person leaves the birth human. Given the third grant, that
the Word is God, `god(word)`, the rule `title` now licenses the
description of Mary as Mother of God, `theotokos(mary)`.

The quoted denial plays no part in this proof. Suppose we withheld
only the identity of the child from the mapping. We could still affirm
the Word’s divinity and deny that it began with Mary, but we would
have no reason to attribute this birth to the Word. The title would
remain OPEN. Neither the affirmation nor the denial follows from
the selected evidence and rules. We call these two possible claims
the two *signs* of the question. With the full mapping the title is
SUPPORTED, meaning that only the affirmation follows. Removing the
sole document leaves it OPEN again.

Any group containing `431` can use that proof intact. To find a
group in which the witnesses need one another, we must look among
the fragments that leave us without a proof of the title. Can they
supply the missing steps for one another?

## What would certify a guard or a failure?

Suppose we first list everything each document establishes, from
its grants through all their consequences under the rules. Such a
list is the document’s *closure*. Collecting the lists gives us
everything that follows from at least one document. Pooling allows
us to go further in principle, since we combine the grants *before*
drawing conclusions. We can then use one document’s account of a
birth alongside another’s account of the person born.

Consider the last step of the proof of Mary’s title. If every
document that establishes the Word’s human birth already establishes
the title, what could a second document contribute by affirming his
divinity? The first witness might have inferred the title or
simply granted it outright. Either way we have the conclusion
before the second witness speaks. The birth serves as a **guard**
for the rule `title` because every document that supplies this
premise also proves the conclusion.

We might still need two documents to establish the birth itself.
The union theorem tells us exactly how far to pursue that worry.
When we can decide from finite tables who supplies each sign, the
pooled closure equals the union of the individual closures for every
group if and only if **each rule** has a guard.

To check this condition we need the **whole proposed program** of
rules, since another rule might give a document the same conclusion.
We use finite ground Horn rules, each specifying a list of concrete
premises (its body) and a single conclusion (its head). We record
each document’s closure under that program in a row and write $W(p)$
for the documents whose rows contain the sign $p$. For a rule with
premises $p_1,\ldots,p_k$ and head $q$, we can give either of two
certificates, records that let a reader check the result.

* **Guard.** A body position $i$ and a checked row for every document.
  Every row containing $p_i$ must contain $q$. Even a premise with
  no suppliers qualifies. A sign outside the body cannot qualify.
* **Failure.** A document key $d_i$ for each position and a checked row for each
  distinct key used. Row $d_i$ must contain $p_i$ and omit $q$. A key
  may recur. The pool enables the rule while no member supplies its head.

To see why guards suffice, work back through a pooled proof.
A direct grant already belongs to one member of the pool. For
a proof ending in a rule, apply the same argument to the shorter
proof of its guarded premise. By induction some member proves
that premise, and the guard ensures that this same member proves
the head, however the pool supplied the other premises. Conversely,
if every premise has a supplier who lacks the conclusion, choose
one such supplier per premise. Together they prove a conclusion
that eludes each of them.

**Why trust a row?** A failure depends as much on what a document
cannot prove as on what it can. Starting with the grants, we replay
a *trace*, a list of rule names. Each step must find all its premises
already present and add a conclusion we have yet to record. Induction
on the steps then gives a derivation of every entry. A final scan
checks for omissions. Whenever all the premises of a rule appear
in the row, its head must appear too. Since the row contains the
grants, induction on finite derivations now puts every derivable
sign in the row.

Together these checks identify the least closure. A trace always
exists because each application that adds a fresh head uses up one
of the finitely many signs still available. When no such application
remains, the scan succeeds.

The two inductions connect the rows to the general proof in Agda,
[Closure.Horn](../../agda/Closure.agda#L38-L87). An inclusion of
supplier sets gives `Included`. A row containing the premise but
missing the head gives `Miss`, since any proof of the head would put
it in the row, a contradiction. A signed denial alone cannot supply
this constructive refutation. A document could support both signs,
so finding a denial would still leave us to exclude every proof of
the affirmation.

Finite rows thus decide `Test` for each pair of signs. Searching the
rule body returns either `found`, with a guard, or `absent`, with a
witness for each failed inclusion. All those witnesses belong to
`Outside`, the selection of all nonsuppliers of the head, though the
chosen witnesses alone suffice to fire the rule. In Agda, guards for
all rules give `Criterion`, from which `sufficient` proves additivity,
the equality of the two closures for every selection. Given the test,
`necessary` proves the converse. The argument relating rows to proofs
and the Python checker lie outside that formal proof.

A guard must hold across the collection, whereas a single group
can expose a failure. How much evidence must a reader check in
each case?

With $n$ documents, $a$ possible signs (signed atoms), $m$ rules
and $b$ premise occurrences in total, each row needs at most $a$
rule references.
A positive certificate shares the rows across all rules, so at most
$na$ references and $m$ premise choices suffice. A failure needs only
the rows of the witnesses. Its certificate uses a rule identifier,
$k$ keys and at most $\min(n,k)a$ references. These are counts of
indices with row boundaries understood.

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

The collection’s rules contain no cycles, but the need for both
checks on a row is clearest when a rule can lead back to its own
premise. In a separate example, suppose $p\to q$, $q\to p$ and
$q,!p\to r$. A grants $p$ and B grants $!p$. A can derive $q$,
but B cannot start the cycle, so only together can they prove $r$.
Adding $p,q,r$ to B’s row would conceal that failure. The enlarged
row passes the scan, yet replay cannot justify the first step around
the cycle. A’s bare grant has the opposite defect. It passes replay
but fails the scan. Adding $\varnothing\to q$ lets B derive $r$
alone, though now the unconditional rule witnesses failure at the
empty pool.

## Does the stricter reading need a third witness?

In the [Spirit clause of the creed attributed to Constantinople
in 381](../../sources/catalog.json#L80-L94), the Holy Spirit receives
worship together with the Father and the Son. Our reading of the
[synodal letter of 382 to the western bishops, confession of the
Trinity](../../sources/03-constantinople/case.json#L21-L31) supplies
a different premise, that the Spirit is uncreated. Would a reader
who accepted both premises have grounds to say that the Spirit
shares the Father’s divine nature?

The [experimental Spirit rule](theory.md#a-rule-invisible-on-every-individual-document)
allows that step. Only `381` supplies the worship premise, while
only `382` and the Latin creed known as the *Quicumque* supply
the denial that the Spirit was created. **The rule changes none
of the 22 individual closures precisely because no document can
use it alone.** Yet the question of shared divine nature, OPEN
even for the whole collection under the registered rules, becomes
SUPPORTED for either pairing of `381` with a supplier of the denial.
Each partner is indispensable within its pair.

A reader might accept both premises and still ask what entitles
us to infer a *shared* nature. Suppose we also require a statement
that there is only one divine essence. The mapping of the letter
of 382 supplies that count, so pairing it with the creed of 381
would give the same answer under either rule. Only when we put
the *Quicumque* in the letter’s place can we tell the readings
apart. In the [Spirit clause following *Filius a Patre solo*](../../sources/catalog.json#L222-L237),
*nec creatus* denies creation of the Spirit. The [mapping of that
clause](../../sources/13-procession/case.json#L13-L22) supplies no
count of essences, so the stricter rule leaves that pair’s question
OPEN. The inference in each trial is the editor’s proposal.
The wording and the premises
assigned to the fragments stay fixed.

The order in which we consult the witnesses can make the stricter
reading look more demanding than it is. For worship, denial of creation
and the count of essences respectively, the [supplier audit](../../casaubon/theory.py)
in document registration order gives `381`, `382` and `362`. The last
is a genuine source for the count in the [*Tomus ad Antiochenos*
§§5–6](../../sources/02-hypostasis/case.json#L4-L13). Yet removing it
costs us nothing. The letter already does two jobs, so the witnesses
in premise order are **`381`, `382`, `382`**. Neither document alone
proves `sameessence(spirit,father)`. The failure lies at the proposed
rule itself, where every premise has a supplier who lacks the conclusion.

With `Quicumque` in place of `382`, all three documents become
indispensable under the stricter rule. Allow both inferences together
and we can again dispense with `362`, this time because the shorter
rule proves the same conclusion. Reporting the stricter rule beside
that reduced pair would attribute to the Latin fragment a premise
its mapping lacks. An explicit count in the selected passage would
remove this distinction. We used local mappings and catalog
excerpts. The [parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
[council collection](https://www.papalencyclicals.net/councils/ecum02.htm),
[Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp)
and [*Tomus*](https://www.newadvent.org/fathers/2818.htm) were not
consulted separately.

How can we check the last step without overlooking another route?
In an acyclic program consider the first conclusion with an unguarded
rule, taking prerequisites before their consequences. The union
theorem applies to the earlier part of the program, since no later
rule can establish an earlier sign. Thus for **every** rule giving
this conclusion, each premise provable in a pool already occurs in
some member’s closure. Within the audit’s witness pool no member
proves the conclusion, so a guarded rule cannot fire there either.

We can therefore [try deleting each witness](../../casaubon/supports.py)
while checking all unguarded routes to that conclusion against the
remaining rows. A deletion that loses the conclusion can never succeed
after further losses, by monotonicity. One pass leaves an
inclusion-minimal pool. We name a rule that still fires and assign a
surviving witness to each premise.

Now keep all four documents on the desk. Consult them in the order
`381`, `Quicumque`, `362`, `382` and the first three supply the
strict rule’s premises in turn. Deletion leaves all three in place
because it cannot bring the letter into an argument that began
without it. In the order `381`, `382`, `362`, `Quicumque`, we have
everything we need by the second document. If we want to know how
few witnesses the stricter reading requires, we must allow a change
of witnesses as well as a withdrawal.

The same argument about earlier premises gives an exact test.
At the first failing head $q$ we restrict the whole pool to
documents outside $W(q)$, since a member that already proves $q$
would defeat the example. A pool covers a particular rule’s premises
if it meets every set $W(p_i)\setminus W(q)$ for that rule. Within
the restricted collection, a
pool proves $q$ **if and only if it covers the premises of at
least one such rule**. A cover suffices by applying the rule.
Conversely, a direct grant of $q$ is excluded, and the earlier
premises of any last step must have individual suppliers in the
pool. A guarded route has an empty supplier set for at least one
position after the restriction. Comparing the remaining routes at
each size, we can stop once we have collected every cover at the
first successful size. The smallest audit pool for this head
already gives an upper bound.

Under the strict rule alone, **the unique minimum is `381` with
`382`** in either order. Only the letter can supply both the denial
and the count alongside the creed of 381. Allow both trial rules
and the minimum stays at two, yet the Latin creed can now take the
letter’s place. The pair with the letter licenses either last step,
whereas the pair with the Latin creed licenses only the shorter one.
Recording just the number would conceal precisely what the reader
who insists on a count has asked us to establish.

Even the letter’s count raises a [question about whom it
includes](../studies/03-constantinople.md#does-shared-worship-establish-unity-of-essence). If the confession
already attributes one and the same essence to Father, Son and
Spirit, a reader might take the letter alone as sufficient.
Conversely, counting one divine essence without settling whether
the Spirit belongs within that count leaves the inference in need
of a warrant. Deciding between these readings would require checking
the scope of the confession in the letter itself. Neither experimental
rule changes the registered reading.

## Can a guarded addition break the result?

In the two-premise trial every old guard survived because the
individual closures stayed fixed. Only the added rule needed
checking, and neither premise could guard it. But suppose we
add a rule that has a guard of its own.
By making a new premise available to a document, it can still
deprive an older rule of its guard.

For an extension by rules alone, write
$\Delta(p)=W'(p)\setminus W(p)$ for the new suppliers.
**An old guard $p$ for $q$ survives exactly when
$\Delta(p)\subseteq W'(q)$.** All the old suppliers keep their
proofs of the head, so only a new supplier can break the inclusion.
Even then another position may guard the rule.

For Mary’s title, the guard at risk is the Word’s human birth.
How much does a writer tell us about that birth by saying that
the Word united himself to humanity? In
[Vincent, *Commonitorium* XIV, analogy of soul and flesh](../../sources/catalog.json#L285-L301),
the [mapping for `Vincent14`](../../sources/05-chalcedon/case.json#L28-L38)
reads *uniendo se homini* as `union`. It also denies that the Word
himself changed (`!changed`) or that the divine and human fused
(`!fusion`). Since the excerpt names no mother, a narrow reading
leaves the circumstances of birth unstated. The question of
divinity arises separately. The words *Verbum Deus*, God the Word,
make a further grant of `god(word)` plausible, though the mapping
omits it. The [Latin Library edition](https://thelatinlibrary.com/vicentius.html)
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
the document keys in premise order and the traces for each document.

~~~json
["title", ["Vincent14", "325"], {"Vincent14": ["incarnation"], "325": []}]
~~~

The first trace adds only the birth to Vincent’s three grants.
The second is empty because the Nicene grants already give us all
that follows from them. Under the registered rules the title is OPEN
for each document and for the pair. In the trial each still leaves
the title OPEN, yet the pair gives SUPPORTED. Vincent supplies the
birth that Nicaea lacks and Nicaea supplies the divinity missing
from the mapping of Vincent. Only `title` loses its guard.

Here a reader checking all the individual answers could detect
the change by asking about the birth, even though asking about
the title would miss it. In the Spirit experiment no individual
question could reveal the change.

The force of the example depends on what we take Vincent to have
said. If we recorded `god(word)` on the strength of *Verbum Deus*,
Vincent alone would support the title in the trial and this pair
would cease to witness failure. With the registered rules even
that fuller reading leaves the title OPEN for Vincent, since we
still lack the birth. Cyril’s negative clause warrants neither
editorial addition, and the earlier proof in `431` still gives
SUPPORTED for the title.

## Which argument needs the fewest witnesses?

In the [Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
the mapping of `381` assigns shared worship to the Spirit clause
and the Word’s divinity to the clause on the Son. The same creed can
therefore take the place of Nicaea in the argument about Mary while
retaining its role in the argument about the Spirit. Keep `381`,
`Quicumque` and `362`, bring in `Vincent14` as the fourth witness,
and allow both the strict Spirit inference and the inference from
union to human birth. Both remain editorial experiments.

If we take conclusions in the checker’s prerequisite order, the first
failure concerns the Spirit. To establish that the Spirit shares the
Father’s essence we need all three of the original witnesses. Yet **the only pair that
establishes anything new is `381` with `Vincent14`**. Vincent supplies
the birth by inference and the creed supplies divinity, in that order
in the rule `title`. Of the sixteen selections, four contain the pair
and two contain the Spirit triple. Only the full selection contains
both, so five selections gain a conclusion through pooling. Under
the registered rules none does.

The difference turns on what we credit to Vincent. If *uniendo se
homini* leaves the birth unstated and we withhold the inference,
the triple remains the shortest failure. Granting divinity on the
strength of *Verbum Deus* while allowing the inference also leaves
the triple shortest, for the opposite reason. In the first reading
even the pair lacks a proof of the title. In the second Vincent can
prove it alone. To defend the pair we would need grounds for reading
Mary’s maternity into the union while withholding a claim to divinity
from the very phrase that identifies the Word as God.

Why can we find the shortest failure by looking only at individual
suppliers? A later conclusion may depend on a premise that the pool
alone establishes. The [union theorem](theory.md#one-theorem-about-all-selections)
gives a stronger test when applied to **each selection**. In any
failing pool take the earliest sign in prerequisite order that no
member proves alone but the pool proves. It cannot be a direct grant.
Every premise of its last rule comes earlier, so each has an individual
supplier in this pool. The pool thus covers that rule while avoiding
all suppliers of its head. Conversely, any such cover gives a new
sign by one application of the rule.

We can therefore compare covers across all heads, finishing the first
successful size to keep every tie. A smallest failing pool cannot have
a member unused by its cover, since dropping that member would leave
a smaller failure. Every smallest pool consequently appears with at
least one rule and a supplier for each premise. A later step that
requires a pooled premise may be absent from this list even when its
conclusion follows. The list answers how little evidence can expose
a failure. It cannot tell us how many witnesses a different proof
might require.

## What the search covers

Why count either of Vincent’s trial pairs when Cyril already gives
us the title? Remove the creed from either pair and Vincent cannot
complete the argument. Cyril’s proof can help only if we bring in
a different witness. Allowing that substitution would hide the very
dependence we set out to find.
For the same reason a search for a triple must keep every minimal
support, however many shorter proofs we have found elsewhere.

[Witnesses](witnesses.md) compares readings within documents and
[Silent pairs](silent-pairs.md) asks whether substituting one fragment
for another changes a verdict. Here we return to the registered rules
to ask how many documents a proof can require. We extend the
[support search](../../casaubon/supports.py) from a single query and a
bounded pool to both signs of all 436 ground atoms in the
[typed signature](../../casaubon/corpus.py). These atoms are the
claims we can form by filling each place in a predicate with a
name of the right kind, as when we specify a person, a mother
and a nature for a birth. Each of the 22
[document keys](../../sources/README.md) contributes its entire mapping
or nothing. We close the union of those grants without introducing
speaker commitments or choices of reading.

The 61 ground rules are acyclic. Since no chain of inferences
leads back to its starting point, we can settle the supports for
each premise before considering the conclusion. A direct grant gives
us a singleton support, a set containing just one document. For a
rule, we choose one support for each premise and take their union.
Every such union proves the conclusion.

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

The second row is where we might have expected to find a role
for a second witness. All 63 supports there require inference,
including Cyril’s proof of the title, yet each proof can be
completed within one document. In the first row we have no such
need to infer anything, even when a proof by rule is also available.
Together the 114 direct grants and 63 inferred supports give 177
supports for just 65 distinct signs, since several documents can
establish the same sign. Of these signs, 46 occur as direct grants
somewhere and 19 arise only by inference. The remaining 807 signs
never follow.

Two witnesses can still be indispensable to a *verdict*.
In the [Nicaea mapping](../../sources/01-nicaea/case.json),
the letter of Arius (`Arius`) affirms that the Son did not exist
before the Father begot him, `priorabsence(word)`, and the council
(`325`) denies it. Only together do they yield BOTH, the sole
instance of that verdict in the full pool. Each side of the
disagreement has its own witness. Removing either leaves the
other’s sign, while removing both leaves the question OPEN.

Why do even the two arguments with room for three witnesses need only
one? The fragments that grant the child’s human birth (`431`, `451`)
also grant identity and divinity, so each can follow the argument we
traced in Cyril. The two that grant the Word’s human birth directly
(`1994`, `553`) already grant the title. Every supplier of the Word’s
human birth thus establishes the title, though by different routes.

In the other argument the editor takes union without fusion or
division as sufficient for a particular reading of the claim that
Christ has one incarnate nature (`united`). All three fragments
that deny division (`!divided`) also affirm union (`union`) and
deny fusion (`!fusion`). Each of `451`, `553` and `2014` can therefore
complete the proof. Here the guard brings the other premises with
it, whereas a witness to the Word’s birth might simply grant the
title. The [general criterion for pooling](theory.md#one-theorem-about-all-selections)
covers both routes, even in a calculus that allows cycles.

## Split the argument instead

What happens if we let speakers offer just the premises they
choose? We can then separate the claims that travel together in
`431` without changing a single rule. In the
[original case 10 transcript](../../sources/10-premises/dialogue.txt),
A supplies the child’s birth and B the Word’s divinity. Their pooled
answer is OPEN until B temporarily identifies the child with the Word.
The speakers can now attribute the birth described by A to the very
person B calls divine, and the title becomes SUPPORTED. When A denies
the title, the pool yields BOTH. Ending the temporary discussion
removes the identity premise along with the denial, leaving the
title OPEN again.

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
Cyril’s letter supplies in full. The Spirit experiment held the
documents fixed and changed what a reader could infer. Here we
kept the rules fixed and changed what a witness could contribute.
Either choice can make collaboration indispensable.

For each sign a group of the selected documents proves under the
registered rules, we can always find a witness within the group
that proves it alone. The witness can vary from one sign to the
next. Before inferring that the historical authors reasoned
independently, we would have to defend both the inferences we
allow and our decision to treat each fragment as an indivisible
unit of evidence.

## Reproduce offline

From the repository root run

```sh
python3.12 -B -m unittest tests.test_structure_criterion tests.test_research_hidden_bridges tests.test_warrant_support_sets
```

The [certificate test](../../tests/test_structure_criterion.py) checks
22 registered rows with 63 rule applications and 61 guards. It reads
the printed JSON above and rejects copies that omit the certificate
or its birth inference. It also rejects a missing guard, a circular
derivation and an incomplete row.

The [labelled examples](../../tests/test_warrant_support_sets.py)
call `first_supplier_failure` with the whole trial program. They check
the strict trial against backward search from the grants of each of
the 22 documents and test every subset of the two example pools.
They also compare `minimum_supplier_failures` with independent
individual and pooled proofs for all 16 selections of the four
documents in each order, first with the strict rule alone and then
with both rules. For the selection that replaces `382` with `Vincent14`,
they compare `global_minimum_supplier_failures` with backward proofs
for all sixteen subsets under the registered rules and under the
combined birth and strict Spirit trials. A separate example checks
ties at different heads and a step requiring a pooled premise.

The [independent census](../../tests/test_research_hidden_bridges.py)
exhausts the bounds above without early stopping. To keep the pooled
question legal even when a speaker contributes nothing, the deletion
trials declare the voices with `A uses none`, `B uses none` and
`C uses none` before adding the retained grants. To check both
readings of the Spirit argument, run
`python3.12 -B -m unittest tests.test_structure_bridge`.
These are Python checks. [Agda](../../agda/README.md) checks emitted
contexts and supplies no certificate for this census.
