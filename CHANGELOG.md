# Changelog

This log records changes that affect how a reader interprets a case, reproduces
a result or works with the repository. Entries under **Unreleased** describe
the current branch. A new study or a stronger test need not change any of
the canonical judgments.

## Unreleased

### Studies and evidence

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

* The offline ZIP now includes the individual studies and proof notes.
  Previously it contained the study directory but omitted the articles
  linked from it.
* The repository's research manager can revisit incomplete experiments,
  request bounded patch corrections and preserve reproduced computations
  separately from interpretations. Operators can add a named batch of work
  and keep concurrent edits to separate files while reviews are in progress.
* [Editorial reviews](research_manager/README.md#editorial-review-across-studies)
  compare verified studies at one commit. Each recommendation cites passages
  from at least two articles, with line numbers checked against that commit.
* Single-task integration commits now name the main file alongside the task
  ID. In a Git checkout, `git log --oneline -- docs/studies` gives the
  detailed history of the articles.
