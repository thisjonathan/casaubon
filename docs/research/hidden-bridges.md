# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

How many witnesses would it take to justify calling Mary
*Theotokos*, Mother of God, as Cyril of Alexandria does?
Suppose we cite Cyril’s second letter to Nestorius for the
claim that Mary bore a child in his humanity. We turn to
the Council of Chalcedon to identify that child with the Word, God’s Son,
and to the Council of Nicaea for the claim that the Word is God.
If the person Mary bore is God, we have grounds for the title.

We could drop both councils and still make the whole argument.
On the editor’s reading, Cyril’s letter also identifies the
child with the Word and affirms the Word’s divinity. Could
three documents divide the work so that losing any one of
them would cost us the conclusion?

We compared 22 documents, taking each with all the premises
the editor assigns to its selected passages. Under Casaubon’s
registered rules, **for each affirmation or denial a group can
establish, some member of that group can establish it alone**.
The witness can vary with the claim.

We can see why one witness suffices for Mary’s title by tracing
the argument back to the account of the birth. We then ask what
would let several witnesses establish something new together.
For the claim that the Holy Spirit shares the Father’s divine
nature, we try two different rules and find that a third witness
can be indispensable under the stricter one. Finally, we return
to the registered rules and let speakers offer the premises of
Cyril’s argument separately.

## Three premises in one fragment

