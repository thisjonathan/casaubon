"""Build a reproducible source archive using only the Python standard library."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "dist" / "Casaubon.zip"
PATTERNS = (
    "CITATION.cff", "docs/history/facsimiles/gelasius-1918-193.jpg",
    "sources/_editions/*.json", "sources/_editions/*.md",
    ".gitignore", "Makefile", "README.md", "CHANGELOG.md", "dialogue.py",
    "casaubon/README.md", "casaubon/figures.html", "casaubon/**/*.py", "scripts/*.py", "tests/*.py", "docs/**/*.md", "docs/atlas.html",
    "sources/_texts/README.md", "sources/_texts/john-wh.txt", "sources/_texts/john-clementine.txt",
    "sources/_texts/first1k/README.md", "sources/_texts/first1k/editions.json",
    "sources/_texts/first1k/*.xml",
    "sources/_reception/command-and-touch.json",
    "sources/README.md", "sources/catalog.json", "sources/[0-9][0-9]-*/README.md",
    "sources/[0-9][0-9]-*/case.json", "sources/[0-9][0-9]-*/dialogue.txt",
    "agda/README.md", "agda/*.agda",
)


def build(target):
    target.parent.mkdir(parents=True, exist_ok=True)
    files = sorted({p for pattern in PATTERNS for p in ROOT.glob(pattern)})
    with ZipFile(target, "w") as out:
        for path in files:
            if path.is_symlink() or ROOT not in path.resolve().parents:
                raise ValueError(f"Refusing unexpected link {path}")
            member = (Path("Casaubon") / path.relative_to(ROOT)).as_posix()
            info = ZipInfo(member, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    return len(files)


def main():
    count = build(ARCHIVE)
    print(f"Built {ARCHIVE.relative_to(ROOT)} with {count} files.")


if __name__ == "__main__":
    main()
