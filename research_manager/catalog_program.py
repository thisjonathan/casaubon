"""Compile the local Casaubon work programme into an inspectable rmgr definition.

This command only writes JSON to stdout. It never opens the scheduler or runs a worker.
"""

import argparse
import json
import sys

from . import policy
from .store import PACKAGE, parse

OBJECTIVE = """Build an offline historical catalog that lets a reader move from an original
Greek or Latin phrase to a typed question and see exactly where an interpretation matters.
Keep existing invocations, grants, judgments, transcript output and generated proofs stable.
Read the existing implementation, its docs and tests first. Use a small additive extension
of the existing API when possible. Keep the product Python 3.10+ stdlib only. Use python3.12 -B.
Work from checked-in evidence only. Never reconstruct missing text, translations, dates or
citations from memory. Distinguish transcription, gloss, editorial mapping, direct signed grant,
inference and Agda coverage. Keep trial claims explicitly hypothetical. OPEN is fragment-relative.
Use compact deterministic data structures, accessible offline interfaces and bounded searches
with explicit truncation. Give a copyable example and limits for each new public feature.
For every product or documentation patch add a focused tests/test_*.py unittest that fails
by assertion on the original checkout and passes on the patch. Guard new files or symbols by
assertion inside each test before loading them. Avoid import errors, skips and timing assertions.
Standalone new test files instead must pass on both trees. Keep the suite fast. Run replay,
check and the relevant tests, then the full suite for patches. For proof changes type-check
All.agda with --no-libraries in a disposable copy. Use the browser capability for UI work.
For experiments retain a compact reproducer and reduced results under .rmgr-scratch, give
counts and bounds and include a computation claim. Have the critic recompute independently.
Prioritize one concrete implement follow-up for a reproduced defect or a genuinely missing
capability. State exact behavior, file, counterexample and regression assertion. Recheck on
the new checkout. No cosmetic churn, redundant utilities or repeat searches. If the assigned
behavior already exists, improve its demonstrated weakest edge within scope or report the
evidence without editing. Return no proposals if no further useful test or change is justified."""

WORK = parse((PACKAGE / "catalog_work.json").read_bytes())

PATCH_CHECK = (
    "Use examples from the checkout, document the workflow and limits, and add a "
    "focused unittest covering a normal case and a meaningful boundary or failure."
)
PROBE_CHECKS = [
    (
        "Record exact inputs, reproducible commands, bounds, counts and independent expected versus "
        "observed results. Include a positive and a negative control. Keep all work offline."
    ),
    (
        "Reduce any mismatch to a replayable example. If it warrants a change, propose one implement "
        "task with the affected path and a regression assertion. Label any untested scope."
    ),
]


def product(key, module, goal, contract, priority):
    source = f"casaubon/{module or key}.py"
    paths = [source, f"docs/{(module or key).replace('_', '-')}/README.md", f"tests/test_{key}.py"]
    if module == "__main__":
        paths[1] = "docs/cli/README.md"
    inputs = [source] if module and module != "collection" else ["README.md"]
    return {
        "key": key,
        "role": "implement",
        "question": goal,
        "priority": priority,
        "inputs": inputs,
        "paths": paths,
        "accept": [contract, PATCH_CHECK],
    }


def probe(key, question, module, priority, inputs=(), *, paths=None):
    source = f"casaubon/{module}.py"
    return {
        "key": key,
        "role": "experiment",
        "question": question,
        "priority": priority,
        "inputs": list(inputs) or [source],
        "accept": PROBE_CHECKS,
        "followup_paths": paths or [source, f"tests/test_{key.replace('-', '_')}.py"],
    }


