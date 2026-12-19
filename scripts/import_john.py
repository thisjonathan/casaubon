"""Extract the two John witnesses from pinned, locally supplied archives."""

import argparse
import re
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

GREEK = "cf8f607b8f7b4c1bc471e211bb51ee86750918485be5a4319b3d8fcda61336d2"
LATIN = "41de172765e2209386d273d352695df54dc2ac85a8ce522fd807f52f6e3fc398"
# Robinson's textonly encoding differs from the parsed files (e.g. y is theta).
LETTERS = str.maketrans("abcdefghiklmnopqrstuvwxyz", "αβχδεφγηικλμνοπψρστυςωξθζ")


def member(archive, name, expected):
    with ZipFile(archive) as z:
        matches = [
            entry
            for entry in z.infolist()
            if entry.filename == name or entry.filename.endswith("/" + name)
        ]
        if len(matches) != 1 or matches[0].file_size > 8 << 20:
            raise ValueError(f"Expected one bounded copy of {name}")
        data = z.read(matches[0])
    if sha256(data).hexdigest() != expected:
        raise ValueError(
            f"Unrecognized version of {name}. Inspect edition and rights before updating."
        )
    return data.decode("utf-8-sig")


def greek(raw):
    # Keep the empty 5:4 marker and brackets spanning multiple verses.
    verses = re.split(r"(?m)^[ ]*([0-9]+:[0-9]+)\b", raw)
    if verses[0].strip():
        raise ValueError("Unexpected preface")
    for ref, block in zip(verses[1::2], verses[2::2]):
        text = " ".join(block.split()).translate(LETTERS)
        if not re.fullmatch(r"[α-ω\[\] ]*", text):
            raise ValueError(f"Unexpected letter at {ref}")
        yield (ref + " " + text).rstrip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("westcott_hort", type=Path)
    parser.add_argument("latvuc", type=Path)
    parser.add_argument("destination", type=Path, help="New output directory")
    args = parser.parse_args()
    grc = member(args.westcott_hort, "textonly/JOH.WH", GREEK)
    lat = member(args.latvuc, "latVUC_vpl.txt", LATIN)
    texts = {
        "john-wh.txt": list(greek(grc)),
        "john-clementine.txt": [row[4:] for row in lat.splitlines() if row.startswith("JOH ")],
    }
    args.destination.mkdir()
    for name, lines in texts.items():
        (args.destination / name).write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