How much of Cyril of Alexandria’s second letter to Nestorius do
we need to justify calling Mary *Theotokos*, Mother of God?
In the [closing explanation of the title Theotokos](../../sources/catalog.json#L95-L109),
the phrase *τὴν ἀρχὴν τοῦ εἶναι* occurs in a negative clause.
The local catalog lists the passage under the document key `431`.
The editor renders the clause as
“Not as though the nature of the Word, that is, his divinity, took its
beginning from the holy Virgin.”

The editor records just one premise from this excerpt,
`!originates(mary,divine)`. The exclamation mark indicates an
explicit denial. Our evidence here is the local record. Neither the
[indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
nor the [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was consulted separately.

If the title meant that Mary gave divinity its beginning, Cyril’s
denial would count against it. On the editor’s reading the title
identifies the person Mary bore. To see whether it follows, the
editor leaves the title itself out of the premises assigned to
the letter. We call such an assignment a *mapping* and each
premise it supplies directly a *grant*.

The [wider mapping of Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
supplies three premises for the title. The editor takes Cyril to
say that Mary bore a child in his humanity, that the child is the
Word, God’s Son, and that the Word is God.
The first two premises let us attribute the birth to the Word
while still describing it as human. The rule `birth` expresses
this step by combining
`born(child,mary,human)` with `sameperson(child,word)` to give
`born(word,mary,human)`. The rule `title` combines that conclusion
with `god(word)` to give `theotokos(mary)`. The quoted denial
plays no part in either step.

If we keep the rest of `431` but withhold the identification of
the child with the Word, we can still affirm the Word’s divinity
and deny that it began with Mary. We lose the reason to attribute
this birth to the Word. Mary’s title is OPEN because the selected
evidence and rules yield neither the affirmation nor the denial
of the title. These are the two
*signs* of the question. Restoring the identity gives SUPPORTED,
the affirmation alone. Removing the sole document leaves the
question OPEN again.

Could another document supply the same argument? In the whole collection only
`431` and the definition of Chalcedon (`451`) grant the child’s
human birth. Both identify the child with the Word and affirm
the Word’s divinity. Whichever we cite for the birth, we can
cite that same document for the whole argument.

We could also begin one step later. Both the Catholic–Assyrian
Common Christological Declaration (`1994`) and Constantinople II
(`553`) grant directly that Mary bore the Word in his humanity.
Both also grant the title itself.
In the council’s mapping the birth comes from Anathemas 2–3
and the title from Anathema 6. We have both as soon as we
select the council because we take those passages together.

## What would certify a guard or a failure?

Suppose a proof that Mary is Mother of God cites three documents. How can
we tell whether we need all three? We call a document a *supplier*
of a claim if it grants the claim or can establish it alone.
Only four documents supply the claim that Mary bore the Word in
his humanity, two by inference and two by direct grant.

A premise **guards** a rule if every document supplying that premise
also establishes the conclusion. All four witnesses establish Mary’s
title, so the Word’s human birth is a **guard** for the rule `title`.
To apply the rule we still need the premise that the Word is God.
The guard tells us *where to find* the conclusion, even if the
witness grants it directly.

Checking the last step alone would leave a gap. What if a group
could establish the Word’s human birth when none of its members
could? Our list of four would tell us nothing about that group.
This is why we traced the argument back to the child’s birth.
It guards the earlier rule `birth`, since both witnesses to it
can identify the child as the Word. No rule derives the child’s
birth, so any group using this route must include one of those
two witnesses.

Imagine giving each document a page on which we list its grants
and everything we can infer from them. This is its *closure*.
Taking the union of several pages means keeping every sign that
appears on at least one. Pooling means starting with the combined
grants and drawing all the inferences afresh. Anything on a single
page will still follow. Could a new sign appear?

The [union theorem](theory.md#one-theorem-about-all-selections)
generalizes this argument. We fix the documents with their grants
and the rules for drawing conclusions from them. Each rule has
finitely many concrete premises and one conclusion. When finite
tables tell us who supplies each sign, **pooling gives exactly the
union of the individual closures for every selection if and only
if every rule has a guard.**

Suppose every rule has a guard. A pooled proof may simply cite
a grant. If it ends in an inference, we follow the proof of the
premise that guards the last rule. Each step takes us to a
shorter proof until we reach a direct grant from a document
in the selection. Going forward again, the definition of a guard
ensures that this same document supplies each successive
conclusion, perhaps by a different argument.

Conversely, if a rule has no guard, each premise has a supplier
who cannot establish the conclusion alone. Choosing one such
document for each premise gives us a pool that can apply the rule
even though none of its members can establish the conclusion.

How do we know a witness lacks the conclusion? If we stopped
at `birth` on Cyril’s page, it would look as though we could
establish that Mary bore the Word in his humanity yet had no
grounds for calling her Mother of God.

Each page becomes a row in a table, subject to two checks.
Starting from the grants, we replay a *trace*, a list of rule
names. Each step must find its premises already present and add
a fresh conclusion. Cyril’s unfinished page would pass this check.
To catch omissions we scan the **whole proposed program** of rules,
since several routes may lead to the same conclusion. Whenever
a rule’s premises appear in the row, its conclusion must appear
too. Finding both the birth and the Word’s divinity would expose
the missing title.

A *certificate* records which rows to check and what to look for.
A rule of the kind we use, called a *ground Horn rule*, lists concrete
premises (its *body*) and one conclusion (its *head*). We write
$W(p)$ for the documents whose rows contain sign $p$. For a rule
with $k$ premises $p_1,\ldots,p_k$ and head $q$, we can certify
either that a premise guards the rule or that pooling adds a
conclusion.

* **Guard.** Choose a position $i$ in the body and check every row.
  Every row containing $p_i$ must contain $q$. A premise with no
  suppliers qualifies. A sign outside the body cannot qualify.
* **Failure.** Give a document key $d_i$ for each position and
  check one row per distinct key. Row $d_i$ must contain $p_i$
  and omit $q$. One document may supply several premises.

<details>
<summary>Why the two checks suffice and how much evidence they require</summary>

Replay justifies every entry by induction on the steps. Conversely,
since the row contains the grants and passes the scan, induction
on proof length puts every derivable sign in the row. Together
these checks identify the least closure. A trace always exists
here because each fresh conclusion uses up one of finitely many
signs. When no rule can add another, the scan succeeds.

These two inductions connect the rows to the general proof in Agda,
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

The registered rules have no cycles. A separate example with a
cycle shows why a scan alone could let us invent a proof. Suppose
$p\to q$, $q\to p$, and $q,!p\to r$. A grants $p$ and B grants
$!p$. A can derive $q$, but B cannot start the cycle, so only
together can they prove $r$. Adding $p,q,r$ to B’s row would
conceal that failure. The row passes the scan, yet replay cannot
justify the first step around the cycle. A’s bare grant passes
replay but fails the scan because $q$ is missing.

Adding $\varnothing\to q$ lets B derive $r$ alone. Now the
unconditional rule itself witnesses failure. At $k=0$ the empty
list of keys suffices. Although every document proves $q$, it
follows even in the empty pool, where the union of the individual
closures contains nothing.

At the other extreme the bound of $k$ distinct keys is sharp.
Suppose the sole rule has a fresh, ungranted head and each of its
$k\ge 2$ distinct premises has a different sole supplier. Only
a pool containing all $k$ can apply it.

With $n$ documents, $a$ possible signs (signed atoms), $m$ rules,
and $b$ premise occurrences in total, each row needs at most $a$
rule references. Sharing rows across rules gives a bound of $na$
references and $m$ premise choices for a positive certificate.
A failure uses a rule identifier, $k$ keys, and at most
$\min(n,k)a$ references. These counts assume indices
with row boundaries understood.

With indexed inputs and constant-time membership, replay and the scan
cost $O(a+m+b)$ per row, including initialization from distinct grants,
since each rule can fire at most once in a valid trace. Checking the
chosen guards then takes $O(nm)$ membership tests plus validation of
the choices. A failure adds $O(k)$ position checks. We can also
recompute the rows to save transmitting them. Neither approach requires
enumerating subsets or expanding shared derivations into trees.

</details>

In the reference edition we checked the 22 rows and found a
guard for each of the 61 registered rules. So if three documents
together establish a sign, we can follow the guards back to one
of the three that establishes it alone. Either pair containing
that witness will do. This answers our opening question for the
selected passages taken together under each document key. It
leaves open which witnesses a writer actually relied on.

## Does the stricter reading need a third witness?

What would entitle us to say that the Holy Spirit shares the
Father’s divine nature? We keep all 22 mappings fixed and try two
inferences. The stricter one requires an extra premise. Whether
that costs us another witness depends on who supplies it.

In the [Spirit clause of the creed attributed to Constantinople
in 381](../../sources/catalog.json#L80-L94), the Spirit receives
worship together with the Father and the Son. Our reading of the
[synodal letter of 382 to the western bishops, confession of the
Trinity](../../sources/03-constantinople/case.json#L21-L31) supplies
the denial that the Spirit was created. Even with both premises
and the rest of the collection, the registered rules leave the
question OPEN. They yield neither an affirmation nor a denial.

A reader might reason that an uncreated Spirit who receives
worship together with the Father and the Son must share the
Father’s essence. We add just this inference to the registered
rules. The [experimental Spirit rule](theory.md#a-rule-invisible-on-every-individual-document)
takes shared worship and the denial of creation as grounds for
`sameessence(spirit,father)`.

Only `381` supplies shared worship. Only `382` and the Latin creed
known as the *Quicumque* deny that the Spirit was created. Since
the two lists have no witness in common, **no document can use
the new rule alone**. All 22 individual closures stay fixed.
Yet `381` with either witness to the denial now gives SUPPORTED.
Removing either member leaves the question OPEN again. Each
premise thus has a supplier who lacks the conclusion, exactly
what we need to show that neither premise guards the rule.

Another reader might accept both premises and still ask what entitles
us to infer a *shared* nature. Suppose we also require a statement
that there is only one divine essence. The mapping of the letter
of 382 supplies that count, so pairing it with the creed of 381
gives SUPPORTED under either rule. To tell the readings apart,
we put the *Quicumque* in the letter’s place.

In the Latin creed’s [Spirit clause following *Filius a Patre solo*](../../sources/catalog.json#L222-L237),
*nec creatus* denies creation of the Spirit. The [mapping of that
clause](../../sources/13-procession/case.json#L13-L22) supplies no
count of essences. Neither does the mapping of the creed of 381.
The shorter rule gives this pair SUPPORTED, while the stricter
rule leaves the question OPEN. Within each pair we vary only
the editor’s proposed inference, keeping the wording and the
assigned premises fixed.

Three premises need not mean three witnesses. For worship,
denial of creation, and the count of essences, the
[supplier audit](../../casaubon/theory.py) takes the first eligible
document in registration order for each premise, excluding any
that can establish the conclusion alone. It returns
`381`, `382`, and `362`. The [*Tomus ad Antiochenos*
§§5–6](../../sources/02-hypostasis/case.json#L4-L13) (`362`) supplies
the count, but the letter of 382 supplies it too. We can drop
the *Tomus* and cite the letter twice. In premise order the
witnesses are **`381`, `382`, `382`**.

If we keep the *Tomus* and replace the letter with the *Quicumque*,
each of the three now does something neither of the others can do.
Without the creed of 381 we lose shared worship, without the
*Quicumque* we lose the denial of creation, and without the
*Tomus* we lose the count. Under the strict rule alone, these three
establish what every pair among them misses.

A group that proves a sign is a *support* for it. This triple
is a *minimal support* under inclusion because removing any
member costs us the conclusion. The shorter proof with the
letter requires a witness outside the triple.

If we allow both rules together, we can again dispense with
`362`, this time because the shorter rule applies. Crediting
the strict rule for the surviving pair’s success would silently
supply the Latin fragment with a count its mapping lacks. An
explicit count in the selected passage would remove this distinction.
We used local mappings and catalog excerpts. The [parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
[council collection](https://www.papalencyclicals.net/councils/ecum02.htm),
[Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp),
and [*Tomus*](https://www.newadvent.org/fathers/2818.htm) were not
consulted separately.

Dropping the *Tomus* defeated one argument but left another intact
when we allowed both rules. How can we tell from the individual
rows whether *any* argument survives a deletion? We have to check
every route to the same conclusion, and a premise might itself
require several witnesses.

In an acyclic program we can put prerequisites before their
consequences. Consider the first conclusion in that order for
which a rule lacks a guard. In this trial it is the claim that
the Spirit shares the Father’s essence. Every premise of a rule
for this conclusion comes earlier.
The rules for those earlier signs all have guards, and omitting
later rules cannot affect their proofs. We can therefore apply the
union theorem to the earlier rules alone. For **every** route to
this first failing head, any premise the pool can prove has an
individual supplier in it. A guarded route cannot work in the
audit’s pool, for then the supplier of its guard would already
prove the head alone.

We can now [try deleting each witness](../../casaubon/supports.py)
and keep the deletion if any unguarded route still works with
the surviving rows. Once a deletion costs us the conclusion,
taking away more evidence cannot restore it. This property, called monotonicity, makes one
pass enough. We can then name a rule that still applies and a
surviving witness for each premise.

Once no further deletion is possible, have we found the fewest
witnesses? Suppose we allow only the stricter of the two additions.
With the four documents in the order `381`, `Quicumque`, `362`, `382`,
the audit picks the first three. Deleting from that triple can
never bring the letter into the proof. In the order `381`, `382`, `362`,
`Quicumque`, the first two suffice. To find the minimum we must
allow substitutions.

For the first failing head $q$, we can search for substitutions
among all documents outside $W(q)$, the set of its individual
suppliers. A document that proves $q$ alone would defeat the
example. Within this restricted collection,
**a pool proves $q$ exactly when it covers all the premises of
at least one rule for $q$**. To cover a rule the pool must include
at least one document from each set $W(p_i)\setminus W(q)$.
One document may do several jobs, as the letter does.

A cover lets us apply the rule. Conversely, with direct grants of
$q$ excluded, every proof ends in a rule whose earlier premises
must have individual suppliers in the pool. A guarded route drops
out because at least one of its supplier sets is now empty. We
compare the remaining routes in order of pool size, finishing the
first successful size to keep every tie. The smallest pool found
by the audit sets an upper bound.

Under the strict rule alone, **the unique minimum is `381` with
`382`** in either order. Only the letter supplies both the denial
and the count alongside the creed. Allow both rules and the minimum
stays at two. That figure conceals a difference important to the
reader who insists on a count. The pair with the letter licenses
either last step, while the pair with the Latin creed now succeeds
only by the shorter route.

Even the letter’s count raises a [question about whom it
includes](../studies/03-constantinople.md#does-shared-worship-establish-unity-of-essence). If the confession
already attributes one and the same essence to Father, Son, and
Spirit, a reader might take the letter alone as sufficient.
Conversely, counting one divine essence without settling whether
the Spirit belongs within that count leaves the inference in need
of a warrant. Deciding between these readings would require checking
the scope of the confession in the letter itself. Neither experimental
rule changes the registered reading.

## Can a guarded addition break the result?

Neither proposed rule for inferring that the Spirit shares the
Father’s essence has a guard on our reading of the letter of 382.
No witness supplies all the premises of either rule, so the
individual rows stay fixed and all the old guards survive. Could
we prevent any gain from pooling simply by insisting that each
rule we add have a guard of its own?

We set aside both Spirit rules and return to the four witnesses
to the Word’s human birth. We could rely on any of them for
Mary’s title. Suppose a new inference lets us attribute that
birth to the Word on the authority of a fifth document. Unless
this witness also supplies the title, the birth no longer guards
the old rule.

Suppose we add rules but leave every document’s grants fixed.
For a premise $p$ of a rule with conclusion $q$, let $W(p)$ and
$W'(p)$ be its suppliers before and after the addition. We write
$\Delta(p)=W'(p)\setminus W(p)$ for the new suppliers.
**An old guard $p$ for $q$ survives exactly when
$\Delta(p)\subseteq W'(q)$.** All the old suppliers keep their
proofs of the head, so only a new supplier can break the inclusion.
Even then another position may guard the rule.

Could we count Vincent of Lérins as a witness to the birth on
the strength of his claim that the Word united himself to
humanity? In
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
Any document supplying its sole premise can apply the rule
unaided, so that premise guards it. Under this extension,
`Vincent14` and the [wills fragments](../../sources/07-wills/case.json#L4-L39)
(Constantinople III, `681`, Exposition, following the five synods,
and the Anglican–Oriental Orthodox Agreed Statement, `2014`, §§4–5)
newly supply the Word’s human birth. Of these, only `681` already
supplies the title.

Vincent therefore witnesses the failure of the old guard. To show
that the other premise of `title` cannot take its place, we need a
document that supplies `god(word)` without establishing the title.
We have one in [Nicaea, `325`, Profession §1](../../sources/01-nicaea/case.json#L8-L14)
([council link](https://www.papalencyclicals.net/councils/ecum01.htm),
unconsulted). The complete failure certificate gives the rule name,
the document keys in premise order, and the traces for each document.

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

Suppose we allow both the strict Spirit inference and the
inference from union to human birth. If we stop at the first
conclusion that pooling adds, could we miss an argument that
needs fewer witnesses?

In the [Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
the mapping of `381` assigns shared worship to the Spirit clause
and the Word’s divinity to the clause on the Son. The same creed can
therefore take the place of Nicaea in the argument about Mary while
retaining its role in the argument about the Spirit. For this
editorial experiment we pair the creed of 381 with Vincent’s
*Commonitorium* XIV (`Vincent14`) and include two more witnesses.
The *Quicumque* denies that the Spirit was created, and the
*Tomus ad Antiochenos* (`362`) supplies the count of one divine
essence. Together with the creed’s testimony to shared worship,
these are the three premises of the strict Spirit rule.

The checker considers premises before their consequences. In
that order the first gain from pooling is the claim that the
Spirit shares the Father’s essence. We need all three witnesses
to the premises of the strict rule. Yet **the only pair that
establishes anything new is `381` with `Vincent14`**.
From Vincent’s account of union we infer that Mary bore the Word
in his humanity. The creed affirms the Word’s divinity. These are
the premises, in order, for calling Mary Mother of God by the rule
`title`.

Of the sixteen selections, four contain the pair
and two contain the Spirit triple. Only the full selection contains
both, so five selections gain a conclusion through pooling. Under
the registered rules none does.

Two readings of Vincent leave the triple shortest for opposite
reasons. If we withhold the inference from *uniendo se homini*,
even the pair lacks a proof of the title. If we allow it and grant
divinity on the strength of *Verbum Deus*, Vincent can prove the
title alone. To defend the pair we would need grounds for reading
Mary’s maternity into the union while withholding a claim to
divinity from the very phrase that identifies the Word as God.

In searching for the smallest group that gains a conclusion by
pooling, can we always rely on what each document supplies alone?
A later conclusion may depend on a premise that the pool alone
establishes. The [union theorem](theory.md#one-theorem-about-all-selections)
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

Across the whole collection, Cyril’s second letter to Nestorius
alone suffices for calling Mary Mother of God. A search for the
fewest witnesses to the title would miss both of Vincent’s trial
pairs. Yet within each pair, removing the creed of Nicaea or that
of 381 costs us the proof of the Word’s divinity.

Under the registered rules the guards tell us that no three
documents need each other in this way. To check that answer
independently, we return to the reference edition and keep every
minimal support.

We can [compare readings within documents](witnesses.md) or ask
[whether substituting one fragment for another changes a verdict](silent-pairs.md).
Here we vary which documents we take together. We extend the
[support search](../../casaubon/supports.py) from a single query and a
bounded pool to both signs of all 436 ground atoms in the
[typed signature](../../casaubon/corpus.py). These atoms are the
claims we can form by filling each place in a predicate with a
name of the right kind, as when we specify a person, a mother,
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

For an independent check we need a bound on the documents required
by a *whole proof*. The bound of $k$ witnesses for a single unguarded
rule counts one supplier per premise. The rule for Mary’s title
has only two premises, yet the proof of the Word’s human birth
can have two premises of its own.

Think of the proof as a tree with a direct grant at each leaf.
Count one for a grant, add the counts of the premises at each
rule, and take the largest count where routes differ. The two
leaves for `birth` and the one for `god(word)` allow three for
`theotokos(mary)`. Only `united`, one reading of the claim that
Christ has one incarnate nature, also reaches three.

Cyril’s letter supplies several leaves, but every document in a
minimal support must supply at least one. Otherwise we could
remove it and keep the proof. The leaf count thus limits the
search to the empty pool, 22 singletons, 231 pairs, and 1,540 triples.

For every pool up to that bound the pooled closure equalled the
union of the individual closures. A second check works from the
other end. For each reachable sign we pooled **all** the documents
that failed to prove it individually. If any smaller group of them
could prove it, adding the rest would preserve the proof. None of
these largest possible pools recovered the missing sign.

## What the singletons establish

Can two documents be indispensable to a disagreement even if
one suffices for each side? Under the registered rules we count
an affirmation and a denial as two separate *signs*. For each
sign we keep every group of the 22 documents that establishes it
and loses it if we remove any member. Such a group is an
*inclusion-minimal support*.

**The largest inclusion-minimal support has one document.**
We count each such singleton once per sign. A document goes in
the first row for any sign the editor assigns to it directly,
even when we could also infer that sign.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

For example, the editor takes Constantinople II (`553`, Anathema 6)
to call Mary *Theotokos*, Mother of God, directly. In Cyril of
Alexandria’s second letter to Nestorius (`431`) we infer the title
because the editor identifies Mary’s child with the Word, God’s
Son, and affirms the Word’s divinity. The same affirmation thus
counts in different rows for the two documents.

The 177 supports establish 65 distinct signs. Of these, 46 are
granted somewhere and 19 arise only by inference. With two signs
for each of 436 possible claims, that leaves 807 signs that never
follow from these documents.

A *verdict* takes account of both signs. In the
[Nicaea mapping](../../sources/01-nicaea/case.json),
the editor reads the close of Arius’s letter to Eusebius (`Arius`)
as affirming that the Son did not exist before the Father begot
him, `priorabsence(word)`. The editor reads the council’s closing
anathemas (`325`) as denying that very claim. Only together do
they yield BOTH, the sole instance of that verdict in the full
pool. Removing either leaves the other’s sign, while removing
both leaves the question OPEN, with neither sign supported.

Why does a single witness suffice even for a sign whose proof
can draw on three premises? Cyril’s letter and Chalcedon (`451`)
are the only documents that grant the human birth of Mary’s child.
Both identify him with the Word and affirm the Word’s divinity.
The two documents that grant the Word’s human birth directly also
grant the title. The Word’s human birth thus *guards* the rule
for the title because every witness to that birth supplies it.

In the only other argument with room for three witnesses, one
premise brings the others with it. The editor reads union without
fusion or division as sufficient for one sense of the claim that
Christ has one incarnate nature (`united`). Every fragment denying division
(`!divided`) also affirms union (`union`) and denies fusion
(`!fusion`). The denial of division therefore guards the rule, and
Chalcedon (`451`), Constantinople II (`553`), and the Anglican–Oriental
Orthodox Agreed Statement (`2014`) can each complete the inference
unaided.
The [general criterion for pooling](theory.md#one-theorem-about-all-selections)
covers both routes, even in a calculus that allows cycles.

## Split the argument instead

What if speakers could accept some premises of Cyril’s argument
for calling Mary Mother of God while withholding others? In the
[original case 10 dialogue](../../sources/10-premises/dialogue.txt)
two speakers divide the work that Cyril’s second letter to
Nestorius (`431`) does alone. A grants that Mary bore a child
in his humanity, and B affirms the divinity of the Word.
Their pooled answer about Mary’s title changes from OPEN to
SUPPORTED when B temporarily identifies the child with the Word.
A then denies the title, giving BOTH. When the speakers set aside
B’s identification and A’s denial, the pooled answer returns to OPEN.

B supplies two premises. Could a third speaker be indispensable
solely for identifying the child? In this variant we give that
premise to C and keep the registered rules. Both sessions begin
without documents, commitments, or phrase readings.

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

The three speakers can call Mary *Theotokos* on the strength
of whom she bore. They never needed Cyril’s denial that the
Word’s divinity began with Mary, and nothing in their proof
contradicts it.

In the Spirit trial we changed the inference. Here we separated
premises we had taken together in Cyril’s letter. To draw a
historical conclusion about whether the authors reasoned
independently, we would have to defend both the inferences we
allow and our decision to treat each fragment as an indivisible
unit of evidence.

## Reproduce offline

To check the certificates, the census of supports, and the
search for the smallest groups that gain a conclusion by pooling,
run this command from the repository root.

```sh
python3.12 -B -m unittest tests.test_structure_criterion tests.test_research_hidden_bridges tests.test_warrant_support_sets
```

The [certificate test](../../tests/test_structure_criterion.py) checks
22 registered rows with 63 rule applications and 61 guards. It reads
the JSON certificate for Vincent and Nicaea above and rejects
copies that omit the certificate or its birth inference. It also
rejects a missing guard, a circular derivation, and an incomplete row.

The [labelled examples](../../tests/test_warrant_support_sets.py)
call `first_supplier_failure` with the whole trial program. They check
the strict Spirit rule against backward search from the grants of
each of the 22 documents and test every subset of the pair and
triple that establish the Spirit’s shared essence.
They also compare `minimum_supplier_failures` with independent
individual and pooled proofs for all 16 selections of `381`,
`Quicumque`, `362`, and `382` in the two orders discussed above,
first with the strict rule alone and then with both Spirit rules.
For the selection that replaces `382` with `Vincent14`,
they compare `global_minimum_supplier_failures` with backward proofs
for all sixteen subsets under the registered rules and under the
combined birth and strict Spirit trials. A separate example checks
ties at different heads and a step requiring a pooled premise.

The [independent census](../../tests/test_research_hidden_bridges.py)
exhausts the bounds above without early stopping. To keep the pooled
question legal even when a speaker contributes nothing, the deletion
trials declare the voices with `A uses none`, `B uses none`, and
`C uses none` before adding the retained grants. To check both
readings of the Spirit argument, run
`python3.12 -B -m unittest tests.test_structure_bridge`.
These are Python checks. [Agda](../../agda/README.md) checks emitted
contexts and supplies no certificate for this census.
