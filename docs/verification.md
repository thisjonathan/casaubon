# Which check should I run?

Start at the repository root or the unpacked `Casaubon/` directory. The
Python checks use the standard library on Python 3.10+ (examples use 3.12).
Choose the row closest to the change. Each link opens the assertions.

| Change | Focused command | Evidence |
| --- | --- | --- |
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
unchecked. A signed denial supplies evidence for one sign. An open certificate
rules out derivations of both. Pooling combines premises, while comparison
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
