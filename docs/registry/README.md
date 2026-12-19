# Check a source collection offline

From the repository root, inspect the direct grants in
[case 07](../../sources/07-wills/case.json) with Python 3.10 or newer.

```python
from casaubon.registry import SOURCES, discover, get_case

cases, books = discover(SOURCES)
assert cases["07"].books == ("681", "2014")
assert get_case("wills") == cases["07"]
print(books["681"].claims["count(naturalwills,two)"])
```

The result is `Exposition, natural volitions and action`. The locator comes
from the local editorial mapping. The rule excluding one natural will is a
separate inference. See the [two readings](../../sources/07-wills/README.md)
for why a question about one *personal* will stays open in the selected
681 fragment until B adds 2014.

To check a draft, pass a `pathlib.Path` to the directory containing the case
folders to `discover`. It returns fresh case and document dictionaries.
`get_case` and the CLI still use the checked-in collection loaded at import.
Follow the [source workflow](../../sources/README.md#add-a-case) to include a draft.

* Discovery visits case folders in name order, ignoring files and folders
  starting with a dot or underscore. Include `dialogue.txt` and UTF-8
  `case.json` in each case. Use a unique two-digit number and lowercase
  alphanumeric slug with optional internal hyphens. Each selector must
  identify just one case. For example, `07`, `7`, `07-wills` and `wills`
  all select the same case. Reserve `all` for replaying the collection.
* Supply exactly a nonblank string `question` and a `documents` object.
  An empty object is valid for [an exercise](../../sources/10-premises/case.json).
  Document keys are unique across cases, case-sensitive and ASCII
  alphanumeric. The dialogue reserves `seven` and `none`.
* Each document has exactly a nonblank string `title`, an HTTPS `url` with
  a host, and a nonempty `passages` object. Give each nonblank locator a
  nonempty list of signed literals. Duplicate JSON keys at any level and
  repeated signed literals within a document raise `ValueError`. Different
  documents may share grants. Input order within a case is preserved.
* After JSON escapes are decoded, the question, title, URL and passage
  locators must each be encodable as UTF-8. For example, the passage entry
  `"\ud800": ["union"]` raises `ValueError` during discovery because the
  surrogate is unpaired. The pair `"\ud800\udc00"` decodes to U+10000.
  Discovery preserves the decoded text without normalizing it, including
  Greek letters with combining accents.
* Write a predicate alone or with a nonempty comma-separated list of
  names in parentheses. Names start with a lowercase ASCII letter and
  continue with lowercase ASCII letters or digits. Use no spaces. One
  optional leading `!` marks a signed denial, as in `!opposition`.
  An empty string or a lone `!` reports the case file, document and locator.

Discovery checks structure only. It does not fetch URLs, verify editions,
read dialogue moves or decide whether a mapping is justified. For example,
the hypothetical `mind(icon)` passes the spelling check. In the loaded
corpus, `dialogue.validate()` checks vocabulary, arity and sorts and would
reject that argument. Run the following from the root to replay the
collection and compare both generated Agda files with current inputs.

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
```

The comparison does not type-check proofs. See the
[Agda guide](../../agda/README.md#what-the-check-establishes) for that step.
