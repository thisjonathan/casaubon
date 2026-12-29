"""Evidence preserved by the two single-article editing passes."""

import re
from collections import Counter

from . import evidence
from .store import Conflict, parse


PAPER = re.compile(
    r"docs/(?:(?:research|studies|history)/[a-z0-9][a-z0-9-]*|history|language)\.md"
)
PREFIX = "prose/"


def profile(task, changed):
    """Only operator seeds with an exact one-paper file grant can request this check."""
    if ((task.get("seed") or "").startswith(("edit_argument_", "edit_prose_"))
            and task.get("role") == "implement" and len(changed) == 1
            and PAPER.fullmatch(changed[0]) and parse(task["scope"]) == changed):
        # Distinct keys preserve both checks when several patches land together.
        return PREFIX + changed[0]


def inventory(text):
    """Read the Markdown conventions in the papers, including both fence styles."""
    blocks, body, fence = [], [], None
    for line in text.splitlines():
        if fence:
            blocks.append(line)
            if line.strip() == fence:
                fence = None
        elif re.fullmatch(r" *\$\$.+\$\$\s*", line):
            # A display can end on its opening line. Preserve the entire equation.
            blocks.append(line)
        elif match := re.match(r"^ *(`{3,}|~{3,}|\$\$)", line):
            fence = match[1]
            blocks.append(line)
        elif line.lstrip().startswith(("#", "|", ">")):
            blocks.append(line)
        else:
            body.append(line)
    if fence or not any(s.startswith("# ") for s in blocks) or not "".join(body).strip():
        raise ValueError("missing article text or unclosed block")
    links = Counter(re.findall(r"\]\(([^)\n]+)\)", text))
    return blocks, links


def check(tree, path, originals):
    """Run on both checkouts. No document commands are executed by this check."""
    try:
        current = inventory(evidence.safe_read(tree, path).decode())
    except (Conflict, OSError, ValueError):
        return {"status": "fail", "reason": "missing or malformed paper"}
    if path not in originals:
        originals[path] = current
    blocks, links = originals[path]
    if current[0] != blocks:
        return {"status": "fail", "reason": "changed heading, quotation, table or fenced block"}
    if current[1] != links:
        return {"status": "fail", "reason": "changed link targets"}
    return {"status": "pass"}
