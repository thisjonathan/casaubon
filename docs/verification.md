# Which check should I run?

A replay can tell us whether a dialogue still gives the expected answers. To
find out *why* an answer changed, we also need to know which reading supplied
its premises. The comparison below illustrates the difference. For a change to
the software or a particular case, the table of focused checks gives the
relevant commands.

The commands run from the repository root or the unpacked `Casaubon/`
directory. The Python checks use the standard library on Python 3.10+ (examples
use 3.12).

## Which edition am I checking?

Gregory calls Christ *capable of suffering* in the flesh. Can we cite him
alongside Cyril for the claim that Christ *did suffer*? The [registered
reading](../sources/12-gregory/case.json) takes the wider letter to warrant it.
In the [parallel edition](../sources/_editions/alternative.json), the adjective
alone leaves the event open.

Ordinary replay uses the 13 registered cases, with their language, rules, 114
document–premise associations, and 150 judgments. Of those 150 answers, only
[the Author’s question](../sources/12-gregory/dialogue.txt#L18) changes when we
substitute the parallel edition. The verdict goes from `SUPPORTED` to `OPEN`
because neither sign now follows.

The first check below [compares the editions](research/editorial-invariance.md)
by substituting `Gregory101`, `553`, `681` and `1994` in memory. Restore
any reference document to reverse that choice. For example, keep the
wider reading of Gregory but count suffering directly at Constantinople II
(`553`). Since the registered rule already infers suffering from
crucifixion, the council’s conclusions stay fixed even [when pooled
with other premises](research/what-survives.md). What changes is that
Gregory, Cyril and the council now share a direct premise.

Follow the [passage index](../sources/_editions/index.md) to E12
(Early Church Texts via the catalog) and E08 (Papal Encyclicals,
Anathema 3). The [excerpts](../sources/_editions/passages.json) separate
quoted words from editorial context notes. The [five warrants](../sources/_editions/links.json)
explain how to [recover both triangles](research/triangle-evidence.md)
from catalog links supplemented with existing reference premises.
This exercise keeps the wider Gregory. The [competing readings](../sources/_editions/comparison.md)
are model reconstructions. Masking cannot establish human consensus.

For a transcription check, compare [the letter to Nicomedia](history/textual-limits.md)
with [page 193, line 15](history/facsimiles/gelasius-1918-193.jpg).
The scan supplies the missing noun “will” while the apparatus preserves
two endings for “divided”. Follow [CITATION.cff](../CITATION.cff) to cite
Jonathan Sparling’s Casaubon with the commit or release used. Record
your reading and cite the [textual editions](../sources/_editions/README.md)
separately.

## Can I reproduce the archive?

With Make, Python and Agda installed, run `make verify-dist` at the root.
If needed, select the executables with `make verify-dist PYTHON=python3.12 AGDA=agda`.
The [target](../Makefile) runs [the archive check](../scripts/verify_dist.py)
in a temporary directory. It builds and extracts a ZIP, clears `PYTHONPATH`,
disables user site packages and runs the corpus check, full replay, Python
suite and `agda --no-libraries All.agda` on the extracted copy. It then
rebuilds from that copy and requires identical ZIP bytes. This tests two
builds in one environment. Use `make dist` to keep an archive.

## Focused checks

Choose the row closest to the change. Each link opens the assertions.

| Change | Focused command | Evidence |
| --- | --- | --- |
| [Edition comparison](../tests/test_v1_invariance.py) | `python3.12 -B -m unittest tests.test_v1_invariance` | Replays the reference questions against both sets of premises and compares their grounds. |
| [Agreement census](../tests/test_agreement_topology.py) | `python3.12 -B -m unittest tests.test_agreement_topology` | `agreement.census` saves each family of witness groups and the members of each group before checking individual claims. Even with one-pass iterators, the [same two pairs](research/agreement-topology.md) stand out among 2,080. |
| [Certificate export](../tests/test_rule_trace.py) | `python3.12 -B -m unittest tests.test_rule_trace` | `dialogue.emit` counts validated answers without asking an exhausted input iterator for its length. A bad final verdict leaves no file. |
| [Case or study](../tests/test_study_07.py) | `python3.12 -B -m unittest tests.test_study_07` | Checks case 07 citations and replays the printed exercise. Substitute the study’s two-digit number for another case. |
| [Catalog passage](../tests/test_catalog.py) | `python3.12 -B -m unittest tests.test_catalog` | Checks Greek lookup, quoted claims with opposite signs and links to direct grants. |
| [Phrase reading](../tests/test_reading_table.py) | `python3.12 -B -m unittest tests.test_reading_table` | Compares each signed reading with live questions for each document. |
| [Dialogue state](../tests/test_session_laws.py) | `python3.12 -B -m unittest tests.test_session_laws` | Compares selected scripts with a small independent model of readings, pooling and nested restoration. |
| [Reader HTML](../tests/test_reader.py) | `python3.12 -B -m unittest tests.test_reader` | Checks embedded passages, grant locators and escaping. |
| [Replay HTML](../tests/test_replay_html.py) | `python3.12 -B -m unittest tests.test_replay_html` | Compares line and judgment boundaries with ordinary replay. |
| [Ground rules](../tests/test_rulecheck.py) | `python3.12 -B -m unittest tests.test_rulecheck` | Checks dependency order and rejection of cycles, even on alternative routes. |
| [Certificate generation](../tests/test_certificate_parity.py) | `python3.12 -B -m unittest tests.test_certificate_parity` | Compares forward verdicts with backward generation for zero, one and two documents without local assumptions. |
| [Pattern search](../tests/test_pattern_search.py) | `python3.12 -B -m unittest tests.test_pattern_search` | Checks finite core examples and truncation at the search budget. |
| [Distribution](../tests/test_offline_archive.py) | `python3.12 -B -m unittest tests.test_offline_archive` | Builds a temporary ZIP and checks selected links and article bytes. |

For a changed [case](../sources/README.md), inspect the actual turns with
`python3.12 -B -m casaubon run 07`. In the [wills transcript](../sources/07-wills/dialogue.txt),
both speakers share 681. “One will” is initially `AMBIGUOUS` (a diagnostic).
A’s natural reading is `OPPOSED`. B’s personal reading is `OPEN` in this
fragment and becomes `SUPPORTED` when B alone adds 2014. Review the
[mapping](../sources/07-wills/case.json) separately. Agreement with the
software cannot authenticate a transcription, gloss or editorial choice.

## When to widen the check

1. **Replay** with `python3.12 -B -m casaubon run all --quiet` to exercise all
   shipped transcripts. An unchanged judgment count can hide a changed verdict.
2. **Compare** with `python3.12 -B -m casaubon check`. This validates the corpus
   and catalog links, replays the examples and compares fresh output byte for
   byte with [Councils](../agda/Councils.agda) and [Sessions](../agda/Sessions.agda)
   without writing or invoking Agda. For intentional changes,
   [regenerate both together](regeneration/README.md)
   with `python3.12 -B -m casaubon generate`, review the diff and repeat the check.
3. **Run the offline suite** with `python3.12 -B -m unittest -v` or use
   [`make test`](../Makefile) for the comparison followed by the suite.
   `make dist` runs that target and [builds](../scripts/package.py)
   `dist/Casaubon.zip`. To test the delivered copy, unpack it into a fresh
   directory and repeat the Python checks inside `Casaubon/`.
4. **Type-check** a changed proof first, for example
   `(cd agda && agda --no-libraries StatusLaws.agda)` for the
   [sign laws](../agda/StatusLaws.agda). Then check the full import graph with
   `(cd agda && agda --no-libraries All.agda)`. `make agda` runs this last
   command alone. `make verify` combines it with `make test`. Neither target
   regenerates files.

[Forward closure](../casaubon/dialogue.py) and [backward search](../casaubon/certify.py)
share grants and rules. [Agda](../agda/README.md) checks verdicts in emitted
contexts and the hand-written results imported by [All](../agda/All.agda).
It leaves the translation of [turns](dialogues/README.md) into contexts
unchecked. A signed denial supplies evidence for the negative sign without
proving constructive negation. An open certificate rules out a derivation
of either sign in that context. Pooling combines premises, while comparison
intersects independently derived conclusions. For [patterns](patterns/README.md),
the core preserves shared existential conjunctions. The product has the
unique pairing of maps. The Python search is separate from those proofs.

## Separate checks

For keyboard behavior, visible focus and layout, follow the
[reader browser plans](reader/README.md) on freshly generated HTML.
The Python renderer tests do not execute JavaScript.

Only the repository includes `research_manager/`. Its tests require Git
and separate discovery. The similarly named `tests/test_rmgr_*.py` exercise
Casaubon dialogues and ship in the archive.

```sh
python3.12 -B -m unittest discover -s research_manager/tests -v
```

See `research_manager/README.md` in the checkout for the optional Playwright
and Chrome setup. Real browser tests require `RMGR_TEST_BROWSER=1`.
Neither the manager nor browser tooling is required for the offline suite.
