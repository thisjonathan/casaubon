# Casaubon

**What would it mean for two texts to agree that Christ has “one will”?**
The [study of Constantinople III and Cairo](docs/studies/07-wills.md) turns on
what each text counts. Both readings allow two natural wills. The Cairo
statement also assigns one personal will to the acting subject. The selected
clauses from Constantinople III leave that second count open.

Casaubon studies how the interpretation of a passage affects what follows
from it. Each case pairs a historical question with an executable dialogue.
The dialogue records which sources a speaker accepts, how the speaker reads
a disputed term and which assumptions are in force. Agda certificates check
conclusions within that model. The choice of how to represent a passage
remains open to historical argument.

[All thirteen studies](docs/studies/README.md) · [Source index](sources/README.md) · [Research map](docs/README.md) · [Changelog](CHANGELOG.md)

## Selected studies

| Study | Finding | From text to proof |
| --- | --- | --- |
| [Nicaea and Arius](docs/studies/01-nicaea.md) | A proposition in Arius’s letter reappears under condemnation. A word search alone cannot establish who endorses it. | [What does οὐ ποιηθέντα deny?](docs/studies/README.md#route-1-from-greek-to-a-certificate) |
| [Ephesus](docs/studies/04-ephesus.md) | Cyril can deny that Mary gave divinity its beginning while calling her *Theotokos*. The inference depends on whom she bore. | [Who can prove the title?](docs/studies/README.md#route-2-who-can-prove-the-title) |
| [John, the Quicumque and Augustine](docs/studies/13-procession.md) | Two accounts support procession from Father and Son. Only one of the two readings rules out two principles. | [What does *unum principium* count?](docs/studies/README.md#route-3-what-does-the-latin-count) |

## One question, four answers

In the [wills dialogue](sources/07-wills/dialogue.txt), A and B begin with
the same [council clauses](sources/07-wills/README.md). A changes the
meaning of the question. B then holds a different meaning fixed while
adding a second document. The two moves have different effects.

| Evidence and reading | Response to “one will” | Reason |
| --- | --- | --- |
| Constantinople III, sense unspecified | `AMBIGUOUS` | The question admits more than one count. |
| A counts natural wills | `OPPOSED` | The text supplies a count of two. |
| B counts personal wills | `OPEN` | The selected clauses supply no such count. |
| B also accepts the 2014 agreement | `SUPPORTED` | The additional text supplies a count of one on B’s axis. |

The distinction matters for historical attribution. A finding of `OPEN`
concerns the selected passages, vocabulary and rules. It leaves the
writer’s views outside that fragment undecided.

## Agreement and its grounds

The [Ephesus study](docs/studies/04-ephesus.md) illustrates a different
difficulty. In the reading of Cyril’s second letter, the child Mary bore
is identified with the Word. The model can therefore attribute human birth
to the Word and derive the title *Theotokos*. In the reply attributed to
Nestorius, the inference stops at the premise `born(word,mary,human)`.

Agreement can also conceal a difference in reasoning. For the claim that
the Word suffered in the flesh, [Cyril’s twelfth anathema and Leo’s letter](sources/04-ephesus/README.md#god-suffered)
give the same answer. The Cyril mapping supplies the claim directly. The
Leo mapping supplies crucifixion in the flesh, from which the rule named
`cross` derives suffering.

## Three ways to compare

* **Common consequences.** A comparison of two documents retains the signed
  conclusions that each supports independently.
* **Pooled premises.** In the [constructed dialogue on the title](docs/studies/10-premises.md),
  the speakers supply different parts of an argument. Together they can
  derive a conclusion that neither reaches alone.
* **Shared patterns.** A relation can hold in two models with different
  witnesses. The [fork and chain experiment](docs/patterns/README.md) studies
  how far a product can be compressed while preserving the existence of
  solutions. In one alignment, three names require four vertices.

The last operation supplies one precise sense of “universal.” For fixed
sorts, relations, names and allowed maps, maps into a product correspond
to pairs of maps into its factors. Passing to the core preserves common
existential conjunctions but can lose uniqueness of the maps.

## Evidence and reproducibility

The [historical catalog](sources/README.md#historical-catalog) links Greek
and Latin excerpts to editorial glosses and signed premises. The
[complete Greek and Latin texts of John](sources/_texts/README.md) are also
available offline. The Westcott–Hort text and the Clementine Vulgate have
their own provenance, distinct from the editions cited by individual
catalog entries.

The following commands run offline from the repository root with Python
3.10 or newer and the standard library. The [tested inventory](tests/test_passion_sources.py)
covers 13 cases and 22 document keys.

### The wills dialogue and the two letters

```sh
python3 -m casaubon list
python3 -m casaubon run 07
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
python3 dialogue.py --common 431 Nestorius
python3 -m casaubon source Cyril12 'suffered(word,human)'
python3 -m casaubon source Leo28 'suffered(word,human)'
```

### Greek and Latin witnesses

```sh
python3 -m casaubon.library 15:26
python3 -m casaubon catalog ομοουσιον
python3 -m casaubon catalog --document 325 --language la
python3 -m casaubon catalog --case 13
python3 -m casaubon source Quicumque 'proceeds(spirit,word)'
python3 -m casaubon source Augustine5 'proceeds(spirit,word)'
```

### Further investigations

| Question | Evidence or tool |
| --- | --- |
| Which premise is responsible for a conflict? | [Counterpositions](docs/studies/11-counterpositions.md) · `python3 -m casaubon run 11` |
| What can a signed denial establish? | [Gregory on healing](docs/studies/12-gregory.md) · `python3 -m casaubon run 12` |
| How do different readings of procession compare? | [Case 13 source notes](sources/13-procession/README.md) · `python3 -m casaubon run 13` |
| How can two proofs be inspected together? | [Offline atlas](docs/atlas/README.md) |
| How does an objection change the available premises? | [Dialogue language](docs/dialogues/README.md) · `python3 dialogue.py` |
| Which patterns survive a change of witnesses? | [Casaubon’s fourth witness](docs/patterns/README.md) · `python3 -m casaubon explore` |
| Where are sources and interpretations defined? | [Case format and workflow](sources/README.md#add-a-case) |

### Verification

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
python3 -m unittest -v
(cd agda && agda --no-libraries All.agda)
```

The first command replays the dialogues and reports the judgment count.
The second validates catalog links to direct grants and checks generated
Agda text against its inputs. The final command type-checks the proofs
using Agda built-ins. The [proof boundary](agda/README.md#what-the-check-establishes)
describes which claims the certificates cover.

With Make installed, `make test` runs the Python checks and `make verify`
adds Agda. The `make dist` target builds `dist/Casaubon.zip` with the
studies, proof notes, sources and executable examples.
