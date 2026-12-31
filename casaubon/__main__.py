"""Run the corpus, inspect source mappings, or explore graph reductions."""
import argparse
from contextlib import nullcontext, redirect_stdout
from dataclasses import asdict
from io import StringIO
import json
from pathlib import Path
import sys

from .commands import command_inventory


def write_json(command, **fields):
    data = {"version": 1, "command": command, **fields}
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))


def show_source(code, query, *, as_json=False):
    from . import dialogue
    from .registry import DOCS

    if code not in DOCS:
        raise ValueError(f"Unknown document {code!r}. Run python3 -m casaubon list.")
    doc = DOCS[code]
    path = f"sources/{doc.case}/case.json"
    proofs = dialogue.close((code,))
    verdict = None
    blocked = []
    if query is not None:
        query = dialogue.typed(query)
        verdict = dialogue.status(proofs, query)
        signs = (query, dialogue.flip(query))
        selected = [proofs[q] for q in signs if q in proofs]
        if verdict == "open":
            for key, rule in dialogue.RULES.items():
                if rule.conclusion in signs:
                    missing = [q for q in rule.premises if q not in proofs]
                    blocked.append(dict(rule=key, conclusion=rule.conclusion, missing=missing))
    else:
        selected = [pr for p, pr in proofs.items() if p not in doc.claims]

    passages = {}
    for claim, locator in doc.grant_locations():
        passages.setdefault(locator, []).append(claim)
    if as_json:
        annotations = {}
        if any(o.role != "unspecified" for o in doc.occurrences):
            annotations["occurrences"] = [asdict(o) for o in doc.occurrences]
        return write_json(
            "source", document=code, case=doc.case, path=path, title=doc.title, url=doc.url,
            passages=[dict(locator=loc, grants=grants) for loc, grants in passages.items()],
            query=query, verdict=verdict, proofs=[asdict(pr) for pr in selected], blocked=blocked,
            **annotations,
        )
    print(f"{doc.title} [{code}]\n{doc.url}\n{path}")
    if query is not None:
        print("\n" + verdict.upper() + "  " + query)
        for pr in selected:
            print("\n".join(pr.lines(1)))
        for item in blocked:
            print(f"  BLOCKED  {item['rule']} yields {item['conclusion']}, "
                  f"needs {', '.join(item['missing'])}")
        return
    for locator, grants in passages.items():
        print(f"\n{locator}")
        for claim in grants:
            print("  " + claim)
    if selected:
        print("\nAdditional consequences of the rules")
        for pr in selected:
            print("  " + next(pr.lines()))


def main():
    parser = argparse.ArgumentParser(prog="python3 -m casaubon", description=__doc__)
    commands = parser.add_subparsers(dest="action", metavar="command")
    listing = commands.add_parser("list", help="list cases and the source keys they define")
    search = commands.add_parser("catalog", help="search Greek and Latin excerpts")
    # No global options take values. argparse can reach subcommand help
    # past an unknown option, but top-level help stops parsing immediately.
    action = next((arg for arg in sys.argv[1:]
                   if not arg.startswith("-") or arg in ("-h", "--help")), None)
    if action == "catalog":
        from . import catalog
        catalog.configure(search)
    play = commands.add_parser("run", help="replay one or more cases, e.g. run 01 04")
    play.add_argument("cases", nargs="+", metavar="CASE", help="number, slug or all")
    play.add_argument("--quiet", action="store_true", help="print totals only")
    play.add_argument("--emit", type=Path, help="write a fresh Agda module")
    src = commands.add_parser("source", help="map a document code to premises and consequences")
    src.add_argument("code", help="for example 431, Arius, or Gregory101")
    src.add_argument("claim", nargs="?", help="optional signed formula to explain")
    for command in (listing, play, src):
        command.add_argument("--json", action="store_true", help="write one versioned JSON object")
    commands.add_parser("explore", help="compute product cores for the two triads")
    commands.add_parser("generate", help="regenerate the Agda corpus and example certificates")
    commands.add_parser("check", help="check that the generated Agda files match the inputs")
    atlas = commands.add_parser("visualize", help="open a view of the offline research atlas")
    if action == "visualize":
        from . import visualize
        atlas.add_argument("view", choices=visualize.VIEWS)
        atlas.add_argument("-o", "--output", type=Path, help="create a new file (default stdout)")
        atlas.add_argument("--json", action="store_true", help="emit the atlas data without HTML")
    describe = commands.add_parser("describe", help="list offline tools")
    describe.add_argument("--json", action="store_true", help="include formats, examples and guides in JSON")
    args = parser.parse_args()
    if args.action is None:
        parser.print_help()
        return
    if args.action == "visualize":
        return visualize.export(args)
    if args.action == "describe":
        rows = command_inventory()
        if args.json:
            return write_json("describe", commands=rows)
        for row in rows:
            print(f"{row['name']:<26} {row['summary']}")
        return
    if args.action == "explore":
        from . import explore
        return explore.main()
    if args.action in ("generate", "check"):
        from . import make_cases
        return make_cases.main(["--check"] if args.action == "check" else [])
    from . import dialogue
    from .registry import CASES, get_case

    dialogue.validate()
    if args.action == "catalog":
        # Preserve transcriptions in both formats even with lossy stdout codecs.
        with redirect_stdout(StringIO()) as output:
            catalog.show(args)
        sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
    elif args.action == "list":
        if args.json:
            return write_json("list", cases=[
                dict(number=c.number, name=c.name, question=c.question, documents=c.books)
                for c in CASES.values()
            ])
        for case in CASES.values():
            print(f"{case.name:<24} {', '.join(case.books) or 'exercise':<24} {case.question}")
    elif args.action == "source":
        show_source(args.code, args.claim, as_json=args.json)
    elif args.action == "run":
        cases = CASES.values() if args.cases == ["all"] else [get_case(n) for n in args.cases]
        samples = []
        quiet = args.quiet or args.json
        # Publish replay and notice together only after a successful write.
        output = sys.stdout
        pending = StringIO() if args.emit and not args.json else None
        with redirect_stdout(pending) if args.emit else nullcontext():
            for case in cases:
                if not quiet:
                    print(f"\n{case.name} · {case.question}")
                samples.extend(dialogue.replay(case.path, quiet=quiet).samples)
            if args.emit:
                # Even quiet runs print the destination in the emission notice.
                if pending is not None and output.encoding:
                    errors = output.errors or "strict"
                    pending.getvalue().encode(output.encoding, errors)
                    str(args.emit).encode(output.encoding, errors)
                dialogue.emit(samples, args.emit)
        if pending is not None:
            output.write(pending.getvalue())
        if args.json:
            return write_json("run", cases=[case.name for case in cases], samples=[
                dict(documents=docs, local=local, query=p, verdict=v, provenance=label)
                for docs, local, p, v, label in samples
            ])
        noun = "case" if len(cases) == 1 else "cases"
        print(f"{len(samples)} judgments in {len(cases)} {noun}.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from None
