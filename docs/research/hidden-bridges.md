# Can three documents establish what every pair misses?

[Investigations](README.md) · [Signed supports](../supports/README.md) · [The type system](../language.md)

Cyril of Alexandria calls Mary *Theotokos*, Mother of God, yet
denies that the divinity of the Word, God’s Son, began with her.
If the title tells us where divinity came from, the denial seems
to undo it. If the title identifies the person Mary bore, the
difficulty shifts. What connects the human birth of a child
to the claim that the Word is God?

Suppose one witness tells us that Mary bore a child and another
that the Word is God. Even together they leave a gap. A third
witness who identifies the child with the Word would give us
reason to call Mary Mother of God. In our reading, Cyril’s second
letter to Nestorius supplies all three premises. Might other
documents divide the work among them?

We compared 22 documents, taking each with all the premises
the editor assigns to its selected passages. Under Casaubon’s
registered rules, **for each affirmation or denial a group can
establish, some member of that group can establish it alone**.
The witness can vary with the claim.

Mary’s title shows how to trace a conclusion drawn from several
documents back to a single witness. We then try adding one rule.
If the Holy Spirit receives worship with the Father and the Son
and is uncreated, may we infer that the Spirit shares the Father’s
divine nature? Allowing that step lets two witnesses complete an
argument neither can make alone. Requiring a further premise
about the unity of the divine nature shows when we need a third.
Finally, we return to Cyril and keep the registered rules fixed
while letting speakers offer the premises of his argument separately.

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

Although Cyril discusses the title, the editor leaves it out of
the starting premises so we can ask whether it follows. We call
the assignment of premises to a fragment its *mapping* and each
premise it supplies directly a *grant*.

The denial tells us what did not begin with Mary. To establish
the title we need to know whom she bore. On the editor’s reading,
Mary bore a child in his humanity, and that child was the Word
himself. We can therefore attribute the birth to the Word while
still describing it as human. If we also grant that the Word
is God, the title Mother of God identifies the person Mary bore.
None of these three premises comes from the quoted denial.

