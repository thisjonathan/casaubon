"""Run the corpus, inspect source mappings, or explore graph reductions."""
import argparse
from contextlib import nullcontext, redirect_stdout
from dataclasses import asdict
from io import StringIO
import json
from pathlib import Path
import sys

from . import catalog, dialogue, explore, make_cases
from .registry import CASES, DOCS, get_case


def write_json(command, **fields):
    data = {"version": 1, "command": command, **fields}
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))


def show_source(code, query, *, as_json=False):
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
    for claim, locator in doc.claims.items():
        passages.setdefault(locator, []).append(claim)
    if as_json:
        return write_json(
            "source", document=code, case=doc.case, path=path, title=doc.title, url=doc.url,
            passages=[dict(locator=loc, grants=grants) for loc, grants in passages.items()],
            query=query, verdict=verdict, proofs=[asdict(pr) for pr in selected], blocked=blocked,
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


def command_inventory():
    """Describe entry points without importing tools or running examples."""
    rows = []

    def add(name, summary, *args, formats=("text", "json"), guide=None,
            writes="none", status=0):
        if name.endswith(".py"):
            prefix = [name]
        elif name.startswith("casaubon."):
            prefix = ["-m", name]
            if guide is None:
                slug = name.split(".")[1].replace("_", "-")
                guide = f"docs/{slug}/README.md"
        else:
            prefix = ["-m", "casaubon", name]
        argv = ["python3", "-B", *prefix, *args]
        if "json" in formats and name != "casaubon.staging":
            argv.append("--json")
        rows.append(dict(name=name, summary=summary, formats=formats, argv=argv,
                         guide=guide or "docs/cli/README.md", writes=writes, exit=status))

    text = ("text",)
    html = ("html",)
    dialogue_guide = "docs/dialogues/README.md"
    regeneration = "docs/regeneration/README.md"
    patterns = "docs/patterns/README.md"
    wills = "sources/07-wills/dialogue.txt"
    passion = "suffered(word,human)"

    add("describe", "List offline entry points and examples")
    add("list", "List cases and document keys")
    add("catalog", "Search Greek and Latin excerpts and mappings", "crucifixus",
        guide="sources/README.md")
    add("source", "Inspect signed grants and consequences", "Leo28", passion)
    add("run", "Replay cases and optionally emit certificates", "07",
        formats=("text", "json", "agda"))
    add("explore", "Compute finite product cores", formats=text, guide=patterns)
    add("check", "Validate mappings and compare generated Agda text",
        formats=text, guide=regeneration)
    add("generate", "Regenerate Councils and Sessions together",
        formats=("agda",), guide=regeneration, writes="replace")

    add("casaubon.argument_map", "Trace a signed question to passages", "Leo28", passion,
        "--output", "passion.html", formats=html, writes="replace")
    add("casaubon.atlas", "Compare individual document fragments", "--output", "atlas.html",
        formats=html, writes="replace")
    add("casaubon.bibliography", "List editions and registry locators", formats=("markdown", "json"))
    add("casaubon.catalog_sqlite", "Export a catalog snapshot", "catalog.sqlite",
        formats=("sqlite",), writes="create")
    add("casaubon.collation", "Align passages and compare grant links", "arius-before", "nicaea-before")
    add("casaubon.collection", "Build the collection guide", "--output", "collection.html",
        formats=html, writes="create")
    add("casaubon.compare", "Compare separate document consequences", "325", "Arius")
    add("casaubon.completions", "Find minimal hypothetical additions", "theotokos(mary)",
        "--doc", "Nestorius", "--candidate", "born(word,mary,human)", "--max-checks", "2")
    add("casaubon.conflicts", "Find minimal pooled clashes", "priorabsence(word)",
        "--doc", "325", "--doc", "Arius", "--max-checks", "4")
    add("casaubon.coverage", "Audit excerpt links to direct grants")
    add("casaubon.crosswalk", "Trace replay answers to certificates and passages", "--case", "07")
    add("casaubon.dialogue", "Interpret dialogue moves and optionally emit certificates",
        wills, formats=("text", "agda"), guide=dialogue_guide)
    add("casaubon.dialogue_diff", "Compare explicit questions across transcripts",
        wills, "sources/10-premises/dialogue.txt")
    add("casaubon.edition_diff", "Compare catalog snapshots by passage ID",
        "sources/catalog.json", "sources/catalog.json")
    add("casaubon.explore", "Compute finite product cores", formats=text, guide=patterns)
    add("casaubon.glossary", "Print a typed language reference", formats=html)
    add("casaubon.index", "Print the documentary index", formats=("markdown",))
    add("casaubon.library", "Read the bundled witnesses of John", "15:26", guide="docs/john/README.md")
    add("casaubon.lint", "Check transcript syntax and bindings", wills)
    add("casaubon.make_cases", "Check or regenerate both Agda modules", "--check",
        formats=("text", "agda"), guide=regeneration)
    add("casaubon.pattern_atlas", "Explore fork and chain comparisons", "--output", "patterns.html",
        formats=html, writes="create")
    add("casaubon.provenance", "Inspect alternative signed proofs", "Leo28", passion, "--limit", "2")
    add("casaubon.reader", "Build the offline reading desk", "--output", "desk.html",
        formats=html, writes="create")
    add("casaubon.readings", "Compare senses in separate fragments", "one will", "681", "2014")
    add("casaubon.replay_html", "Build a step-by-step replay", "07", "--output", "wills.html",
        formats=html, writes="create")
    add("casaubon.retractions", "Test hypothetical grant withdrawals", passion,
        "--doc", "Leo28", "--max-checks", "8")
    add("casaubon.staging", "Preview additions and detect existing IDs", "sources/catalog.json",
        formats=("json",), status=1)
    add("casaubon.supports", "Find minimal supporting document sets", passion,
        "--doc", "431", "--doc", "Leo28", "--max-checks", "4")
    add("casaubon.tei", "Export or inspect TEI passages", "--document", "Leo28",
        formats=("tei", "text"))
    add("casaubon.timeline", "Track a signed question through a replay",
        "07", "B", "count(personalwills,one)")
    add("casaubon.witness", "Verify finite retractions", formats=text)

    add("dialogue.py", "Interpret dialogues or intersect separate consequences",
        "--common", "431", "Nestorius", formats=("text", "agda"), guide=dialogue_guide)
    add("scripts/import_john.py", "Extract John from two separately supplied archives", "--help",
        formats=text, guide="sources/_texts/README.md")
    add("scripts/package.py", "Build dist/Casaubon.zip", formats=("zip",),
        guide="README.md", writes="replace")
    return rows


def main():
    parser = argparse.ArgumentParser(prog="python3 -m casaubon", description=__doc__)
    commands = parser.add_subparsers(dest="action", metavar="command")
    listing = commands.add_parser("list", help="list cases and the source keys they define")
    catalog.configure(commands.add_parser("catalog", help="search Greek and Latin excerpts"))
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
    describe = commands.add_parser("describe", help="list offline tools")
    describe.add_argument("--json", action="store_true", help="include formats, examples and guides in JSON")
    args = parser.parse_args()
    if args.action is None:
        parser.print_help()
        return
    if args.action == "describe":
        rows = command_inventory()
        if args.json:
            return write_json("describe", commands=rows)
        for row in rows:
            print(f"{row['name']:<26} {row['summary']}")
        return
    if args.action == "explore":
        return explore.main()
    if args.action in ("generate", "check"):
        return make_cases.main(["--check"] if args.action == "check" else [])
    dialogue.validate()
    if args.action == "catalog":
        if args.json:
            # Keep the catalog's own JSON shapes and indentation.
            with redirect_stdout(StringIO()) as output:
                catalog.show(args)
            sys.stdout.buffer.write(output.getvalue().encode("utf-8"))
            return
        catalog.show(args)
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
