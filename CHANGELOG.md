# Changelog

The entries under **Unreleased** describe changes on the current branch. They
distinguish changes to the readings themselves from changes to the way we study
and check them. For example, a new comparison may reveal that a judgment
depends on an editorial choice even when all the reference judgments stay the
same.

## Unreleased

### Checking v1

* The [parallel edition](docs/research/editorial-invariance.md) lets readers
  reverse four editorial choices independently. The reference cases keep
  all 114 document–premise associations and 150 judgments.
* Two fixes for one-pass inputs keep witnesses available throughout
  `agreement.census` and let `dialogue.emit` report the certificate count
  even when given an iterator.
  The [verification guide](docs/verification.md) traces both checks, the
  packaged excerpts, warrants and facsimile, and the archive rebuild with
  `make verify-dist`. [Citation metadata](CITATION.cff) covers the software.

### Studies and evidence

* [When do two counts disagree?](docs/research/first-reading.md)
  compares the Alexandrian exchange with Macarius’s reply at
  Constantinople and the disagreement between Arius and Nicaea.
  The [reading guide](docs/README.md) now separates the historical
  studies, mathematical arguments, and software reference.

* [Why read the next chapter of Vincent?](docs/history/gregory-and-vincent.md)
  follows a proposed inference back to two texts. Vincent’s account
  of Mary’s title turns on when Christ was one person.
