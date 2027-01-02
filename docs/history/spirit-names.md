# From “Spirit of the Lord” to “Lord”

Why does Gregory of Nazianzus say “Lord” twice in four words?
In his [list of names in *Oration 31* §29](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2703-L2707),
he writes *πνεῦμα κυρίου* (Spirit of the Lord), *αὐτὸ κύριος*
(itself Lord). Like Spirit of God and Spirit of Christ earlier in
the list, the first phrase answers the question *Whose Spirit?*
The genitive *κυρίου* means “of the Lord”. In the second phrase
the neuter pronoun “itself” refers back to the Spirit, and the
nominative *κύριος* gives the Spirit the title “Lord”.

Perhaps Gregory put the two expressions side by side simply because
he found them together. In the [edition’s footnote](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2721-L2724)
Arthur James Mason refers both expressions to 2 Corinthians 3.17.
If Gregory took the pair from that verse, their proximity alone
tells us little about why he included them in his list.

At the [opening of §29](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2639-L2650)
Gregory promises scriptural evidence for *ἡ τοῦ πνεύματος θεότης* (the divinity
of the Spirit). He asks two questions. What great things can God do
that the Spirit cannot? What is God called that the Spirit is not?

The change of case matters for the second question. Of the two
occurrences of “Lord”, only the nominative gives the Spirit a name
God bears. Gregory limits the comparison by making an exception for
unbegottenness and begetting, preserving what belongs distinctively
to Father and Son. The Spirit can bear a divine title without
thereby being the Father.

Further down the list Gregory answers the question about power.
In [*ἁγιάζον, οὐχ ἁγιαζόμενον*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2711-L2714)
(sanctifying, not being sanctified), the Spirit makes others holy.
The comparison with God becomes explicit in
[*ἐνεργοῦν ὅσα θεός*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2782-L2786)
(doing all that God does).

## What would an editor record?

An editor can quote “itself Lord” to show that Gregory calls the
Spirit Lord. Suppose the editor asks instead,
“Does the speaker call the Spirit God?”
The word “God” does occur in “doing all that God does”.
But in that gloss “God” is the subject of “does”. Gregory tells us
whose works the Spirit performs. Neither of these two expressions
gives us a quotation in which he calls the Spirit God.

I would nevertheless say that Gregory argues in §29 that the Spirit
is God. I read the two expressions together because Gregory offers
both names and powers as scriptural evidence for the Spirit’s
divinity. The phrase “itself Lord” supplies a name the Spirit shares
with God, and “doing all that God does” extends the comparison to
the full range of God’s works.

In Casaubon I can record my reading of that argument as `god(spirit)`.
Since Casaubon has [no predicate](../../casaubon/corpus.py) for bearing
the title Lord or for sanctifying another, I can record neither of
those reasons for my conclusion.

Does accepting that the Spirit is God commit a speaker in Casaubon
to denying that the Spirit was created?
In the dialogue below, A begins without documents, commitments, or
chosen readings. The answer to `god(spirit)` is `OPEN` because neither
the claim nor its denial follows. Once A affirms `god(spirit)`, the
answer becomes `SUPPORTED`. Yet the question whether the Spirit was
created, `created(spirit)`, remains `OPEN`.

To quote Gregory himself denying that the Spirit is a creature,
we need to look beyond the phrase about sanctifying. What he denies
there is that the Spirit receives sanctification.
In [his argument from procession in §8](../studies/03-constantinople.md)
he denies that the Spirit is a creature because the Spirit proceeds
from the Father. Neither form of “Lord” tells us how many
[principles of procession](../studies/13-procession.md) there are.

If we start with the denial that the Spirit was created, can we
recover A’s claim that the Spirit is God?
The [mapping of the synodal letter of 382](../../sources/03-constantinople/case.json#L21-L31)
supplies the denial. The editors take the confession to include
the Spirit in the uncreated Trinity and record `!created(spirit)`
directly. We have their paraphrase here, without the bishops’ wording
to check it against. With the letter alone, `created(spirit)` is
`OPPOSED` because only the denial follows. The question of the
Spirit’s divinity, `god(spirit)`, stays `OPEN`.

No [rule](../../casaubon/corpus.py#L62-L105) affirms or denies either
claim, so each answer depends on what the speaker or editor accepts
directly. An open answer marks the limits of the premises we chose.
It gives us no grounds for saying that Gregory and the bishops
disagreed. The step from “itself Lord” to `god(spirit)` belongs to
the reader who takes the four words in the context of §29.

## Reading and checking offline

The Greek excerpts are unchanged from Arthur James Mason’s 1899 edition
as transcribed in Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
English renderings are my tentative glosses. I consulted the local XML,
without checking the printed pages, manuscripts, or the biblical text
behind the note.

The first command displays §29. The reader key `oration-31` supplies
no registered grant. In the separate dialogue, `+` reports the
answer before recording A’s commitment.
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
