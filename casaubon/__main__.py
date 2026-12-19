"""Run the corpus, inspect source mappings, or explore graph reductions."""
import argparse
from pathlib import Path

from . import catalog, dialogue, explore, make_cases
from .registry import CASES, DOCS, get_case


def show_source(code, query):
    if code not in DOCS:
        raise ValueError(f"Unknown document {code!r}. Run python3 -m casaubon list.")
    doc = DOCS[code]
    print(f"{doc.title} [{code}]\n{doc.url}\nsources/{doc.case}/case.json")
    proofs = dialogue.close((code,))
    if query is not None:
        p = dialogue.typed(query)
        print("\n" + dialogue.status(proofs, p).upper() + "  " + p)
        for q in (p, dialogue.flip(p)):
            if q in proofs:
                print("\n".join(proofs[q].lines(1)))
        if p not in proofs and dialogue.flip(p) not in proofs:
            for key, rule in dialogue.RULES.items():
                if rule.conclusion in (p, dialogue.flip(p)):
                    missing = [q for q in rule.premises if q not in proofs]
                    print(f"  BLOCKED  {key} yields {rule.conclusion}, needs {', '.join(missing)}")
        return
    last = None
    for p, anchor in doc.claims.items():
        if last != anchor:
            print(f"\n{anchor}")
            last = anchor
        print("  " + p)
    inferred = [pr for p, pr in proofs.items() if p not in doc.claims]
    if inferred:
        print("\nAdditional consequences of the rules")
        for pr in inferred:
            print("  " + next(pr.lines()))


def main():
    parser = argparse.ArgumentParser(prog="python3 -m casaubon", description=__doc__)
    commands = parser.add_subparsers(dest="action", metavar="command")
    commands.add_parser("list", help="list cases and the source keys they define")
    catalog.configure(commands.add_parser("catalog", help="search Greek and Latin excerpts"))
    play = commands.add_parser("run", help="replay one or more cases, e.g. run 01 04")
    play.add_argument("cases", nargs="+", metavar="CASE", help="number, slug or all")
    play.add_argument("--quiet", action="store_true", help="print totals only")
    play.add_argument("--emit", type=Path, help="write a fresh Agda module")
    src = commands.add_parser("source", help="map a document code to premises and consequences")
    src.add_argument("code", help="for example 431, Arius, or Gregory101")
    src.add_argument("claim", nargs="?", help="optional signed formula to explain")
    commands.add_parser("explore", help="compute product cores for the two triads")
    commands.add_parser("generate", help="regenerate the Agda corpus and example certificates")
    commands.add_parser("check", help="check that the generated Agda files match the inputs")
    args = parser.parse_args()
    if args.action is None:
        parser.print_help()
        return
    if args.action == "explore":
        return explore.main()
    if args.action in ("generate", "check"):
        return make_cases.main(["--check"] if args.action == "check" else [])
    dialogue.validate()
    if args.action == "catalog":
        catalog.show(args)
    elif args.action == "list":
        for case in CASES.values():
            print(f"{case.name:<24} {', '.join(case.books) or 'exercise':<24} {case.question}")
    elif args.action == "source":
        show_source(args.code, args.claim)
    elif args.action == "run":
        cases = CASES.values() if args.cases == ["all"] else [get_case(n) for n in args.cases]
        samples = []
        for case in cases:
            if not args.quiet:
                print(f"\n{case.name} · {case.question}")
            samples.extend(dialogue.replay(case.path, quiet=args.quiet).samples)
        if args.emit:
            dialogue.emit(samples, args.emit)
        noun = "case" if len(cases) == 1 else "cases"
        print(f"{len(samples)} judgments in {len(cases)} {noun}.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from None