* [The two articles of 381](docs/studies/03-constantinople.md#what-if-we-admit-every-question)
  determine whether the one independent loop of document agreement
  can be recovered from passages across all 259,840 groupings.
* A [claim can occur in several passages](docs/registry/README.md#when-one-claim-occurs-twice)
  and each use can carry its own speaker and argumentative role.
  The manager now compares those assignments as well as verdicts.

* [Where should a quotation begin?](docs/history/where-to-begin.md)
  follows one loop of agreement as a quotation from the 1994 declaration
  grows. The loop disappears from the indispensable premises and returns
  through a different writer.
* [The letter to Nicomedia](docs/history/textual-limits.md) now includes
  the printed page. The Greek word for “will” dropped out of the digital
  transcription. The competing endings of “divided” remain in dispute.
* [Malachi’s two questions](docs/history/divine-plurals.md#when-do-we-become-sons)
  illustrate how the same word order can serve two different arguments.

* The [agreement triangle](docs/research/agreement-topology.md#what-did-the-council-itself-say)
  now tests the council’s own affirmation of suffering in Anathema 3.
  The [atlas](docs/atlas.html) compares that reading with shortening
  Cyril and shows how grouping two chapters of John of Damascus
  affects the result. The registered readings remain available.
* The [parallel in Maximus](docs/history/command-and-touch.md#the-hardest-passage-642)
  gives textual grounds for preferring one reading of “his essential
  activity” while leaving the source of the miracle’s power open.
* [Command and touch](docs/history/command-and-touch.md) compares four
  readings of Cyril by Maximus the Confessor. The [reception records](sources/_reception/command-and-touch.json)
  and their local rules let readers vary the inferences without changing
  the registered dialogues.
* The [offline atlas](docs/atlas.html) follows Cyril’s confession through
  two editorial records, disagreement over an inference and changes of
  documentary scale. The [support diagram](docs/research/agreement-topology.md#which-proofs-travel-together)
  gives a collapse certificate for the circle. [Presentations](agda/Presentations.agda)
  proves when a comparison can safely use complete deductive summaries.
* The [reader’s glossary of theology](docs/glossary/theology.md)
  explains the terms behind the historical studies, beginning with
  the question of why Cyril called Mary *Theotokos*.
* [The geometry of agreement](docs/research/agreement-topology.md)
  traces two exceptional pairs of assertions to the same triangle
  between Gregory, Cyril and Constantinople II. The [offline atlas](docs/visualize.md)
  tests the wording and scope of Cyril’s excerpt, flags proposals outside
  the document lattice and compares three ways to recover proof profiles.
* [Closure and observation](docs/research/theory.md) connects the
  singleton-support and communication results. Two tests decide whether
  a sign survives every combination of pooling and taking common ground.
  For 60 of 65 reachable signs a single direct grant predicts the answer.
  The accompanying Agda modules also treat pooling and numerical identity.
* [Study 14](docs/studies/14-restoration.md) distinguishes restoration
  of nature from the disposition of every will in a separate model.

* [When editors disagree](docs/research/observations.md) compares named
  grant assignments and studies the lattice of distinctions that the
  corpus realizes. The [Python API](casaubon/observations.py) keeps
  alternatives separate from each other and from the case registry.
  [Observations](agda/Observations.agda) proves the lattice bounds
  and shows when local ties can hold simultaneously.

* [Thirteen patristic editions](sources/_texts/first1k/README.md) put
  Gregory's account of procession and the Nicomedia letter in reach
  offline. The reader keeps edition references separate from case keys.
* [Pooling](agda/Pooling.agda) proves that the two speakers' answers
  about *Theotokos* cannot in general predict their joint answer.

* [Which witnesses distinguish the readings?](docs/research/witnesses.md)
  compares all 22 fragments and asks what happens when a witness is lost.
  The [source guide](sources/README.md) and the [proof guide](agda/README.md)
  connect the readings to their premises and certificates.

* [The type system](docs/language.md) introduces the difference between
  an ambiguous phrase, a type error and an open question. The
  [historical narrative](docs/history.md) connects the thirteen studies
  from Nicaea to Cairo. The [research guides](docs/README.md) and
  [Python map](casaubon/README.md) group the tools by question.
* The [study collection](docs/studies/README.md) now covers all thirteen
  cases. The [wills study](docs/studies/07-wills.md) separates a change of
  meaning from a change of source. The [procession study](docs/studies/13-procession.md)
  distinguishes agreement about the persons named from agreement about the
  number of principles.
* The [historical catalog](sources/README.md#historical-catalog) connects
  Greek and Latin excerpts with their locators, glosses and formal premises.
  The [crosswalk](docs/crosswalk/README.md) traces a question from a case
  transcript to its Agda certificate.
* The [Greek and Latin Gospel of John](sources/_texts/README.md) is available
  offline. The [bilingual examples](docs/john/README.md) distinguish catalog
  witnesses from passages that supply premises to a case.

### Analysis and verification

* `casaubon.language.parse_phrase` returns the competing readings of a
  phrase as typed claims. The reading table and source index share this
  interpretation step. Existing imports from `casaubon.terms` and
  `casaubon.readings` remain available.
* The [comparison matrix](docs/compare/README.md) separates what each
  document establishes from what follows when their premises are pooled.
  The [provenance explorer](docs/provenance/README.md) exposes alternative
  grounds for a conclusion.
* The [pattern atlas](docs/pattern-atlas/README.md) supports custom mapping
  trials. The [composition note](docs/laws/Patterns.md) explains which
  assignments agree after a round trip.
* The [healing note](docs/laws/Healing.md) gives two ways to produce the
  same clash and identifies the assumptions needed to trace it back.

### Distribution and maintenance

* The research manager can commission independent readings of excerpts
  and syntheses of verified findings. Local verification now compares
  the rule vocabulary and all single-document answers before integrating
  changes to the calculus or case mappings.
* The offline ZIP now includes the individual studies and proof notes.
  Previously it contained the study directory but omitted the articles
  linked from it.
* The repository's research manager can revisit incomplete experiments,
  request bounded patch corrections and preserve reproduced computations
  separately from interpretations. Operators can add a named batch of work
  and keep concurrent edits to separate files while reviews are in progress.
* In the Git checkout, the research manager compares verified studies at one
  commit. Each editorial recommendation cites passages from at least two
  articles, with line numbers checked against that commit.
* Single-task integration commits now name the main file alongside the task
  ID. In a Git checkout, `git log --oneline -- docs/studies` gives the
  detailed history of the articles.
