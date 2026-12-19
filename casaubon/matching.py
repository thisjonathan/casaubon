"""Unicode comparison keys and optional Greek iota matching."""

import unicodedata


def fold(text):
    """Remove accents for lookup only. Case folding also unifies final sigma."""
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).casefold()


def _keys(text, caseless):
    key = fold(text)
    if not caseless:
        return (key,)
    # Casefold U+0345 to a written iota before fold removes combining marks.
    return key, fold(unicodedata.normalize("NFD", text).casefold())


def _matches(left, right):
    return left[0] == right[0] or (len(left) == 2 and left[1] == right[1])


_SUBSCRIPT = "\u0345"


def _substring_key(text):
    # Preserve subscript positions through folding. Written iotas stay literal.
    parts = unicodedata.normalize("NFD", text).split(_SUBSCRIPT)
    return _SUBSCRIPT.join(map(fold, parts))


def _contains(text, needle):
    """Match folded strings with an optional iota at each U+0345 on either side."""
    if _SUBSCRIPT not in text and _SUBSCRIPT not in needle:
        return needle in text
    if len(needle) - needle.count(_SUBSCRIPT) > len(text):
        return False
    # row[j] records whether needle[:j] matches a suffix of the text so far.
    # Restart at every character. Only subscripts can be skipped.
    row = [True]
    for q in needle:
        row.append(row[-1] and q == _SUBSCRIPT)
    for char in text:
        previous, row = row, [True]
        for j, q in enumerate(needle, 1):
            row.append(
                (previous[j - 1] and char.casefold() == q.casefold())
                or (char == _SUBSCRIPT and previous[j])
                or (q == _SUBSCRIPT and row[j - 1])
            )
        if row[-1]:
            return True
    return row[-1]
