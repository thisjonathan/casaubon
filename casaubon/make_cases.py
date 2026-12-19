"""Regenerate the two proof modules or check them for drift."""
import argparse
from . import catalog
from .registry import AGDA
from .certify import kernel, sessions
from .dialogue import examples, validate


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    validate()
    catalog.load()
    cases = examples()
    files = {"Councils.agda": kernel(), "Sessions.agda": sessions(cases)}
    for filename, text in files.items():
        path = AGDA / filename
        if args.check:
            if path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"{filename} is stale. Run python3 -m casaubon generate")
        else:
            path.write_text(text, encoding="utf-8")
    print(f"{len(cases)} judgments from the example dialogues.")


if __name__ == "__main__":
    main()
