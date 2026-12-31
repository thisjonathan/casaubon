"""Offline command metadata for API readers and the describe command."""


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
    add("visualize", "Explore proofs, shared commitments and observational resolution",
        "quotient", formats=("html", "json"), guide="docs/visualize.md")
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
    add("casaubon.citation_export", "Print citation cards for one signed question", "Leo28", passion,
        formats=("text", "html"))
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
    add("casaubon.patristics", "Read Greek or Latin editions or search their concordance", "oration-31", "8",
        formats=text, guide="sources/_texts/first1k/README.md")
    add("casaubon.pattern_atlas", "Explore fork and chain comparisons", "--output", "patterns.html",
        formats=html, writes="create")
    add("casaubon.provenance", "Inspect alternative signed proofs", "Leo28", passion, "--limit", "2")
    add("casaubon.reader", "Build the offline reading desk", "--output", "desk.html",
        formats=html, writes="create")
    add("casaubon.reading_probes", "Find proposed rules that change only pooled answers",
        formats=text, guide="docs/history/gregory-and-vincent.md")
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
