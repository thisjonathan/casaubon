# Compare catalog snapshots offline

“Before he was begotten he was not.” The [local catalog](../../sources/catalog.json)
gives this English gloss for a claim that the bishops at Nicaea
quote to condemn. How could a comparison of two catalog snapshots
report a **sign reversal** for that quotation while the council’s
answer stays the same?

The local excerpts from [325, closing anathemas, second reported
proposition](https://www.fourthcentury.com/urkunde-24/) and [Arius, Letter to
Eusebius §4, opening clause](https://www.fourthcentury.com/urkunde-1/) both
contain **οὐκ ἦν** (“he was not”). The excerpt from Nicaea omits the
condemnation. If we read the quoted words as the bishops’ own assertion, they
appear to agree with Arius.

The [case mapping](../../sources/01-nicaea/case.json) distinguishes the voices.
It takes Arius to affirm the first of his alternatives, that the Son did not
exist before he was begotten, and the council to deny that claim. The edition
links identify the catalog’s sources. No external edition was consulted.

The editors record each affirmation or denial they take directly
from a passage as a premise, or *grant*, in the registry. A catalog
record can link the excerpt to a document and cite its grants.
In the example below we change both the Greek transcription and
the link. The comparison shows which edits account for the reversal.
We then ask what follows from each document’s registered premises.

To compare your own files, run either command from the repository
root with two UTF-8 snapshots, earlier first. Here `draft.json` is
the proposed replacement for the catalog. Any record missing from
the draft counts as a removal. Both commands read the files without
modifying either and write to standard output. Keep redirected output
separate from both inputs.

```sh
python3.12 -B -m casaubon.edition_diff sources/catalog.json draft.json
python3.12 -B -m casaubon.edition_diff sources/catalog.json draft.json --json
```

Supply `sources/catalog.json` twice to get `No catalog changes.` or
three empty JSON objects under `added`, `removed`, and `changed`.
Success exits 0 even with differences. Argument, read, validation, and
alignment errors exit 2 with a diagnostic on stderr and no report on stdout.

## Try a hypothetical remapping

The example creates both snapshots in a temporary directory. Each
contains just one record with the ID `nicaea-before`. In the second
copy we remove an accent from the Greek and add a full stop. We also
borrow the document key and grant from `arius-before`, keeping
Nicaea’s citation, the English gloss, and the editor’s account of
the condemnation.

The Python function `compare(before, after)` takes paths and returns
the same data as `--json`.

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

Under `Changed nicaea-before`, the line for `transcription.excerpt`
shows the two copies of the Greek. The next two lines locate the
lost accent, `[2:3] "ὶ" → [2:3] "ι"`, and the added full stop,
`[22:22] "" → [22:23] "."`. To decide which transcription is accurate,
we would need to check the cited edition.

The line `Sign reversal  !priorabsence(word) → priorabsence(word)`
reports the change in `mapping.grants`. Under the same passage ID,
an affirmation has replaced a denial. Why does the catalog accept
the opposite sign? The clue is in `mapping.document`. The record
now points to `Arius` in place of `325`. Since the affirmation is
a direct grant of `Arius`, the draft passes validation. Changing
the sign alone would have failed because `325` has no such grant.

The report omits unchanged fields. When we return to the record,
we find that the citation still sends us to Nicaea’s closing
anathemas and the editorial note still describes condemnation.
If we mean to document the council’s response, we have reason to
restore the link to `325` and its denial, whatever we decide about
the accent and the full stop.

The `source` commands below read the registered premises for `325`
and `Arius` independently of either snapshot. We ask each document
whether the Son once did not exist.

```sh
python3.12 -B -m casaubon source 325 'priorabsence(word)'
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
```

Expect OPPOSED from 325 (Closing anathemas §2) and SUPPORTED from Arius
(Church History I.4, close of letter). Both answers stand because the
trial changed which document the record points to, leaving the premises
in each document intact.

The leading `!` records a signed denial. Constructively ruling out a
derivation of the affirmative takes a separate argument. OPEN means
neither sign follows in the selected fragment.

## Read the diff

* Each section sorts records by exact ID. A rename appears in both
  `removed` and `added`, which show full records. Row order, JSON formatting,
  and grant order have no effect. Grants are sorted for display.
* Shared IDs show only changed fields, with `before` and `after`.
  Check `transcription` for the `excerpt`, `provenance` for language, work,
  edition, URL, and locator, and `mapping` for the editorial reading,
  document, and direct grants. An edit confined to the English gloss appears at
  `changed[id]["gloss"]["gloss"]`.
* For two strings, each entry in `spans` gives `before` and `after` triples
  `[start, end, text]`. Slice each original field with `value[start:end]`.
  Offsets count Unicode code points from zero and exclude the end. Empty
  slices mark insertions or deletions. No folding or normalization occurs.
  A change to or from a null document has whole values only.
* Grant changes include `removed`, `added`, and `reversals`. A reversal pairs
  a removed formula with its newly added opposite on the same passage ID.
  The two signs remain in the respective difference lists. Different IDs
  never form a reversal, even when their excerpts match.

Both modes open filenames as supplied and validate the earlier snapshot
first. Diagnostics use UTF-8 even when `PYTHONIOENCODING` specifies ASCII.
Printable arguments such as `λόγος.json` stay readable. In arguments and
filenames, tabs, line feeds, and escape characters appear as `\t`, `\n`,
and `\x1b`, so a stray argument cannot put `Changed nicaea-before` on
a new line.

## Limits

Both files must pass [catalog.load](../../casaubon/catalog.py) against
the same current registry. Use nonempty raw arrays with unique IDs
and NFC excerpts. Search exports fail because they include `case`.
An inferred consequence cannot replace a direct grant. The comparison
cannot recover historical registries or verify wording, translation,
links, or the fit between passage and mapping.

Both files are read into memory. The comparison fixes a common prefix and
then a common suffix per changed string. It rejects a pair if the product
of the remaining lengths exceeds 1,000,000. Within that bound, Python's
`difflib.SequenceMatcher` with `autojunk=False` chooses one alignment.
Repeated text can admit others. Spans recover exact slices and need not
give the shortest edit script. The tool neither pools premises nor runs
inference. [Agda checks emitted contexts](../../agda/README.md), leaving
snapshot differences outside that check.