All three appear in the [wider mapping,
Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The editor’s rule `birth` combines `born(child,mary,human)` with
`sameperson(child,word)` to give `born(word,mary,human)`. Only
the name in the first position changes. The rule `title` combines
that conclusion with `god(word)` to give `theotokos(mary)`.

If we withhold just the identification of the child, we can still
affirm the Word’s divinity and deny that it began with Mary. We
lose the reason to attribute this birth to the Word. Mary’s title
remains OPEN because the selected evidence and rules yield neither
the affirmation nor the denial of the title. These are the two
*signs* of the question. Restoring the identity gives SUPPORTED,
the affirmation alone. Removing the sole document leaves the
question OPEN again.

Could one witness supply the account of the child’s birth and
leave us dependent on another for the identification? Only
`431` and the definition of Chalcedon (`451`) grant the child’s
human birth. Both identify the child with the Word and affirm
the Word’s divinity. Whichever we cite for the birth, we can
cite that same document for the whole argument.

We could also begin one step later. Both the declaration of
`1994` and Constantinople II (`553`) grant directly that Mary bore
the Word in his humanity. Both also grant the title itself.
In the council’s mapping the birth comes from Anathemas 2–3
and the title from Anathema 6. We have both as soon as we
select the council because we take those passages together.

## What would certify a guard or a failure?

These four documents are the only ones that can establish the
Word’s human birth individually. Every one of them also establishes
Mary’s title. We call the Word’s human birth a **guard** for the
rule `title`. To apply the rule we still need the premise that
the Word is God. The guard tells us *where to find* the conclusion,
even if the witness grants it directly.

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
Each ground Horn rule lists concrete premises (its *body*) and
one conclusion (its *head*). Write $W(p)$ for the documents whose
rows contain sign $p$. For premises $p_1,\ldots,p_k$ and head $q$,
the two certificates take the following forms.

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
$p\to q$, $q\to p$ and $q,!p\to r$. A grants $p$ and B grants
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

With $n$ documents, $a$ possible signs (signed atoms), $m$ rules
and $b$ premise occurrences in total, each row needs at most $a$
rule references. Sharing rows across rules gives a bound of $na$
references and $m$ premise choices for a positive certificate.
A failure uses a rule identifier, $k$ keys and at most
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
guard for each of the 61 registered rules. To see how a rule
could fail this test, we can keep all 22 mappings and change
what we allow a reader to infer from them.

## Does the stricter reading need a third witness?

In the [Spirit clause of the creed attributed to Constantinople
in 381](../../sources/catalog.json#L80-L94), the Holy Spirit receives
worship together with the Father and the Son. Our reading of the
[synodal letter of 382 to the western bishops, confession of the
Trinity](../../sources/03-constantinople/case.json#L21-L31) supplies
the denial that the Spirit was created. Even with both premises
and the rest of the collection, the registered rules leave OPEN
whether the Spirit shares the Father’s divine nature.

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

In the [Spirit clause following *Filius a Patre solo*](../../sources/catalog.json#L222-L237),
*nec creatus* denies creation of the Spirit. The [mapping of that
clause](../../sources/13-procession/case.json#L13-L22) supplies no
count of essences, and the creed of 381 supplies none either.
The shorter rule gives this pair SUPPORTED, while the stricter
rule leaves the question OPEN. Within each pair we vary only
the editor’s proposed inference, keeping the wording and the
assigned premises fixed.

How could we tell whether a third witness was indispensable?
For worship, denial of creation, and the count of essences, the
[supplier audit](../../casaubon/theory.py) takes the first eligible
document in registration order for each premise. It returns
`381`, `382`, and `362`. The [*Tomus ad Antiochenos*
§§5–6](../../sources/02-hypostasis/case.json#L4-L13) supplies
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
[Latin creed](https://sourcebooks.fordham.edu/source/quicumque.asp)
and [*Tomus*](https://www.newadvent.org/fathers/2818.htm) were not
consulted separately.

To check which argument survives a deletion, we need to consider
every route to the same conclusion. In an acyclic program we can
put prerequisites before their consequences. Take the first head
with an unguarded rule. The union theorem applies to the earlier
rules, since all have guards and no later rule can establish an
earlier sign. Thus for **every** route to this head, any premise
the pool can prove has an individual supplier in it. A guarded
route cannot work in the audit’s pool, for then the supplier of
its guard would already prove the head alone.

We can therefore [try deleting each witness](../../casaubon/supports.py)
and check all unguarded routes against the surviving rows. Once
a deletion costs us the conclusion, taking away more evidence
cannot restore it. This property, called monotonicity, makes one
pass enough. We can then name a rule that still applies and a
surviving witness for each premise.

Deletion alone cannot tell us how few witnesses would suffice.
With the four documents in the order `381`, `Quicumque`, `362`, `382`,
the first three supply the strict rule’s premises in turn. All
three survive deletion because removing a document cannot bring
the letter into the proof. In the order `381`, `382`, `362`,
`Quicumque`, the first two suffice. To find the minimum we must
allow substitutions.

For the first failing head $q$, we can search for substitutions
among all documents outside $W(q)$. A document that proves $q$
alone would defeat the example. Within this restricted collection,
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
already attributes one and the same essence to Father, Son and
Spirit, a reader might take the letter alone as sufficient.
Conversely, counting one divine essence without settling whether
the Spirit belongs within that count leaves the inference in need
of a warrant. Deciding between these readings would require checking
the scope of the confession in the letter itself. Neither experimental
rule changes the registered reading.

## Can a guarded addition break the result?

The Spirit rule left every individual closure intact, so all
the old guards survived. An added rule with a guard of its own
can have the opposite effect. It can give a document a premise
of an older rule without giving it the conclusion.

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

Two readings of Vincent leave the triple shortest for opposite
reasons. If we withhold the inference from *uniendo se homini*,
even the pair lacks a proof of the title. If we allow it and grant
divinity on the strength of *Verbum Deus*, Vincent can prove the
title alone. To defend the pair we would need grounds for reading
Mary’s maternity into the union while withholding a claim to
divinity from the very phrase that identifies the Word as God.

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

Cyril can prove Mary’s title alone. Why count either of Vincent’s
trial pairs? Within each pair, removing the creed costs us the
proof. Bringing in Cyril would change the witnesses. To find out
whether any argument requires three documents, we must likewise
keep every minimal support, even where a shorter proof exists
elsewhere.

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

For an independent check we need a bound on the documents required
by a *whole proof*. The earlier bound of $k$ concerns a single
unguarded rule. The rule for Mary’s title has only two premises,
yet proving the Word’s human birth may itself require two witnesses.

Think of the proof as a tree with a direct grant at each leaf.
Count one for a grant, add the counts of the premises at each
rule and take the largest count where routes differ. The two
leaves for `birth` and the one for `god(word)` allow three for
`theotokos(mary)`. Only `united` also reaches three.

Cyril’s letter supplies several leaves, but every document in a
minimal support must supply at least one. Otherwise we could
remove it and keep the proof. The leaf count thus limits the
search to the empty pool, 22 singletons, 231 pairs and 1,540 triples.

For every pool up to that bound the pooled closure equalled the
union of the individual closures. A second check works from the
other end. For each reachable sign we pooled **all** the documents
that failed to prove it individually. If any smaller group of them
could prove it, adding the rest would preserve the proof. None of
these largest possible pools recovered the missing sign.

## What the singletons establish

**The largest inclusion-minimal support has one document.**
Each such support, a *singleton*, tells us who can establish a
sign. To see how the witness does it, we count each document–sign
pair once, giving a direct grant precedence if a rule also applies.

| Route | Affirmations | Denials | Total |
| --- | ---: | ---: | ---: |
| Direct | 86 | 28 | 114 |
| Inferred only | 15 | 48 | 63 |

Mary’s title falls in the first row for `553` and in the second
for Cyril. In all 63 cases like Cyril’s, the witness needs an
inference and has the means to make it. Together with the 114
direct grants these give 177 supports for 65 distinct signs.
Of these, 46 are granted somewhere and 19 arise only by inference.
The remaining 807 signs never follow.

Two witnesses can still be indispensable to a *verdict*.
In the [Nicaea mapping](../../sources/01-nicaea/case.json),
the letter of Arius (`Arius`) affirms that the Son did not exist
before the Father begot him, `priorabsence(word)`, and the council
(`325`) denies it. Only together do they yield BOTH, the sole
instance of that verdict in the full pool. Each side of the
disagreement has its own witness. Removing either leaves the
other’s sign, while removing both leaves the question OPEN.

The two conclusions with room for three witnesses illustrate
different ways a guard can work. For Mary’s title a direct grant
can make the last inference unnecessary. For `united`, one premise
brings the others with it. The editor reads union without fusion
or division as sufficient for one sense of the claim that Christ
has one incarnate nature. Every fragment denying division
(`!divided`) also affirms union (`union`) and denies fusion
(`!fusion`). The denial of division therefore guards the rule, and
each of `451`, `553` and `2014` can complete the inference unaided.
The [general criterion for pooling](theory.md#one-theorem-about-all-selections)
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

The Spirit trial changed what a reader could infer. Here the rules
stay fixed and each speaker supplies just one leaf of the proof
that Cyril’s letter supplies in full. To draw a historical conclusion
about whether the authors reasoned independently, we would have to
defend both the inferences we allow and our decision to treat each
fragment as an indivisible unit of evidence.

The three speakers can now call Mary *Theotokos* on the strength
of whom she bore. They never needed Cyril’s denial about the
origin of divinity, and nothing in their proof contradicts it.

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