def assignments(root):
    cases = sorted((root / "sources").glob("[0-9][0-9]-*/case.json"))
    passages = parse((root / "sources/catalog.json").read_bytes())
    products = [product(*row, 100 - 4 * (i // 8)) for i, row in enumerate(WORK["features"])]
    yield {
        "key": "john_passages",
        "role": "implement",
        "priority": 100,
        "inputs": ["research_manager/examples/john-passages.md", "sources/catalog.json"],
        "paths": ["sources/catalog.json", "docs/john/README.md", "tests/test_john_passages.py"],
        "question": "Add all five Greek and Latin excerpts from the supplied John packet to "
        "the historical catalog as independent catalog-only witnesses. Provide a short bilingual "
        "reading guide and offline search examples alongside the existing Latin john-spirit.",
        "accept": [
            (
                "Copy exact NFC words, case, edition, locator and URL. Attribute supplied transcriptions "
                "to the linked editions. Distinguish local gloss and interpretation. Use null document "
                "and empty grants on all five records. Preserve the original catalog and every verdict."
            ),
            (
                "Exercise word search in both languages, the distinct Greek and Latin texts of 15:26 "
                "and the absence of any new direct grants. Check whole-catalog export and the reader."
            ),
        ],
    }
    yield from products
    for i, path in enumerate(cases):
        name = path.parent.name
        number = name.split("-")[0]
        if number not in WORK["studies"]:
            continue
        yield {
            "key": f"study_{number}",
            "role": "implement",
            "priority": 97 - 4 * (i // 3),
            "inputs": [f"sources/{name}", "sources/catalog.json"],
            "paths": [f"docs/studies/{name}.md", f"tests/test_study_{number}.py"],
            "question": f"Write a worked historical reading guide for {name}. {WORK['studies'][number]}",
            "accept": [
                (
                    "Give linked local evidence and exact locators where available. Include "
                    "original language only where attested and identify hypothetical examples. "
                    "Keep data and canonical judgments unchanged."
                ),
                (
                    "Include a copyable legal dialogue and expected results in the guide. "
                    "Exercise that example from the document itself in a fast unittest. "
                    "Verify the typed answers and distinguish rival interpretations."
                ),
            ],
        }
    for i, (module, goal) in enumerate(WORK["proofs"]):
        path = f"agda/{module}.agda"
        key = "law_" + module.lower()
        yield {
            "key": key,
            "role": "implement",
            "priority": 95 - 4 * i,
            "inputs": [path, "agda/README.md"],
            "paths": [path, f"tests/test_{key}.py", f"docs/laws/{module}.md"],
            "question": f"Extend the existing safe Agda module {module}. {goal}",
            "accept": [
                (
                    "Give the exact theorem and scope. No postulates, holes, bypasses or "
                    "generator changes. Compile All.agda in a clean copy."
                ),
                (
                    "Connect the proof to a checkable example or executable finite analogue "
                    "with a focused regression. Explain what correspondence remains informal."
                ),
            ],
        }
    for i, row in enumerate(WORK["extensions"]):
        key, module, goal = row
        item = product(
            key,
            module,
            goal,
            "Check agreement with the existing default operation "
            "and a separate reference calculation or end-to-end example.",
            74 - 4 * (i // 6),
        )
        products.append(item)
        yield item
    yield {
        "key": "handbook",
        "role": "implement",
        "priority": 59,
        "inputs": ["docs", "README.md"],
        "paths": ["README.md", "docs/studies/README.md", "tests/test_study_links.py"],
        "question": "Integrate the work that actually landed into a concise front door for "
        "readers and researchers. Make a linked directory of the available studies, "
        "catalog, analysis and proof tools with three end-to-end reading routes.",
        "accept": [
            (
                "Use only present files and commands. Verify links, example invocations and "
                "claims about coverage. Avoid hard-coded totals that will go stale."
            ),
            PATCH_CHECK,
        ],
    }
    for module, questions in WORK["audits"].items():
        # Give each existing component a small durable contract test before
        # the later experiments exercise more expensive combinations.
        yield {
            "key": f"contract_{module}",
            "role": "implement",
            "priority": 82,
            "inputs": [f"casaubon/{module}.py"],
            "paths": [f"tests/test_contract_{module.strip('_')}.py"],
            "question": f"Strengthen unittest coverage of casaubon.{module}. Inspect the existing "
            "tests and identify an important behavior they leave unprotected. In a disposable "
            "scratch copy, use a small realistic code mutation to demonstrate the gap, then "
            "supply a fast focused test that detects it. Commit no mutations.",
            "accept": [
                (
                    "Record the mutation, baseline behavior and exact failing assertion in the report. "
                    "Verify the real behavior against an independent oracle or documented public example."
                ),
                (
                    "Add only a new standalone test file that passes on the unmodified checkout. "
                    "Avoid snapshots of incidental formatting, timing assumptions and duplicate coverage."
                ),
            ],
        }
        for i, question in enumerate(questions):
            yield probe(
                f"audit_{module}_{i}",
                f"Audit casaubon.{module} for {question}.",
                module,
                80 - 14 * i,
            )
    for i, (label, module, task) in enumerate(WORK["case_probes"]):
        for path in cases:
            name = path.parent.name
            yield probe(
                f"{label}_{name}",
                f"Study case {name}. {task}",
                module,
                56 - 9 * i,
                [f"sources/{name}", f"casaubon/{module}.py"],
            )
    for i, (label, module, task) in enumerate(WORK["document_probes"]):
        for path in cases:
            for doc in parse(path.read_bytes())["documents"]:
                yield probe(
                    f"doc_{label}_{doc}",
                    f"Audit the fragment keyed {doc}. {task}",
                    module,
                    49 - 8 * i,
                    [str(path.relative_to(root)), f"casaubon/{module}.py"],
                )
    for i, (label, module, task) in enumerate(WORK["passage_probes"]):
        for passage in passages:
            pid = passage["id"]
            yield probe(
                f"text_{label}_{pid}",
                f"Audit catalog witness {pid}. {task}",
                module,
                48 - 11 * i,
                ["sources/catalog.json", f"casaubon/{module}.py"],
            )
    # A rejected feature must not block unrelated work or be treated as present.
    for i, (label, task) in enumerate(WORK["review"]):
        for item in products:
            key = f"review_{label}_{item['key']}"
            yield probe(
                key,
                f"Evaluate this workflow on the current checkout. {item['question']} "
                f"{task} If absent, assess the nearest existing capability and identify "
                "the first concrete missing step with a minimal fixture.",
                None,
                51 - 13 * i,
                ["README.md"],
                paths=item["paths"],
            )


def definition(cid, hours, calls, jobs, root=PACKAGE.parent):
    if not (1 <= hours <= 48 and 2 <= calls <= 3600 and 1 <= jobs <= 4):
        raise ValueError("expected 1–48 hours, 2–3600 calls and 1–4 jobs")
    work = sorted(assignments(root), key=lambda seed: -seed["priority"])
    # No speculative chain has to succeed for the next independent assignment to start.
    seeds = work[: (calls + 1) // 2]
    paths = [
        "casaubon",
        "tests",
        "docs",
        "README.md",
        "sources/catalog.json",
        *[f"agda/{name}.agda" for name, _ in WORK["proofs"]],
    ]
    result = {
        "id": cid,
        "base": "HEAD",
        "autonomy": "patch",
        "paths": paths,
        "objective": OBJECTIVE,
        "limits": {
            "jobs": jobs,
            "wall_minutes": hours * 60,
            "attempt_minutes": 60,
            "calls": calls,
            "max_tasks": len(seeds) + calls // 2,
            "max_depth": 3,
            "max_children": 1,
            "retries": 1,
            "state_mib": 2048 + 8 * calls,
        },
        "seeds": seeds,
    }
    policy.validate(result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--id", required=True)
    for name in ("hours", "calls", "jobs"):
        parser.add_argument("--" + name, type=int, required=True)
    args = parser.parse_args()
    try:
        campaign = definition(args.id, args.hours, args.calls, args.jobs)
    except ValueError as error:
        parser.error(str(error))
    json.dump(campaign, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
