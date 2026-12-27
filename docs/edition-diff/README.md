# Compare catalog snapshots offline

From the repository root, give the earlier and later UTF-8 files in that order.
Both commands read the inputs and write the report to standard output.

```sh
python3.12 -B -m casaubon.edition_diff sources/catalog.json draft.json
python3.12 -B -m casaubon.edition_diff sources/catalog.json draft.json --json
```

For a baseline, supply `sources/catalog.json` twice. Expect
`No catalog changes.` or three empty JSON objects under `added`, `removed`
and `changed`. A successful comparison exits 0 even when differences exist.
Argument, read, validation and alignment errors exit 2 with a diagnostic
on stderr and no report on stdout. Keep any redirected output separate
from both inputs.

In either mode, the command writes diagnostics in UTF-8 even when
`PYTHONIOENCODING` specifies ASCII. Printable arguments such as `λόγος.json`
remain readable. In arguments and filenames, a tab appears as `\t`, a line
feed as `\n` and an escape character as `\x1b`, so a stray argument cannot
put `Changed nicaea-before` on a new line. The command opens the filenames
as supplied and validates the earlier snapshot first.

## Try a hypothetical remapping

This example makes two temporary snapshots from the [local catalog](../../sources/catalog.json).
It deliberately changes the accent, adds punctuation and borrows another
record's document and grant. These are trial edits only. The Python function
`compare(before, after)` accepts paths and returns the same data as `--json`.

```sh
python3.12 -B - <<'PY'
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from casaubon.edition_diff import compare

rows = json.loads(Path("sources/catalog.json").read_text(encoding="utf-8"))
by_id = {row["id"]: row for row in rows}
old, other = by_id["nicaea-before"], by_id["arius-before"]
trial = dict(old, excerpt=old["excerpt"].replace("ὶ", "ι") + ".",
             document=other["document"], grants=other["grants"])
with TemporaryDirectory() as folder:
    before, after = Path(folder) / "before.json", Path(folder) / "after.json"
    for path, row in ((before, old), (after, trial)):
        path.write_text(json.dumps([row], ensure_ascii=False), encoding="utf-8")
    change = compare(before, after)["changed"]["nicaea-before"]
    assert set(change) == {"transcription", "mapping"}
    subprocess.run([sys.executable, "-B", "-m", "casaubon.edition_diff",
                    before, after], check=True)
PY
```

Look for `[2:3] "ὶ" → [2:3] "ι"`, `[22:22] "" → [22:23] "."` and
`Sign reversal  !priorabsence(word) → priorabsence(word)`. The unchanged
editorial reading still describes condemnation. That inconsistency needs
human review even though the new grant belongs to the new key.

Both [325, closing anathemas, second reported proposition](https://www.fourthcentury.com/urkunde-24/)
and [Arius, Letter to Eusebius §4, opening clause](https://www.fourthcentury.com/urkunde-1/)
contain **οὐκ ἦν** in the local excerpts. Reading both as assertions would
give them the same sign. The [case mapping](../../sources/01-nicaea/case.json)
takes the first alternative in Arius and reads the Nicene words under
condemnation, a framing absent from the short quotation. The edition links
identify the catalog sources. No external edition was consulted.

```sh
python3.12 -B -m casaubon source 325 'priorabsence(word)'
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
```

Expect OPPOSED from 325 (Closing anathemas §2) and SUPPORTED from Arius
(Church History I.4, close of letter). The trial leaves these answers intact.
A leading `!` records a signed denial. Constructively ruling out a derivation
is a separate obligation. OPEN is relative to the selected fragment.

## Read the diff

* Each section is keyed by exact ID in sorted order. Added and removed IDs
  include full records. A rename appears in both sections. Row order, JSON
  formatting and grant order have no effect. Grants are sorted for display.
* For shared IDs, only changed fields appear, each with `before` and `after`.
  `transcription` holds `excerpt`, `gloss` holds the English `gloss`,
  `provenance` covers language, work, edition, URL and locator, and `mapping`
  covers editorial reading, document and direct grants. A gloss-only edit
  therefore appears at `changed[id]["gloss"]["gloss"]`.
* For two strings, each entry in `spans` gives `before` and `after` triples
  `[start, end, text]`. Slice each original field with `value[start:end]`.
  Offsets count Unicode code points from zero and exclude the end. Empty
  slices mark insertions or deletions. No folding or normalization occurs.
  A change to or from a null document has whole values only.
* Grant changes include `removed`, `added` and `reversals`. A reversal pairs
  a removed formula with its newly added opposite on the same passage ID.
  The two signs remain in the respective difference lists. Different IDs
  never form a reversal, even when their excerpts match.

## Limits

Both files must pass [catalog.load](../../casaubon/catalog.py) against
the current registry. Use nonempty raw arrays with unique IDs and NFC
excerpts. Search exports include an extra `case` field and fail validation.
An inferred consequence cannot replace a direct grant. Historical registries
are outside this comparison. It cannot verify wording, translation, links
or the fit between a passage and its mapping.

Both files are read into memory. The comparison fixes a common prefix and
then a common suffix per changed string. It rejects a pair if the product
of the remaining lengths exceeds 1,000,000. Within that bound, Python's
`difflib.SequenceMatcher` with `autojunk=False` chooses one alignment.
Repeated text can admit others. Spans recover exact slices and need not
give the shortest edit script. The tool neither pools premises nor runs
inference. [Agda checks emitted contexts](../../agda/README.md), leaving
snapshot differences outside that check.
