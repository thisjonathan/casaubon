# From “Spirit of the Lord” to “Lord”

Why does Gregory of Nazianzus say “Lord” twice in four words?
In his [list of names in *Oration 31* §29](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2703-L2707),
he writes *πνεῦμα κυρίου* (Spirit of the Lord), *αὐτὸ κύριος*
(itself Lord). Like Spirit of God and Spirit of Christ earlier in
the list, the first phrase answers the question *Whose Spirit?*
In the second phrase the neuter pronoun “itself” refers back to the
Spirit. Where the genitive *κυρίου* meant “of the Lord”, the nominative
*κύριος* now gives the Spirit the title “Lord”.

Perhaps Gregory put the two expressions side by side simply because
he found them together. In the [edition’s footnote](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2721-L2724)
Mason refers both expressions to 2 Corinthians 3.17. If Gregory took
the pair from that verse, their proximity alone tells us little about
why he included them in his list. His own questions tell us what
he wanted the names to show.

At the [opening of §29](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2639-L2650)
he promises scriptural evidence for *ἡ τοῦ πνεύματος θεότης* (the divinity
of the Spirit). What great things can God do that the Spirit cannot?
What is God called that the Spirit is not? Of the two occurrences
of “Lord”, only the second gives the Spirit a name God bears.
Gregory makes an exception for unbegottenness and begetting,
preserving what belongs distinctively to Father and Son. The Spirit
can bear a divine title without thereby being the Father.

Further down the list Gregory answers the question about power.
In [*ἁγιάζον, οὐχ ἁγιαζόμενον*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2711-L2714)
(sanctifying, not being sanctified), the Spirit makes others holy.
The comparison with God becomes explicit in
[*ἐνεργοῦν ὅσα θεός*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2782-L2786)
(doing all that God does).

What Gregory expressly denies in these phrases is that the Spirit
receives sanctification. To quote him denying that the Spirit is a
creature we can turn to [his argument from procession in §8](../studies/03-constantinople.md).
Neither form of “Lord” tells us how many
[principles of procession](../studies/13-procession.md) there are.

## What would an editor record?

An editor can quote “itself Lord” to show that Gregory calls the
Spirit Lord. What if the editor asks instead,
“Does the speaker call the Spirit God?”
The word “God” does occur in “doing all that God does”.
But in that gloss “God” is the subject of “does”. Gregory tells us
whose works the Spirit performs. Neither expression gives us a
quotation in which he calls the Spirit God.

I would nevertheless say that Gregory argues in §29 that the Spirit
is God. He promises to show that Scripture attests the Spirit’s
divinity, then asks what names and powers the Spirit shares with God.
The phrase “itself Lord” supplies one such name, and “doing all that God does”
extends the comparison to the full range of God’s works. I take
`god(spirit)` to express my reading of that argument. Since Casaubon
has [no predicate](../../casaubon/corpus.py)
for bearing the title Lord or for sanctifying another, I can record
my conclusion but neither of those reasons for it.

A speaker who starts without documents or commitments gets `OPEN`
for `god(spirit)`. Neither the claim nor its denial follows. Once
the speaker accepts my reading, `god(spirit)` becomes `SUPPORTED`.
Was the Spirit created? That question, `created(spirit)`, remains `OPEN`.

The [mapping of the synodal letter of 382](../../sources/03-constantinople/case.json#L21-L31)
supplies the denial. The editors take the confession to include
the Spirit in the uncreated Trinity and record `!created(spirit)`
directly. We have their paraphrase here, without the bishops’ wording
to check it against. With the letter alone
`created(spirit)` is `OPPOSED` while `god(spirit)` stays `OPEN`.

No [rule](../../casaubon/corpus.py#L62-L105) affirms or denies either
claim, so each answer depends on what the speaker or editor accepts
directly. An open question marks the limits of that selection.
The step from “itself Lord” to `god(spirit)` belongs to the reader
who takes the four words in the context of §29.

## Reading and checking offline

The Greek excerpts are unchanged from Arthur James Mason’s 1899 edition
as transcribed in Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
English renderings are my tentative glosses. I consulted the local XML,
without checking the printed pages, manuscripts, or the biblical text
behind the note.

The reader key `oration-31` supplies no registered grant. In the separate
trial below, `+` reports the answer before recording A’s commitment.
The two letter queries use only `382`.

```sh
python3.12 -B -m casaubon.patristics oration-31 29
python3.12 -B dialogue.py <<'EOF'
A ? god(spirit)
A + god(spirit)
A ? god(spirit)
A ? created(spirit)
EOF
python3.12 -B -m casaubon source 382 'created(spirit)'
python3.12 -B -m casaubon source 382 'god(spirit)'
```
